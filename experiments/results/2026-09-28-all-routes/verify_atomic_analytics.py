#!/usr/bin/env python3
"""Independent 100-decimal diagnostics of positive-measure and rank-one-atom
bounds for the new integer kernels. No relation is assumed numerically.
"""
from __future__ import annotations
import json
from fractions import Fraction
from pathlib import Path
import mpmath as mp
import sympy as sp
mp.mp.dps=100
ROOT=Path(__file__).resolve().parent
x=sp.Symbol('x')
def rat(s):
    f=Fraction(s);return mp.mpf(f.numerator)/f.denominator
out=[]
rows=json.loads((ROOT/'integer_kernel_results.json').read_text())['rows']
cache={}
for row in rows:
    M=row['M'];B=row['B']
    if M not in [8,12,30] or B!=2:continue
    h=M//2;theta=2*mp.pi/M
    I=[a for a in range(1,h) if __import__('math').gcd(a,M)==1]
    nmax=8*B+len(I)+1
    if M not in cache:
        cache[M]=[[((mp.polygamma(1,(mp.mpf(v)/h+n)/2)-mp.polygamma(1,(mp.mpf(v)/h+n+1)/2))/(4*h*h))
                   for n in range(nmax+1)] for v in range(1,h)]
    pol=(x*(1-x))**(3*B) if row['mode'].startswith('balanced') else (x*x*(1-x)**2*(1-2*x)**2)**B
    cs=[int(sp.Poly(pol,x).nth(l)) for l in range(6*B+1)]
    for embedding in I:
        U=[sum(q*mp.sin(embedding*a*v*theta)/mp.sin(embedding*theta) for q,a in zip(row['q'],I)) for v in range(1,h)]
        true=[sum(u*cache[M][v][n] for v,u in enumerate(U)) for n in range(nmax+1)]
        fake=[v-(-1)**n*true[0] for n,v in enumerate(true)]
        def determinant(seq):
            return abs(mp.det(mp.matrix([[sum(c*seq[1+i+j+l] for l,c in enumerate(cs)) for j in range(B)] for i in row['rows']])))
        dt=determinant(true);df=determinant(fake)
        aid=rat(row['arch_id']);aother=rat(row['arch_other'])
        assert dt<aid and df<aother,(row,embedding,dt,aid,df,aother)
        out.append(dict(M=M,q=row['q'],B=B,mode=row['mode'],embedding=embedding,
                        true_measure_det_over_bound=mp.nstr(dt/aid,30),
                        algebraic_atom_det_over_bound=mp.nstr(df/aother,30)))
report=dict(scope='100-decimal diagnostics, not a proof; the true moment determinant and algebraic fake-tail determinant are kept distinct.',
            total=len(out),rows=out)
(ROOT/'atomic_analytic_diagnostics.json').write_text(json.dumps(report,indent=2),encoding='utf8')
print('Atomic analytical diagnostics:',len(out))
