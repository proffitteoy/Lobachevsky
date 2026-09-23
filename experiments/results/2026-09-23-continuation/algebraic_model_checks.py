"""Exact checks of the smooth Euler-factor algebraic model.

These are checks of algebraic formal symbols, NOT of Lobachevsky-value
independence. Python >=3.10, SymPy. No network access is used.
"""
from __future__ import annotations
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json
import sympy as s
from structural_checks import prime_factors, phi, relations


def inverse_dilation(v: dict[int,F], p: int, n: int) -> dict[int,F]:
    """Apply (I-p^-2 T_p)^-1 in Q[Z/n], T_p e_a=e_{pa}."""
    ans: dict[int,F] = {}
    q=F(1,p*p)
    for a,c in v.items():
        orbit=[]; pos={}; b=a
        while b not in pos:
            pos[b]=len(orbit); orbit.append(b); b=p*b%n
        start=pos[b]; period=len(orbit)-start
        for k,b in enumerate(orbit):
            weight=q**k if k<start else q**k/(1-q**period)
            ans[b]=ans.get(b,F(0))+c*weight
    return {a:c for a,c in ans.items() if c}


def model(n: int):
    if n<3: raise ValueError('n must be >=3')
    w={1:F(1)}
    for p in prime_factors(n): w=inverse_dilation(w,p,n)
    z=s.Symbol('z'); pol=s.Poly(s.cyclotomic_poly(n,z),z,domain=s.QQ)
    d=phi(n)
    powers=[]
    for a in range(n):
        r=s.rem(s.Poly(z**a,z,domain=s.QQ),pol)
        powers.append(s.Matrix([r.nth(i) for i in range(d)]))
    alphas=[]
    for a in range(n):
        v=s.zeros(d,1)
        for b,c in w.items():
            v+=s.Rational(c.numerator,c.denominator)*(powers[a*b%n]-powers[-a*b%n])
        alphas.append(v)
    return alphas,powers


def verify(n: int) -> dict:
    alphas,powers=model(n)
    d=phi(n)//2
    primitive=[a for a in range(1,(n-1)//2+1) if gcd(a,n)==1]
    primitive_rank=s.Matrix.hstack(*(alphas[a] for a in primitive)).rank()
    continuous_rank=s.Matrix.hstack(*(alphas[a] for a in range(1,d+1))).rank()
    for row in relations(n):
        v=s.zeros(phi(n),1)
        for a,c in row.items(): v+=c*alphas[a]
        assert not any(v),('distribution failure',n,row)
    assert primitive_rank==d
    assert continuous_rank==d
    return {'N':n,'expected_dimension':d,'primitive_Q_rank':primitive_rank,
            'continuous_Q_rank':continuous_rank,'distribution_relations_zero':True}


def verify_naturality(n: int,m: int) -> dict:
    if m%n: raise ValueError('n must divide m')
    old,_=model(n); new,powers=model(m)
    # Embed K_n into K_m by zeta_n -> zeta_m^(m/n).
    embed=s.Matrix.hstack(*(powers[(m//n)*k%m] for k in range(phi(n))))
    for a in range(n):
        w={a:F(1)}
        for p in prime_factors(m):
            if n%p:
                w=inverse_dilation(w,p,n)
        rhs=s.zeros(phi(n),1)
        for b,c in w.items(): rhs+=s.Rational(c.numerator,c.denominator)*old[b]
        assert embed*rhs==new[(m//n)*a]
    return {'N':n,'M':m,'naturality_verified':True}

if __name__=='__main__':
    rows=[]
    for n in range(3,41):
        rows.append(verify(n))
    pairs=[(3,6),(3,9),(4,8),(4,12),(5,15),(6,12),(8,24),(9,36),(10,30),(12,36)]
    nat=[verify_naturality(n,m) for n,m in pairs]
    data={'scope':'Exact algebraic-model checks only, not numerical period independence.',
          'all_N_3_through_40':rows,'naturality_checks':nat}
    path=Path(__file__).with_name('algebraic_model_results.json')
    path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
    print('PASS',len(rows),'levels;',len(nat),'naturality pairs. Wrote',path)
