#!/usr/bin/env python3
"""High-precision diagnostics; these are not substitutes for exact proofs/bounds."""
from __future__ import annotations
import json
from fractions import Fraction
from pathlib import Path
import mpmath as mp
from verify_all_routes import RealCyclotomic

mp.mp.dps = 110
ROOT = Path(__file__).resolve().parent

def mpr(s):
    f = Fraction(s)
    return mp.mpf(f.numerator)/f.denominator

def tail(h, v, n=0):
    x = mp.mpf(v)/h+n
    return (mp.polygamma(1, x/2)-mp.polygamma(1, (x+1)/2))/(4*h*h)

rows = []
for d in json.loads((ROOT/'pade_constructions.json').read_text()):
    M=d['M']; h=M//2; n=d['n']
    S=mpr(d['bernstein_sup_bound']); pm=abs(mpr(d['p_minus_one']))
    common=mp.mpf(7)/4*(mp.mpf(3)/17)**n*S/pm
    for v,b in enumerate(d['rational_approximants'], 1):
        actual=abs(tail(h,v)-mpr(b)); bound=common/(v*v)
        assert actual < bound, (M,n,v,actual,bound)
        rows.append(dict(M=M,n=n,v=v,absolute_error=mp.nstr(actual,30),
                         rational_bound=mp.nstr(bound,30),
                         error_to_bound=mp.nstr(actual/bound,30)))

# Numerically check the analytic identity and determinant upper bound for TRUE
# weighted moments, without assuming that any tested q is an actual relation.
hankel=[]
for M in [8,10,12,16,30]:
    C=RealCyclotomic(M); h=C.h; th=2*mp.pi/M
    for q in C.directions():
        U=[sum(c*mp.sin(a*v*th)/mp.sin(th) for a,c in zip(C.I,q)) for v in range(1,h)]
        Q=sum(map(abs,q))
        def V(n): return sum(u*tail(h,v,n) for v,u in enumerate(U,1))
        for n in [0,1,4]:
            residue=sum(u/mp.mpf(v+h*n)**2 for v,u in enumerate(U,1))
            assert abs(V(n)+V(n+1)-residue)<mp.mpf('1e-100')
        for B in [2,3,4]:
            W=[V(n)/(n+1) for n in range(2*B+1)]
            det=abs(mp.det(mp.matrix([[W[1+i+j] for j in range(B)] for i in range(B)])))
            bound=mp.mpf(B)**B/mp.factorial(B)*mp.mpf(4)**(-(B-1)**2)*(M*Q)**B
            assert det<bound
            hankel.append(dict(M=M,q=q,B=B,absolute_true_moment_determinant=mp.nstr(det,30),
                               analytic_bound=mp.nstr(bound,30)))
report=dict(scope='110-decimal numerical diagnostics only; exact proof and rational certificates are in REPORT_ZH.md.',
            pade_residue_cases=len(rows),max_pade_error_ratio=max(float(x['error_to_bound']) for x in rows),
            hankel_cases=len(hankel),pade=rows,hankel=hankel)
(ROOT/'analytic_diagnostics.json').write_text(json.dumps(report,indent=2),encoding='utf8')
print('Padé residue diagnostics:',len(rows),'Hankel diagnostics:',len(hankel))
print('Largest Padé error/bound:',report['max_pade_error_ratio'])
