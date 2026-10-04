#!/usr/bin/env python3
"""Bounded exact identities only; the asymptotic arch bounds are proved in the note.
No large floating-point determinant sweep is used.
"""
from fractions import Fraction as F
from math import isqrt, prod, factorial
from pathlib import Path
import json
import sympy as S


def chi4(n):
    return 0 if n % 2 == 0 else (-1) ** ((n-1)//2)


def chi3(n):
    return 0 if n % 3 == 0 else (1 if n % 3 == 1 else -1)


def val(f, p):
    if not f:
        return 10000
    a,b=f.numerator,f.denominator
    v=0
    while a%p==0: a//=p;v+=1
    while b%p==0: b//=p;v-=1
    return v


def mod(f,p):
    assert f.denominator%p
    return f.numerator*pow(f.denominator,-1,p)%p


def smooth(m, y):
    return all(int(p)<=y for p in S.factorint(m))


def gpair(n,y):
    ans=[]
    for d,c in [(3,chi4),(4,chi3)]:
        ans.append(sum((F(c(int(m))*(-1)**(n//(d*int(m))-1),int(m)**2)
            for m in S.divisors(n//d) if smooth(int(m),y)),F(0)) if n and n%d==0 else F(0))
    return ans[0],-ans[1]


checks=[]
for p in [5,7,11]:
    N=6*p*p;Z=2*p*p;a=3*p*p;s=a+1;y=isqrt(Z)
    L=prod(int(ell)**int(S.integer_log(Z,int(ell))[0]) for ell in S.primerange(2,y+1))
    coeff=[gpair(n,y) for n in range(N+1)]
    assert all((L*L*z).denominator==1 for ab in coeff for z in ab)
    scaled=[(mod(p**4*A,p),mod(p**4*B,p)) for A,B in coeff]
    assert all(ab==(0,0) for ab in scaled[:a])
    assert scaled[a]==(1,0)
    M=max(1,isqrt(s)//max(1,int(S.log(s))))
    for n,(A,B) in enumerate(coeff):
        low=[]
        for d,c in [(3,chi4),(4,chi3)]:
            low.append(sum((F(c(m)*(-1)**(n//(d*m)-1),m*m)
               for m in range(1,M+1) if n and n%(d*m)==0),F(0)))
        # Exact tail entry bound separately for the two rational characters.
        tail=[A-low[0],B+low[1]]
        for t in tail:
            assert abs(t)<=F(int(S.divisor_count(n)),(M+1)**2) if n else t==0
    checks.append({'p':p,'N':N,'q_hankel_size':s,'M':M,
                   'p4_first_nonzero':a,'common_denominator_verified':True,
                   'tail_entry_divisor_bound_verified':True})

u=S.symbols('u')
coordinate_cases=0
for m in [4,6,10,20]:
    for k in [1,2,3]:
        series=S.series((u/(3*u+(1-u)**m))**k,u,0,13).removeO().expand()
        for n in range(k,13):
            predicted=sum((-3)**j*S.binomial(k+j-1,j)
                *S.binomial(m*(k+j)+n-k-j-1,n-k-j)
                for j in range(n-k+1))
            assert series.coeff(u,n)==predicted
            coordinate_cases+=1

factorial_cases=[]
for r in [1,2,3,4]:
    for s in range(r+1,r+5):
        D=s*(s-1-r)
        A=S.Matrix([[S.Rational(r**(i+j-r),factorial(i+j-r)) if i+j>=r else 0
                     for j in range(s)] for i in range(s)])
        predicted=(-1)**(s*(s-1)//2)*r**D*prod(
            S.Rational(factorial(j),factorial(s+j-1-r)) for j in range(s))
        assert A.det()==predicted
        factorial_cases.append({'r':r,'s':s,'degree':D})

v,m=S.symbols('v m', nonzero=True)
R=3+(v-1)**m/v**(m-1)
for mm in [4,6,10,20]:
    assert S.cancel(S.diff(R.subs(m,mm),v)-(v-1)**(mm-1)*(v+mm-1)/v**mm)==0
out={'status':'PASS','scope':'bounded exact regression; asymptotic singular-value and capacity proofs are in the accompanying note',
     'q_prefix_checks':checks,'coordinate_coefficient_identities':coordinate_cases,
     'factorial_leading_determinants':factorial_cases,'ramified_critical_derivative':True}
Path(__file__).with_name('HANKEL_ARCH_EXACT_CHECKS.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
