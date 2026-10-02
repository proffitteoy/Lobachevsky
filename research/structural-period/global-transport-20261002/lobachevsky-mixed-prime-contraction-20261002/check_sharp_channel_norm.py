#!/usr/bin/env python3
"""Exact regressions for the separate factor-7 addendum; frozen files unchanged."""
from fractions import Fraction as F
from math import gcd
import json
from pathlib import Path

cases=[]
for p,r in [(5,7),(5,11),(11,29),(13,23),(17,19)]:
    m=p*r
    for seed in range(5):
        v=[((13*i*i+(7+seed)*i+3)%19)-9 for i in range(m)]
        q=[v[i]-v[-i-1] for i in range(m)]
        d=[q[i]-q[i-1] for i in range(m)]
        h1=[3*d[i]+d[(i+1)%m] for i in range(m)]
        h3=[-d[i]-3*d[(i+1)%m] for i in range(m)]
        delta=max([abs(h1[i]) for i in range(m) if gcd(4*i+1,m)==1]+
                  [abs(h3[i]) for i in range(m) if gcd(4*i+3,m)==1])
        assert 2*max(map(abs,d))<=5*delta
        assert max(map(abs,h1+h3))<=7*delta
        for i in range(m):
            assert F(8,3)*d[i]-F(1,3)*h3[i] == h1[i]
            assert -F(8,3)*d[(i+1)%m]-F(1,3)*h1[i] == h3[i]
            t=4*i+1
            if gcd(t,m)>1 and gcd(t+2,m)>1:
                assert all(gcd(t+j,m)==1 for j in (-4,-2,4,6))
    tau=F(p+r-1,(p-1)*(r-1))
    assert (7*tau<1)==((p-8)*(r-8)>56)
    cases.append(dict(primes=[p,r],contraction_factor=str(7*tau),covered=7*tau<1))
result={'channel_algebra':'passed','cases':cases,'scope':'Finite implementation checks only; the addendum supplies the uniform proof.'}
Path(__file__).with_name('sharp-channel-check-results.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
