#!/usr/bin/env python3
"""Check A_N = A_(primitive) pi_U R_N as an exact MATRIX IDENTITY.

Different from the author's row-space checker: no rational matrix inverse or
rational-function inverse is used. R_N is built by summing eventually periodic
p-power orbits, and cotangents by a differentiated geometric-sum polynomial.
"""
from math import gcd
from collections import defaultdict
import sympy as sp
from independent_checks import X, cot_column


def smooth_weights(N):
    weights={1:sp.Rational(1)}
    for p,v in sp.factorint(N).items():
        m=N//p**v
        local=defaultdict(lambda:sp.Rational(0))
        for j in range(v):
            local[pow(p,j,N)]+=sp.Rational(1,p**j)
        if m>1:
            period=int(sp.n_order(p,m))
            for j in range(v,v+period):
                local[pow(p,j,N)]+=sp.Rational(1,p**j)/(1-sp.Rational(1,p**period))
        # If m=1, all terms j>=v evaluate f(0)=0, so they are omitted.
        new=defaultdict(lambda:sp.Rational(0))
        for a,x in weights.items():
            for b,y in local.items():
                new[(a*b)%N]+=x*y
        weights=new
    return weights


def check(N):
    d=(N-1)//2
    allowed=[u for u in range(1,d+1) if gcd(u,N)==1]
    R=sp.zeros(len(allowed),d)
    weights=smooth_weights(N)
    for row,u in enumerate(allowed):
        for m,c in weights.items():
            a=m*u%N
            if a==0 or 2*a==N:
                continue
            if 2*a>N:
                R[row,N-a-1]-=c
            else:
                R[row,a-1]+=c
    mod=sp.Poly(sp.cyclotomic_poly(N,X),X,domain=sp.QQ)
    A=sp.Matrix.hstack(*[2*sp.Matrix(cot_column(N,j,mod)) for j in range(1,d+1)])
    AU=A.extract(range(A.rows),[u-1 for u in allowed])
    assert A==AU*R
    print(f'N={N}: A_N = A_primitive pi_U R_N exactly ({A.rows}x{A.cols} identity)',flush=True)


if __name__=='__main__':
    cases=list(range(3,61))+[63,70,75,77,81,90,99,105,110,126,150]
    for N in cases:
        check(N)
    print(f'PASS: {len(cases)} exact all-modulus map identities',flush=True)
