#!/usr/bin/env python3
"""Verify exact identities for the actual ray's parameter jets and source return.

No numerical period-relation search; no higher auxiliary-order scan. The finite
coefficient checks are implementation checks only. All quantified theorems are
proved in REPORT_ZH.md. This script reads only its own directory and writes a
separate .recomputed.json result by default.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import platform
import sys
import sympy as s
import mpmath as mp
from jet_explore import coefficients, harmonic, jet, seed, A, kvar
from paired_test import actual_a
from pearson_direct import ray, source_coeff, J_step, N_step
from source_jump import P, K, L, regular_coefficient

ROOT=Path(__file__).resolve().parent
class Verifier:
    def __init__(self): self.count=0; self.groups={}
    def test(self, name: str, result: bool):
        self.count+=1; self.groups[name]=self.groups.get(name,0)+1
        if not bool(result): raise AssertionError(f'check failed: {name}')

def str_matrix(x): return [[str(y) for y in x.row(i)] for i in range(x.rows)]

def run() -> dict:
    v=Verifier(); xx=s.symbols('xi'); tt=s.symbols('t')
    U=seed(1); det=s.cancel(U.det()); inv=U.inv()
    v.test('actual initial determinant',det==s.Rational(3826375200,7))
    v.test('initial inverse',U*inv==s.eye(3))
    finite=[]
    # These four coefficients test the already fixed exact formulas, not an
    # auxiliary-family parameter search or an infinite-order extrapolation.
    for kk in (1,2,3):
        diff=seed(kk+1)-A.subs(kvar,kk)*seed(kk)
        for x in diff: v.test('three homogeneous sequences',x==0)
        finite.append({'step':kk,'exact_residual':str_matrix(diff)})
    for kk in (1,2):
        rr=ray(kk,s.Rational(1,3))
        for x in rr[:3,:3]-A.subs(kvar,kk):v.test('direct Pearson versus witness',x==0)
    # Original source witness: compare all 6 source entries independently.
    sys.path.insert(0,str(ROOT/'input'))
    from actual_ray_one_third import B as B_witness
    for x in ray(1,s.Rational(1,3))[:3,3:]-B_witness.subs(kvar,1):
        v.test('source witness identity',x==0)
    paired=[]
    for loc in (s.Rational(1,3),s.Rational(1,4)):
        rr=ray(1,loc); rt=ray(1,1-loc)
        rhs=(rr[:3,3:]*source_coeff(1,loc)-rt[:3,3:]*source_coeff(1,1-loc))/2
        res=actual_a(2,loc)-rr[:3,:3]*actual_a(1,loc)-rhs
        for x in res:v.test('actual paired source identity',x==0)
        paired.append({'xi':str(loc),'residual':str_matrix(res)})
    # Symbolic original one-step forcing: both endpoint orders are exactly four.
    rr=ray(1,xx); forc=rr[:3,3:]*source_coeff(1,xx)
    endpoint_orders=[]
    for i in range(3):
        num,den=s.fraction(s.cancel(forc[i])); p=s.Poly(num,xx)
        o0=min(m[0] for m,c in p.terms()); o1=min(m[0] for m,c in s.Poly(num.subs(xx,xx+1),xx).terms())
        v.test('actual endpoint orders',o0==4 and o1==4)
        v.test('actual endpoint denominators',den.subs(xx,0)!=0 and den.subs(xx,1)!=0)
        endpoint_orders.append([o0,o1])
    # Even coefficient identity for the actual scalar G_2, not a model family.
    even=[]
    for kk in (1,2,3):
        pp,bs=coefficients(kk,2)
        gj=[]
        gam=s.factorial(4*kk+1)/(s.factorial(kk)**12*(kk+1)**4)
        s0=source_coeff(kk,0)[0]
        for m in (0,2,4):
            poly=sum((val*(-1)**(i+1)*s.binomial(2*i+1,m)*s.bernoulli(2*i+1-m,0)
                      for (i,),val in pp.terms() if 2*i+1>=m),s.S.Zero)
            rat=poly+sum((val*s.Rational(m+1,2*j**(m+2)) for j,val in bs.items()),s.S.Zero)
            scalar=s.cancel(-gam*rat)
            expected=-s.Rational(5,2)*s0 if m==4 else s.S.Zero
            v.test('actual scalar even jets',scalar==expected);gj.append(str(scalar))
        even.append({'k':kk,'orders':[0,2,4],'coefficients':gj})
    # Scalar observability within the three-dimensional zero-constant Taylor sector.
    e=s.Matrix([[1,0,0]])
    O=e.col_join(e*A.subs(kvar,1)).col_join(e*A.subs(kvar,2)*A.subs(kvar,1))
    odet=s.cancel(O.det());v.test('scalar sector observability',odet!=0)
    z3,z5=s.symbols('zeta3 zeta5')
    row=(s.Matrix([[1,2*z3,4*z5]])*inv).applyfunc(s.factor)
    v.test('exact normalized B row',(row*U-s.Matrix([[1,2*z3,4*z5]])).applyfunc(s.cancel)==s.zeros(1,3))
    # An exact disk-size comparison, used by the proof of B-holomorphy.
    R=256*3**8
    polychi=lambda u:u**3-385277200*u*u+707092545536*u-17592186044416
    v.test('B disk separation',polychi(R)<0 and polychi(400000000)>0)
    # Elementary source identities at xi=0.
    yy=s.symbols('y', positive=True)
    f= ((1-yy)**(-s.Rational(3,2))+(1+yy)**(-s.Rational(3,2)))/2
    ant=( (1-yy)**(-s.Rational(1,2))+s.sqrt(1-yy)+s.sqrt(1+yy)+(1+yy)**(-s.Rational(1,2))-4)/8
    v.test('algebraic source primitive',s.simplify(s.diff(ant,yy)-yy*f/8)==0)
    for m in range(12):
        cc=regular_coefficient(m)
        v.test('returned source Euler equation',s.cancel((1+s.Rational(m,2))**4*cc-s.rf(s.Rational(3,2),m)*4**m/(2*s.factorial(m)))==0)
    # Independent gamma-function differentiation at a=1 using exact values.
    aa=s.symbols('a');psi=s.polygamma
    l1=-s.log(16)+2*psi(0,2)-2*psi(0,s.Rational(3,2))
    l2=4*(psi(1,2)-psi(1,s.Rational(3,2)))
    l3=8*(psi(2,2)-psi(2,s.Rational(3,2)))
    halfvalues={psi(m,s.Rational(3,2)): (-1)**(m+1)*s.factorial(m)*(2**(m+1)-1)*s.zeta(m+1)+(-1)**m*s.factorial(m)*2**(m+1) for m in (1,2)}
    for got,want in [(l1,-2),(l2,12-4*s.pi**2/3),(l3,96*s.zeta(3)-112)]:
        v.test('gamma return constants',s.simplify(s.expand_func(got).subs(halfvalues)-want)==0)
    v.test('cubic log coefficient',P.coeff(L,3)==s.Rational(1,24))
    v.test('Euler annihilation of all logs',s.diff(P,L,4)==0)
    v.test('scalar fourth jet log coefficient',s.expand(-s.Rational(5,2)*P).coeff(L,3)==-s.Rational(5,48))
    # Fourier factor theorem: verify the recurrence identities used in its proof.
    zz=s.symbols('x')
    for n in range(1,10):
        up=s.chebyshevu(n-1,zz)
        v.test('Fourier moment identities',up.subs(zz,1)==n)
        v.test('Fourier moment identities',s.diff(up,zz).subs(zz,1)==s.Rational(n*(n*n-1),3))
    # Optional diagnostic only, explicitly not an interval or exact certificate.
    mp.mp.dps=45
    pnum=lambda l:l**3/24+l**2/4+(2-mp.pi**2/6)*l+8-mp.pi**2/3-4*mp.zeta(3)
    h=mp.hyper([mp.mpf(3)/2,2,2,2,2],[3,3,3,3],1)/2
    diagnostic=h+16*pnum(-mp.log(16))
    return {
      'repository_ref':'995355a9c74885918bfaeea7ea8a495dbc952b1f',
      'status':'exact finite identity checks; general statements proved in report',
      'exact_check_count':v.count,'exact_check_groups':v.groups,
      'initial_U1':str_matrix(U),'initial_det':str(det),'initial_inverse':str_matrix(inv),
      'normalized_B_row_original_coordinates':str_matrix(row),
      'scalar_observability_det':str(odet),'finite_recurrence_checks':finite,
      'paired_source_checks':paired,'actual_forcing_endpoint_orders':endpoint_orders,
      'actual_G2_even_jets':even,'holomorphy_rate_safe_integer':R,
      'source_return_K_derivatives':[str(u) for u in K],
      'source_return_log_polynomial':str(P),
      'scalar_fourth_jet_log_polynomial':str(s.expand(-s.Rational(5,2)*P)),
      'regular_source_coefficients':[str(regular_coefficient(m)) for m in range(8)],
      'floating_diagnostic_only':{'digits':45,'source_half_branch_value_residual':mp.nstr(diagnostic,8),
          'not_an_interval_certificate':True},
      'environment':{'python':platform.python_version(),'sympy':s.__version__,'mpmath':mp.__version__}
    }

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--freeze',action='store_true',help='Write baseline results.json instead of separate recomputation.')
    args=ap.parse_args(); out=run()
    name='results.json' if args.freeze else 'results.recomputed.json'
    (ROOT/name).write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    if not args.freeze and (ROOT/'results.json').exists():
        old=json.loads((ROOT/'results.json').read_text())
        for v in (old,out):v.pop('environment',None);v.pop('floating_diagnostic_only',None)
        if old!=out:raise AssertionError('Exact result fields do not match the supplied baseline.')
    print(f"{out['exact_check_count']} exact assertions passed. Wrote {name}.")
if __name__=='__main__':main()
