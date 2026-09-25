#!/usr/bin/env python3
"""Exact checks of normalized Kubert refinement weights; not Milnor B."""
from __future__ import annotations
from fractions import Fraction
from math import factorial
from pathlib import Path
import json
from sympy import primerange
from verify_exact import weights


def refinement_weights(s: int) -> list[Fraction]:
    if s < 1:
        raise ValueError('s must be positive')
    return [Fraction(2*(-1)**(m-1)*factorial(s)**2,
                     factorial(s-m)*factorial(s+m))
            for m in range(1,s+1)]


def main() -> None:
    moments=0
    for s in range(1,65):
        cc=refinement_weights(s)
        ww=weights(s)
        mu=sum((Fraction(w,m) for m,w in enumerate(ww,1)),Fraction())
        assert sum(cc)==1
        for m,(c,w) in enumerate(zip(cc,ww),1):
            assert c==Fraction(w,m)/mu
        for k in range(1,s):
            assert sum(c*m**(2*k) for m,c in enumerate(cc,1))==0
            moments+=1
    cases=0
    for pp in primerange(5,130):
        p=int(pp)
        for s in range(1,p):
            cc=refinement_weights(s)
            has_p_denominator=any(c.denominator%p==0 for c in cc)
            assert has_p_denominator==(2*s>=p)
            cases+=1
    out={'status':'ALL EXACT KUBERT WEIGHT CHECKS PASS; FINITE REGRESSIONS ONLY',
         'orders':64,'vanishing_even_moments':moments,
         'prime_order_denominator_checks':cases,
         'examples':[{ 's':s,'coefficients':[str(c) for c in refinement_weights(s)]}
                     for s in (2,3,6,7)]}
    Path(__file__).with_name('KUBERT_RESULTS.json').write_text(
        json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(out['status'])
    print('orders:',64,'vanishing even moments:',moments,'prime/order cases:',cases)
    for ex in out['examples']:
        print(ex)

if __name__=='__main__':
    main()
