#!/usr/bin/env python3
"""Exact general cyclotomic verification. No conjectural period relation is assumed.
Dependencies: Python 3.11+, sympy. Run from any working directory.
"""
from __future__ import annotations
from fractions import Fraction as F
from functools import lru_cache
from math import gcd, lcm, comb, log
from pathlib import Path
import json, sys, time
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

if hasattr(sys,"set_int_max_str_digits"):sys.set_int_max_str_digits(0)
OUT=Path(__file__).resolve().parents[1]/'results'
OUT.mkdir(exist_ok=True)
x,z=sp.symbols('x z')

@lru_cache(None)
def real_cyclotomic(M:int)->tuple[int,...]:
    if M<4 or M%2: raise ValueError('M must be even and >=4')
    r=int(sp.totient(M))//2
    rem=sp.Poly(sp.cyclotomic_poly(M,z),z)
    coeff=[0]*(r+1)
    for j in range(r,-1,-1):
        c=int(rem.nth(r+j));coeff[j]=c
        term=sum(comb(j,k)*z**(r+j-2*k) for k in range(j+1))
        rem-=sp.Poly(c*term,z)
    assert rem.is_zero and coeff[-1]==1
    return tuple(coeff)

class Field:
    def __init__(self,M:int):
        self.M=M;self.h=M//2;self.poly=real_cyclotomic(M);self.r=len(self.poly)-1
        self.I=[a for a in range(1,self.h) if gcd(a,M)==1]
        assert len(self.I)==self.r
        self.zero=(0,)*self.r;self.one=(1,)+(0,)*(self.r-1)
        self.powers=[self.one]
        for k in range(1,2*self.r+1):self.powers.append(self.mul_t(self.powers[-1]))
        # u_k=sin(2*pi*k/M)/sin(2*pi/M), integral in the real cyclotomic field.
        us=[self.zero,self.one]
        for k in range(1,M): us.append(tuple(a-b for a,b in zip(self.mul_t(us[k]),us[k-1])))
        assert us[M]==self.zero
        self.us=us[:M]
        assert self.u(M+1)==self.one
    def mul_t(self,v):
        top=v[-1]
        return tuple((v[j-1] if j else 0)-top*self.poly[j] for j in range(self.r))
    def u(self,k):return self.us[k%self.M]
    def mul_matrix(self,v):
        cols=[];w=tuple(v)
        for j in range(self.r):cols.append(w);w=self.mul_t(w)
        return sp.Matrix(self.r,self.r,lambda i,j:cols[j][i])

@lru_cache(None)
def weights(kind:str,d:int):
    if kind=='legendre':
        return tuple([1]+[comb(d,j)*comb(d+j,j)//2 for j in range(1,d+1)])
    if kind!='chebyshev':raise ValueError(kind)
    p0=[1];p1=[1,2]
    if d==0:return (1,)
    if d==1:return (1,1)
    for n in range(1,d):
        p=[0]*(n+2)
        for j,c in enumerate(p1):p[j]+=2*c;p[j+1]+=4*c
        for j,c in enumerate(p0):p[j]-=c
        p0,p1=p1,p
    assert all(c%2==0 for c in p1[1:])
    return tuple([1]+[c//2 for c in p1[1:]])

@lru_cache(None)
def partials(M:int,d:int):
    K=Field(M); L=K.h*d+K.r
    ret=[]
    for a in K.I:
        vals=[];s=[F(0)]*K.r
        for k in range(1,L+1):
            for j,u in enumerate(K.u(a*k)):s[j]+=F(u,k*k)
            if k>=K.r and (k-K.r)%K.h==0:vals.append(tuple(s))
        assert len(vals)==d+1
        ret.append(tuple(vals))
    return tuple(ret)

def approx(K:Field,kind:str,d:int):
    ws=weights(kind,d);A=sum(ws);ss=partials(K.M,d)
    b=[]
    for arows in ss:
        row=[F(0)]*K.r
        for w,s in zip(ws,arows):
            for j,c in enumerate(s):row[j]+=w*c
        b.append(tuple(c/A for c in row))
    return b,A

def dot(q,b):return tuple(sum((q[i]*b[i][j] for i in range(len(q))),F(0)) for j in range(len(b[0])))

def denominator_norm(K:Field,v):
    """N d(v), exactly via the integral multiplication matrix Smith factors."""
    if not any(v):raise ValueError('zero algebraic number')
    D=lcm(*(c.denominator for c in v))
    nums=[int(c*D) for c in v]
    assert gcd(D,gcd(*nums))==1
    sm=smith_normal_form(K.mul_matrix(nums),domain=ZZ)
    ss=[abs(int(sm[j,j])) for j in range(K.r)]
    assert all(ss)
    nd=1
    for s in ss:nd*=D//gcd(D,s)
    return nd,D,ss

def modp(v,p):
    return tuple((c.numerator*pow(c.denominator,-1,p))%p for c in v)

def frobenius_check(K:Field,kind:str,p:int):
    assert p>K.h and p>K.r and K.M%p
    b,A=approx(K,kind,p)
    checks=[]
    for a,row in zip(K.I,b):
        lhs=tuple(2*p*p*c for c in row)
        rhs=tuple(sum((F(K.u(a*k*p)[j],k*k) for k in range(1,K.h+1)),F(0)) for j in range(K.r))
        assert modp(lhs,p)==modp(rhs,p)
        checks.append(True)
    # Independent exact finite checks, not a proof of a real period statement.
    B=sp.Matrix([[sp.Rational(v.numerator,v.denominator) for v in row] for row in b])
    assert B.det()!=0
    return {'M':K.M,'r':K.r,'family':kind,'p':p,'A_mod_p':A%p,'basis_det_nonzero':True,'all_coordinate_congruences':all(checks)}

def gf_checks():
    # Universal weight identities: independent of M and of the partial sums.
    D=10;records=[]
    for kind in ('chebyshev','legendre'):
        for j in range(D+1):
            direct=sum(weights(kind,d)[j]*z**d for d in range(j,D+1))
            if j==0:expected=1/(1-z)
            elif kind=='chebyshev':expected=(1+z)/(4*(1-z))*(4*z/(1-z)**2)**j
            else:expected=sp.Rational(comb(2*j,j),2)*z**j/(1-z)**(2*j+1)
            assert sp.series(expected,z,0,D+1).removeO().expand()==direct
            records.append({'family':kind,'j':j,'through_degree':D,'exact':True})
    return records

def run():
    start=time.time()
    gfs=gf_checks();(OUT/'generating_function_checks.json').write_text(json.dumps(gfs,indent=2))
    congr=[];heights=[]
    Ms=(6,8,10,14,16,18,20,22,24,26,28,30,32)
    for M in Ms:
        K=Field(M)
        p=int(sp.nextprime(max(K.h,K.r)+2))
        for kind in ('chebyshev','legendre'):
            congr.append(frobenius_check(K,kind,p))
        if K.r==1:continue
        qs=[tuple([1]+[0]*(K.r-1)),tuple([1,-1]+[0]*(K.r-2)),tuple((-1)**i*(i+1) for i in range(K.r))]
        for d in (5,11,23,47):
            for kind in ('chebyshev','legendre'):
                b,A=approx(K,kind,d)
                for qi,q in enumerate(qs):
                    value=dot(q,b)
                    if not any(value):
                        heights.append({'M':M,'r':K.r,'d':d,'family':kind,'q':q,'value_zero':True});continue
                    nd,D,ss=denominator_norm(K,value)
                    heights.append({'M':M,'r':K.r,'d':d,'family':kind,'q':q,'q_index':qi,'value_zero':False,
                        'N_denominator_ideal':str(nd),'coordinate_denominator':str(D),'smith_invariants':[str(s) for s in ss],
                        'H_fin_over_d':log(nd)/d,'normalizer':str(A)})
        print(f'M={M}: r={K.r}, exact Frobenius p={p}, completed',flush=True)
    (OUT/'frobenius_checks.json').write_text(json.dumps(congr,indent=2))
    (OUT/'all_place_heights.json').write_text(json.dumps(heights,indent=2))
    summary={'python':sys.version,'sympy':sp.__version__,'elapsed_seconds':time.time()-start,
        'M_values':Ms,'gf_checks':len(gfs),'frobenius_families':len(congr),'height_records':len(heights),
        'rho_log':log(3+2*2**0.5),'status':'ALL EXACT CHECKS PASS; no conjectural relation used or proved'}
    (OUT/'summary.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary,indent=2))

if __name__=='__main__':run()
