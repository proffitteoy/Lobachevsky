#!/usr/bin/env python3
"""Exact seed signs, source elimination and dominant indicial exponent.
Finite tests check formulas; the accompanying proofs carry infinite claims.
"""
from pathlib import Path
from fractions import Fraction as F
from math import factorial,gcd,comb
import json
import sympy as s
ROOT=Path(__file__).resolve().parent

def rising(x,n):
    ans=F(1)
    for j in range(n):ans*=x+j
    return ans

def seed(ell,delta,c,detail=False):
    a=7*c-delta+1;b=3*c-delta+1;d=4*c-delta+1
    z0=F(factorial(delta))*rising(a,7*ell+delta)/(rising(b,3*ell+delta)*rising(d,4*ell+delta))
    m=ell+c;K=4*ell+delta;terms=[z0]
    for k in range(K):
        ratio=(3*m-k)*(4*m-k)/((k+1)*(7*m-k))
        if k>=3*m:
            assert abs(ratio)<=F(1,36)
        terms.append(terms[-1]*ratio)
    z=sum(terms,F(0))
    return (z,z0,terms) if detail else z

def symbolic():
    m,a,c,z=s.symbols('m a c z');inp=json.loads((ROOT/'telescoper_e0.json').read_text())
    P=[s.Poly(s.sympify(v),m)for v in inp['P']]
    Q=s.Poly(sum(s.sympify(v)*a**j for j,v in enumerate(inp['Q'])),m)
    q0,q1=Q.nth(17),Q.nth(16)
    N0=-27*q0;N1=s.expand(-27*q1-540*q0)
    D0=256*q0;D1=s.expand(256*q1+64*(-4*a+42)*q0)
    p=[(v.nth(11),v.nth(10))for v in P]
    lead=[-N0*p[0][0],D0*p[0][0]-N0*p[1][0],D0*p[1][0]-N0*p[2][0],D0*p[2][0]]
    sub=[-N0*p[0][1]-N1*p[0][0],D0*(p[0][1]+11*p[0][0])+D1*p[0][0]-N0*p[1][1]-N1*p[1][0],D0*(p[1][1]+11*p[1][0])+D1*p[1][0]-N0*p[2][1]-N1*p[2][0],D0*(p[2][1]+11*p[2][0])+D1*p[2][0]]
    a32=s.factor(sum(lead[j]*z**(3-j)for j in range(4)))
    a31=s.expand(sum((sub[j]+32*(c-j)*lead[j])*z**(3-j)for j in range(4)))
    z0=s.Rational(1,432)
    exponent=s.factor(31-a31.subs(z,z0)/(z0*s.diff(a32,z).subs(z,z0)))
    assert exponent==s.Rational(-1,2)
    assert s.factor(a32+150022909575682560000*(z+432)*(27*z+256)*(432*z-1))==0
    # Independently expand full N,D to check top-two bookkeeping.
    N=s.Poly(s.expand((a-m-1)*Q.as_expr().subs(m,m+1)*s.prod(3*m+a+i for i in range(1,4))),m)
    D=s.Poly(s.expand(Q.as_expr()*s.prod(4*m-a+i for i in range(9,13))),m)
    assert N.degree()==D.degree()==21
    assert s.simplify(N.nth(21)-N0)==s.simplify(N.nth(20)-N1)==0
    assert s.simplify(D.nth(21)-D0)==s.simplify(D.nth(20)-D1)==0
    pp=[[int(v)for v in p.all_coeffs()]for p in P]
    qc=[s.Poly(Q.nth(j),a)for j in range(17,-1,-1)]
    return {'theta_degree':32,'theta32':str(a32),'last_indicial_exponent':str(exponent),
            'singularities':['1/432','-432','-256/27'],'exact_symbolic_assertions':7},pp,qc

def horner(poly,x):
    y=F(0)
    for a in poly:y=y*x+a
    return y

def main():
    sy,pp,qc=symbolic();counts={'seed_sign':0,'seed_rational_lower_bound':0,'third_order_recurrence':0,'forward_difference_sign_finite':0}
    negative_classes=0
    for M in range(10,24,2):
        h=M//2;r=sum(gcd(a,M)==1 for a in range(1,M))//2;D=4*h
        ws={(r-t*u)%D for t in range(1,r+1) for u in range(1,D) if gcd(u,D)==1}
        for w in sorted(ws):
            c=F(w-r,D);delta=w//h;a=4*c-delta;b=3*c-delta+1;sign=1 if b>0 else -1
            negative_classes+=sign<0
            vals=[]
            for ell in range(17):
                v,z0,terms=seed(ell,delta,c,True);vals.append(v)
                assert sign*v>0;counts['seed_sign']+=1
                assert abs(v)>=F(35,36)*abs(z0);counts['seed_rational_lower_bound']+=1
            qq=[F(int(v.eval(s.Rational(a.numerator,a.denominator)).p),int(v.eval(s.Rational(a.numerator,a.denominator)).q))for v in qc]
            for ell in range(13):
                x=c+ell
                N=(a-x-1)*horner(qq,x+1)*rising(3*x+a+1,3)
                den=horner(qq,x)*rising(4*x-a+9,4)
                px=[horner(v,x)for v in pp];pn=[horner(v,x+1)for v in pp]
                cc=[-N*px[0],den*pn[0]-N*px[1],den*pn[1]-N*px[2],den*pn[2]]
                assert sum(cc[j]*vals[ell+j]for j in range(4))==0
                counts['third_order_recurrence']+=1
            diffs=vals[:]
            for j in range(17):
                assert sign*diffs[0]>0;counts['forward_difference_sign_finite']+=1
                diffs=[diffs[k+1]-diffs[k]for k in range(len(diffs)-1)]
    out={'status':'PASS','symbolic':sy,'counts':counts,'negative_seed_classes':negative_classes,
         'scope':'Exact finite signs and recurrence/indicial identities; eventual difference signs and extrapolant asymptotics rely on the general proof, not these samples.'}
    (ROOT/'seed-sign-and-operator-results.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))

if __name__=='__main__':main()
