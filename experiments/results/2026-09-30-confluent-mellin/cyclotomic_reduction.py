#!/usr/bin/env python3
"""Verify power integral bases and the exact rank-r primitive moment reduction."""
import json
from pathlib import Path
import sympy as sp
from sympy.polys.numberfields.basis import round_two
from verify import Field,POLYS

if __name__=='__main__':
    x=sp.symbols('x');out=[]
    for M in [8,10,12,16,30]:
        K=Field(POLYS[M],M);h=M//2
        f=sp.Poly(sum(c*x**i for i,c in enumerate(POLYS[M])),x)
        O,disc=round_two(f)
        assert disc==f.discriminant(), 'power basis is not the integral basis'
        u=[K.zero,K.one]
        for k in range(1,h-1):u.append(K.t*u[-1]-u[-2])
        T=sp.Matrix([[sp.Rational(u[v].c[j].numerator,u[v].c[j].denominator) for v in range(1,h)] for j in range(K.r)])
        assert T.rank()==K.r
        out.append(dict(M=M,h=h,r=K.r,field_discriminant=str(disc),power_basis_is_integral=True,
            residue_conditions=h-1,reduced_conditions=K.r,
            matrix=[[str(x) for x in row] for row in T.tolist()],
            kernel_basis=[[str(x) for x in a] for a in T.nullspace()]))
    Path('cyclotomic_reduction.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
    print('Verified 5 integral power bases and 5 rank-r reductions.')
