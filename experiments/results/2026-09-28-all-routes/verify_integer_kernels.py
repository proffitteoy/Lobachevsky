#!/usr/bin/env python3
"""Compare two positive integer shift filters of identical degree 6B.
The squared cubic has sup 108^-B, versus 64^-B for the beta kernel.
Their -1 atoms have weights 36^B and 8^B, respectively.
"""
from __future__ import annotations
import json, math
from fractions import Fraction as F
from pathlib import Path
from itertools import combinations
import sympy as sp
from verify_all_routes import RealCyclotomic, fstr, logf
x=sp.Symbol('x');rows=[]
for M in [8,10,12,16,30]:
    C=RealCyclotomic(M)
    for q in C.directions():
        mass=M*sum(map(abs,q));vals=[C.zero]
        for n in range(8*3+C.r+3):
            R=sum((C.U(q,a)*C.rat(F(1,(a+C.h*n)**2)) for a in range(1,C.h)),C.zero)
            vals.append(R-vals[-1])
        for B in [2,3]:
            for mode,pol,S,atomval in [
                ('balanced_degree_6B',(x*(1-x))**(3*B),F(1,64**B),8**B),
                ('squared_cubic_degree_6B',(x*x*(1-x)**2*(1-2*x)**2)**B,F(1,108**B),36**B)]:
                poly=sp.Poly(pol,x);cs=[int(poly.nth(i)) for i in range(6*B+1)]
                assert abs(sum(c*((-1)**j) for j,c in enumerate(cs)))==atomval
                W=[sum((C.rat(c)*vals[1+i+l] for l,c in enumerate(cs)),C.zero) for i in range(2*B+C.r-2)]
                I=list(range(B));b=C.determinant([[W[i+j] for j in range(B)] for i in I])
                if b==C.zero:
                    for It in combinations(range(B+C.r-1),B):
                        trial=C.determinant([[W[i+j] for j in range(B)] for i in It])
                        if trial!=C.zero: I=list(It);b=trial;break
                assert b!=C.zero
                E=sum(I)-B*(B-1)//2
                aid=F(B**B,math.factorial(B))*B**E*F(1,4**((B-1)**2))*(mass*S)**B
                extra=F((B-1)**(B-1),math.factorial(B-1))*B**E*F(4**(B-1),4**((B-2)**2))*(mass*S)**(B-1)*mass*atomval
                ao=aid+extra;dd=C.denominator_data(b)
                net=int(dd['denominator_ideal_norm'])*aid*ao**(C.r-1)
                rows.append(dict(M=M,r=C.r,q=q,B=B,mode=mode,degree=6*B,rows=I,
                    kernel_sup_bound=fstr(S),negative_atom_weight=str(atomval),arch_id=fstr(aid),arch_other=fstr(ao),
                    log_net_bound=logf(net),pass_under_hypothesis=bool(net<1),**dd))
    print('integer kernels',M,'cases',len(rows),flush=True)
report=dict(total=len(rows),passed=sum(r['pass_under_hypothesis'] for r in rows),
            scope='Finite exact comparison, not a universal theorem on denominator growth.',rows=rows)
Path(__file__).with_name('integer_kernel_results.json').write_text(json.dumps(report,indent=2),encoding='utf8')
print('DONE',report['total'],report['passed'])
