#!/usr/bin/env python3
"""Larger finite Mellin matrices and polynomial-degree checks."""
from core import *
from verify_mellin import construct
from pathlib import Path
import json,time

def run():
    rows=[];degrees=[]
    for M in [8,10,12]:
        C=Field(M);q=(1,-2)
        for n,m in [(3,0),(4,0),(3,3)]:
            H,aux=construct(C,q,n,m);d=C.det(H);dd=C.denominator(d);assert d!=C.z
            aid,other,_=mellin_bounds(n,F(3*M),C.polybound(aux['Z']),m)
            net=int(dd['ideal_denominator_norm'])*aid*other**(C.r-1)
            rows.append(dict(M=M,q=q,n=n,m=m,dimension=len(H),residue_rank=2*n+1,**dd,
                             arch_identity=fs(aid),arch_other=fs(other),log_net=lf(net),passes=net<1))
            print('extended',M,n,m,len(H),lf(net),flush=True)
        for n in [1,2]:
            H,aux=construct(C,q,n,0);inds=aux['index']; fm=aux['period_coefficient'];N=len(H)
            D=[[fm if i+k==j+l else C.z for k,l in inds] for i,j in inds]
            vals=[C.det([[H[i][j]+C.rat(z)*D[i][j] for j in range(N)] for i in range(N)]) for z in range(N+1)]
            order=0; highest=0
            while vals:
                if any(v!=C.z for v in vals):highest=order
                if order>2*n+1:assert all(v==C.z for v in vals)
                vals=[vals[i+1]-vals[i] for i in range(len(vals)-1)];order+=1
            degrees.append(dict(M=M,n=n,dimension=N,rank_bound=2*n+1,exact_polynomial_degree=highest))
    return dict(cases=len(rows),passes=sum(r['passes'] for r in rows),rows=rows,polynomial_degree_checks=degrees)
if __name__=='__main__':
    t=time.monotonic();r=run();r['seconds']=time.monotonic()-t
    Path(__file__).with_name('extension_results.json').write_text(json.dumps(r,indent=2),encoding='utf8')
    print('DONE',r['seconds'],flush=True)
