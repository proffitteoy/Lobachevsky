"""Independent numerical diagnostics. Exact identities are proved in REPORT_ZH.md.
3F2(1) is evaluated through a convergent Euler/2F1 integral, not a slow
unaccelerated unit-argument series. Numerical tests do not prove asymptotics.
"""
from __future__ import annotations
from fractions import Fraction as Q
from math import comb, exp, isfinite
from pathlib import Path
import json, time, warnings
import mpmath as mp
import numpy as np
from scipy.integrate import quad, IntegrationWarning
from scipy.special import hyp2f1, betaln
from rhin_viola import c_affine, rational_orbit
ROOT=Path(__file__).resolve().parent
OUT=ROOT/'results';OUT.mkdir(exist_ok=True)
mp.mp.dps=50
QUADRATURE_WARNINGS=[]

def mm(q):return mp.mpf(q.numerator)/q.denominator

def J0(s):return (mp.digamma((s+1)/2)-mp.digamma(s/2))/2

def finite_J(n,L,s):
    return sum((-1)**j*comb(n,j)*comb(n+L+j,n)*J0(L+s+j) for j in range(n+1))

def finite_T(n,L,s):
    return sum((-1)**j*comb(n,j)*comb(n+L+j,n)*(mp.polygamma(1,(L+s+j)/2)-mp.polygamma(1,(L+s+j+1)/2))/4 for j in range(n+1))

def hyper3_euler(a,b):
    """3F2(a;b;1), real positive parameters; a valid Euler integral is required."""
    choices=[]
    for i in range(3):
      for j in range(2):
        outer=a[i];delta=b[j]-outer
        pair=[a[k] for k in range(3) if k!=i];c=b[1-j]
        excess=c-sum(pair)
        if delta>0:
          choices.append((excess,outer,delta,pair,c))
    if not choices:raise ValueError('No positive Euler integral found')
    excess,outer,delta,pair,c=max(choices,key=lambda z:(abs(z[0]-round(z[0]))>1e-7,z[0]))
    aa,bb=pair
    if excess<0:
        aa,bb=c-aa,c-bb
        delta+=excess
    if delta<=0:raise ValueError('Nonintegrable transformed Euler integral')
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter('always',IntegrationWarning)
        integral,err=quad(lambda t:hyp2f1(aa,bb,c,t),0,1,
              weight='alg',wvar=(outer-1,delta-1),epsabs=1e-10,epsrel=1e-10,limit=400)
    QUADRATURE_WARNINGS.extend(str(w.message) for w in caught)
    if not isfinite(integral):raise ArithmeticError('Nonfinite Euler integral')
    # Original outer beta, prior to the optional Euler transformation.
    olddelta=delta-min(0,excess)
    return integral*exp(-betaln(outer,olddelta))

def I_lift(A,B,C):
    return exp(betaln(A,B+C))*hyper3_euler([C,A/2,(A+1)/2],[(A+B+C)/2,(A+B+C+1)/2])

def full_lift(n,L,s):
    return sum(float(mp.rf(1-s,n-k)/mp.factorial(n-k))*I_lift(L+s+k,n+1,k+1) for k in range(n+1))

def H_affine(args,p,s):
    c=[float(args[p[i]][0])*s+float(args[p[i]][1])-1 for i in range(10)]
    a=[c[1]+1,c[4]+1,c[7]+1];b=[c[4]+c[5]+2,c[7]+c[9]+2]
    return exp(betaln(a[1],b[0]-a[1])+betaln(a[2],b[1]-a[2]))*hyper3_euler(a,b)

def deriv5(f,x,h=5e-4):
    return (f(x-2*h)-8*f(x-h)+8*f(x+h)-f(x+2*h))/(12*h)

def main():
    started=time.time();rows=[]
    for n,L,sq in [(1,1,Q(1,3)),(3,1,Q(3,4)),(3,1,Q(5,4)),(6,2,Q(2,3))]:
        s=mm(sq);J=finite_J(n,L,s);T=finite_T(n,L,s)
        jl=full_lift(n,L,float(s));tl=-deriv5(lambda x:full_lift(n,L,x),float(s))
        relj=abs(jl-float(J))/max(abs(float(J)),1e-20)
        relt=abs(tl-float(T))/max(abs(float(T)),1e-20)
        assert relj<2e-9 and relt<2e-7,(n,L,sq,relj,relt)
        rows.append({'n':n,'L':L,'s':str(sq),'J_50_digit_reference':str(J),
            'T_50_digit_reference':str(T),'relative_J_error':relj,'relative_T_error':relt})
        print('complete lift',n,L,sq,relj,relt,flush=True)
    n,L,k,sq=3,1,0,Q(3,4);s=float(sq)
    args=c_affine(n,L,k);ident=tuple(range(10))
    base=H_affine(args,ident,s);baseD=deriv5(lambda x:H_affine(args,ident,x),s)
    chosen={}
    for z in rational_orbit(n,L,k,sq):chosen.setdefault((z['ratio'],z['derivative']),z['permutation'])
    grows=[]
    for (R,dR),p in chosen.items():
        hg=H_affine(args,p,s);dhg=deriv5(lambda x:H_affine(args,p,x),s)
        e=abs(base-float(R)*hg);ed=abs(baseD-float(dR)*hg-float(R)*dhg)
        assert e<2e-9 and ed<2e-7,(e,ed)
        grows.append({'permutation':p,'R':str(R),'Rprime':str(dR),
            'absolute_error':e,'jet_absolute_error':ed})
        print('Gamma jet',R,e,ed,flush=True)
    lhs=mp.hyper([1,1,1],[2,3],-1);rhs=mp.hyper([1,2,2],[3,3],-1)/2
    checkdiff=mp.pi**2/3-4*mp.log(2)
    assert abs(lhs-rhs-checkdiff)<mp.mpf('1e-45')
    st=[]
    for sq in [Q(1,3),Q(3,4)]:
      for uq in [Q(1,4),Q(2,3)]:
        s,u=float(sq),float(uq)
        v,err=quad(lambda y:1/(u+(1-u)*y),0,1,weight='alg',wvar=(s-1,-s),epsabs=1e-12,epsrel=1e-12)
        got=float(mp.sin(mp.pi*s)/mp.pi)*v/(1+u)
        expected=u**(s-1)/(1+u)
        assert abs(got-expected)<2e-11
        st.append({'s':str(sq),'u':str(uq),'absolute_error':abs(got-expected)})
    # The exact constant-term formula checked independently by root residues.
    grows_A=[]
    polynomial=np.polynomial.polynomial.polymul(
        np.polynomial.polynomial.polypow([1.,1.],4),
        np.polynomial.polynomial.polypow([2.,1.],3))
    for z in [1e-6,1e-5,1e-4]:
        coeff=-z*polynomial.copy();coeff[3]+=1
        roots=np.roots(coeff[::-1]);small=sorted(roots,key=abs)[:3]
        got=sum(1/(3-u*(4/(1+u)+3/(2+u))) for u in small)
        reference=sum(sum(comb(3*m,j)*comb(4*m+j,3*m) for j in range(3*m+1))*z**m for m in range(13))
        err=abs(got-reference)
        assert err<2e-11,(z,err)
        grows_A.append({'z':z,'root_residue_sum_real':got.real,'root_residue_sum_imag':got.imag,
                       'finite_coefficient_sum':reference,'absolute_error':err})
    A,B,C=1.75,4.,1.
    const=float(mp.gamma(B+C)/(mp.mpf(2)**(B+C)*mp.gamma((B+C)/2)**2))
    error_I_H=abs(I_lift(A,B,C)-const*H_affine(args,ident,.75))
    assert error_I_H<2e-11
    result={'status':'passed' ,'reference_dps':mp.mp.dps,'Euler_integral_arithmetic':'IEEE double precision',
      'elapsed_seconds':time.time()-started,'quadrature_warnings':QUADRATURE_WARNINGS,'complete_residual_lift':rows,
      'normalization_GF_residue_checks':grows_A,'Euler_H_normalization_error':error_I_H,
      'gamma_jet_identities':grows,'invalid_direct_Thomae_difference':str(checkdiff),'Stieltjes_identity':st,
      'note':'Numerical checks corroborate analytic identities; exact rational jet tests are separate.'}
    (OUT/'numerical_checks.json').write_text(json.dumps(result,indent=2))
    print(json.dumps({'status':'passed','elapsed_seconds':time.time()-started,
        'full_residual_cases':len(rows),'jet_cases':len(grows)},indent=2),flush=True)
if __name__=='__main__':main()
