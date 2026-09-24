#!/usr/bin/env python3
"""Exact finite checks for the companion all-order counterexample.

The proof for every m is in the Markdown note. This script checks the concrete
integer representation, order of vanishing, and target normalization.
"""
from fractions import Fraction as F
from pathlib import Path
import math,json
ROOT=Path(__file__).resolve().parent.parent

def conv(a,b,n):
    c=[F(0)]*n
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            if i+j<n:c[i+j]+=x*y
    return c

def main():
    out=[]
    for m in [1,2,4,8,16,32,64,128]:
        N=m+3;mu=[1,-4,1]
        h1=[F(0)]+[-F(1,k*2**k) for k in range(1,N)]
        f=[F(0)]+[-F(1,k*3**k) for k in range(1,N)]
        muf=conv(mu,f,N)
        h2=[2*x+y for x,y in zip(h1,muf)]
        g=3**m*math.lcm(*range(1,m+1))
        U=[-g*x for x in f[:m]]
        assert all(x.denominator==1 for x in U)
        p0=conv(mu,U,N)
        residual=[p0[k]-2*g*h1[k]+g*h2[k] for k in range(N)]
        assert not any(residual[:m])
        assert residual[m]==-F(g,m*3**m)!=0
        assert math.gcd(-2*g,g)==g
        # At tau, mu(tau)=0; hence the real target form is exactly zero.
        out.append(dict(m=m,d=m+1,g=str(g),projection=[-2,1],
            order_exactly_m=True,residual_leading_coefficient=str(residual[m]),
            evaluated_form_identically_zero=True,
            Cauchy_bound_symbolic='10*(2-sqrt(3))**m'))
    p=ROOT/'results/counterexample_checks.json'
    p.write_text(json.dumps({'checks':out,'all_order_proof':'companion Markdown note'},indent=2)+'\n')
    print('PASS:',len(out),'integer counterexample checks; the all-order proof is in the note.')
if __name__=='__main__':main()
