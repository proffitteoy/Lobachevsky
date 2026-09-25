#!/usr/bin/env python3
"""Independent exact checks of the finite half-period anchor basis theorem.

These are finite checks. The proof for every even M is in RESULTS_ZH.md.
"""
import json
from pathlib import Path
import sympy as sp
from verify_core import RealCyclotomic, fs, js

rows=[]
for M in range(4,42,2):
    K=RealCyclotomic(M)
    anchor=K.anchor(M//2)
    D=fs(sp.Matrix([[sp.Rational(c.numerator,c.denominator) for c in row]
                    for row in anchor]).det())
    assert D!=0
    rows.append(dict(M=M,r=K.r,coordinate_determinant=D))

exceptional=[]
for f,P in [(3,2),(3,10),(5,2),(5,6)]:
    def ch(n):
        if f==3:
            return {0:0,1:1,2:-1}[n%3]
        return {0:0,1:1,2:sp.I,3:-sp.I,4:-1}[n%5]
    H=sp.expand(sum(sp.mobius(d)*sp.conjugate(ch(d))*d*
                    sum(ch(j)/sp.Integer(j)**2 for j in range(1,f*d//2+1))
                    for d in sp.divisors(P)))
    assert H!=0
    exceptional.append(dict(conductor=f,radical=P,real=fs(sp.re(H)),imag=fs(sp.im(H))))

out=Path(__file__).resolve().parent/'ANCHOR_VERIFICATION.json'
out.write_text(json.dumps(js(dict(even_denominators=rows,exceptions=exceptional)),
                          indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
print(f'PASS: {len(rows)} exact half-period bases and all four exceptional character calculations.')
