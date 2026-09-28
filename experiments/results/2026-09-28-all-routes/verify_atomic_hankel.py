#!/usr/bin/env python3
"""Exact unweighted-tail Hankel tests. Nonidentity periods give one atom at -1,
not an interval. This substantially improves the all-embedding majorant.
All pass/fail comparisons and denominator ideals use exact arithmetic.
"""
from __future__ import annotations
import argparse, json, math, time
from fractions import Fraction as F
from pathlib import Path
from itertools import combinations
from verify_all_routes import RealCyclotomic, fstr, logf

def run(Ms):
    out=[]
    for M in Ms:
        C=RealCyclotomic(M)
        Bs=[2,3,4] if M==30 else ([2,3,4,6,8] if C.r<=2 else [2,3,4,6])
        for q in C.directions():
            mass=M*sum(map(abs,q)); maxcut=6*max(Bs)+C.r+2
            vals=[C.zero]
            for n in range(maxcut):
                residue=sum((C.U(q,a)*C.rat(F(1,(a+C.h*n)**2)) for a in range(1,C.h)),C.zero)
                vals.append(residue-vals[-1])
            for B in Bs:
                for mode,n0,K in [('base',1,0),('balanced',B,B),('twice',2*B,2*B),('asymmetric',2*B,B)]:
                    W=[sum((C.rat((-1)**l*math.comb(K,l))*vals[n0+i+l] for l in range(K+1)),C.zero)
                       for i in range(2*B+C.r-2)]
                    I=list(range(B))
                    b=C.determinant([[W[i+j] for j in range(B)] for i in I])
                    if b==C.zero:
                        for It in combinations(range(B+C.r-1),B):
                            trial=C.determinant([[W[i+j] for j in range(B)] for i in It])
                            if trial!=C.zero: I=list(It);b=trial;break
                    assert b!=C.zero, (M,q,B,mode)
                    E=sum(I)-B*(B-1)//2
                    q0=F(1) if K==0 else F(n0,n0+K)**n0*F(K,n0+K)**K
                    schur=B**E
                    aid=F(B**B,math.factorial(B))*schur*F(1,4**((B-1)**2))*(mass*q0)**B
                    atom=F((B-1)**(B-1),math.factorial(B-1))*schur*F(4**(B-1),4**((B-2)**2))*(mass*q0)**(B-1)*mass*2**K
                    aother=aid+atom
                    dd=C.denominator_data(b)
                    net=int(dd['denominator_ideal_norm'])*aid*aother**(C.r-1)
                    out.append(dict(M=M,r=C.r,q=q,B=B,mode=mode,n0=n0,K=K,rows=I,schur_degree=E,
                        kernel_sup_bound=fstr(q0),arch_id=fstr(aid),arch_other=fstr(aother),
                        log_net_bound=logf(net),pass_under_hypothesis=bool(net<1),**dd))
        print('atomic',M,'cases',len(out),flush=True)
    return out

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--M',type=int,nargs='+',default=[8,10,12,16,30]);p.add_argument('--out',type=Path,default=Path(__file__).parent/'atomic_hankel_results.json');a=p.parse_args()
    t=time.monotonic();rows=run(a.M)
    report=dict(scope='Exact conditional all-embedding norm majorants; finite tests do not establish an infinite subsequence.',
                total=len(rows),passed=sum(row['pass_under_hypothesis'] for row in rows),elapsed_seconds=time.monotonic()-t,rows=rows)
    a.out.write_text(json.dumps(report,indent=2),encoding='utf8')
    print('DONE',report['total'],report['passed'],'best log net',min(x['log_net_bound'] for x in rows),'seconds',report['elapsed_seconds'])
