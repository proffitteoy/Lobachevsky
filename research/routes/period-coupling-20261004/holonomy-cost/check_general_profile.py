#!/usr/bin/env python3
"""Finite exact verification of the general theorem's explicit safe certificate."""
from fractions import Fraction as Q
from math import factorial, lcm
from pathlib import Path
import json

def floor(x):return x.numerator//x.denominator

def profile(aa,bb):
    assert sum(aa)==sum(bb)
    pts=sorted({Q(k,a) for a in aa+bb for k in range(a+1)})
    steps=[]
    for a,b in zip(pts,pts[1:]):
        val=sum(floor(t*(a+b)/2) for t in aa)-sum(floor(t*(a+b)/2) for t in bb)
        assert val>=0
        steps.append((a,b,val))
    M=max(v for a,b,v in steps)
    first=[next(a for a,b,v in steps if v>=j) for j in range(1,M+1)]
    return steps,first

def L(n):
    v=1
    for k in range(1,n+1):v=lcm(v,k)
    return v

cases=[([2],[1,1]),([3],[1,1,1]),([2,3],[1]*5),([4],[2,1,1]),([6,1],[3,2,2])]
results=[]
for aa,bb in cases:
    steps,first=profile(aa,bb)
    M=len(first)
    for e in range(M+1):
        for k in range(1,81):
            num=k**e
            den=1
            for a in aa:num*=factorial(a*k)
            for b in bb:den*=factorial(b*k)
            assert num%den==0
            hk=num//den
            safe=1
            for t in first:safe*=L(floor(Q(k)/t))
            assert safe%hk==0,(aa,bb,e,k)
    results.append({'numerator_factors':aa,'denominator_factors':bb,'first_crossings':[str(t) for t in first],
                    'kappa':str(sum(1/t for t in first)),
                    'M':M,'e_checked':list(range(M+1)),'k_checked':80,
                    'step_profile':[[str(a),str(b),v] for a,b,v in steps]})
Path(__file__).with_name('GENERAL_PROFILE_REGRESSION.json').write_text(json.dumps(results,indent=2)+'\n')
print(json.dumps(results,indent=2))
