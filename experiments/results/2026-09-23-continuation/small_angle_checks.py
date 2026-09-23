"""Numerical sanity checks for analytically proved bounds.

mpmath evaluations are NOT interval certificates. All cancellation conditions
are classified using exact integer arithmetic. The proof is in the notes.
"""
from __future__ import annotations
from itertools import product
from math import isqrt
from pathlib import Path
import json
import mpmath as mp
from structural_checks import prime_factors


def threshold(j: int,h: int) -> int:
    if j<2 or h<1: raise ValueError('J>=2 and H>=1 are required')
    return 16*j**(h*j*(j+1)//2)


def log_exponents(c: list[int]) -> dict[int,int]:
    result={}
    for j,v in enumerate(c,1):
        for p in prime_factors(j):
            m=j; e=0
            while m%p==0: m//=p; e+=1
            result[p]=result.get(p,0)+v*j*e
    return {p:e for p,e in result.items() if e}


def classification(c: list[int]) -> dict:
    m1=sum(j*v for j,v in enumerate(c,1))
    logs=log_exponents(c)
    first=next((k for k in range(len(c))
                if sum(v*j**(2*k+1) for j,v in enumerate(c,1))),None)
    return {'M1':m1,'prime_log_exponents':logs,'first_nonzero_odd_moment_index':first}


def value(c: list[int],n: int) -> mp.mpf:
    return mp.fsum(v*mp.im(mp.polylog(2,mp.exp(2j*mp.pi*j/n)))/2
                   for j,v in enumerate(c,1) if v)

if __name__=='__main__':
    mp.mp.dps=180
    rows=[]
    for j,h in [(2,1),(3,1),(4,1),(4,2)]:
        n=threshold(j,h)
        vals=[mp.im(mp.polylog(2,mp.exp(2j*mp.pi*a/n)))/2 for a in range(1,j+1)]
        minimum=mp.inf; arg=None; count=0
        for c in product(range(-h,h+1),repeat=j):
            if not any(c): continue
            v=abs(mp.fsum(a*b for a,b in zip(c,vals))); count+=1
            if v<minimum: minimum=v; arg=c
        bound=mp.pi/(4*j*j*mp.mpf(n)**(2*j-1))
        assert minimum>bound
        rows.append({'J':j,'H':h,'N':str(n),'nonzero_vectors_evaluated':count,
                     'minimum_absolute_value':mp.nstr(minimum,40),'argmin':arg,
                     'theorem_bound':mp.nstr(bound,40),'numeric_check_passed':True})
    balanced=[]
    for c in [[4,-4,0,1],[-32,36,0,-12,0,0,0,1]]:
        j=len(c); h=max(map(abs,c)); n=2*isqrt(h)*j**(j+1)
        assert isqrt(h)**2==h
        cl=classification(c)
        assert cl['M1']==0 and not cl['prime_log_exponents']
        v=abs(value(c,n)); bound=mp.pi/(4*j*j*mp.mpf(n)**(2*j-1))
        assert v>bound
        balanced.append({'coefficients':c,'J':j,'H':h,'N':str(n),
                         'classification':cl,'absolute_value':mp.nstr(v,40),
                         'theorem_bound':mp.nstr(bound,40),'numeric_check_passed':True})
    for j in range(2,26):
        for h in range(1,11):
            q=j**(h*j*(j+1)//2)
            assert 2*q>=h*j**4
            assert q*q>=h*j**(2*j+2)
    data={'scope':'Non-rigorous floating-point sanity checks; not interval certificates.',
          'working_decimal_digits':mp.mp.dps,'general_bound_examples':rows,
          'balanced_cancellation_examples':balanced,
          'integer_inequality_sanity_checks':{'J_range':[2,25],'H_range':[1,10],'passed':True}}
    path=Path(__file__).with_name('small_angle_results.json')
    path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
    print('PASS',sum(r['nonzero_vectors_evaluated'] for r in rows),'general vectors and',len(balanced),'balanced examples.')
    print('Wrote',path)
