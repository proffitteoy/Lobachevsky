#!/usr/bin/env python3
"""Independent polynomial-moment check of both period-free Mellin blocks.
The identities (t^(2h)-1)/(1+t^h)=t^h-1 and its squared variant
remove the cyclotomic denominator before any integration.
"""
from core import *
from verify_mellin import construct
from pathlib import Path
import json,time

def polynomial_moment(C,cs,a,b):
    return sum((v/C.rat((a+j+1)*(b+j+1)) for j,v in enumerate(cs) if v!=C.z),C.z)

def run():
    rows=[];checks=0
    for M in [8,10,12]:
        C=Field(M);q=(1,-2)
        for n,m in [(1,0),(1,1),(2,0),(2,2),(3,0)]:
            H,aux=construct(C,q,n,m);T=hyperbola_basis(C,n)
            transformed=C.mm(C.mm(T,H),C.trans(T));cut=2*n+1
            f_t=[C.z]*(C.h*(len(aux['F'])-1)+1)
            for j,v in enumerate(aux['F']):f_t[C.h*j]=v
            P=[C.U(q,v) for v in range(1,C.h)]
            common=poly_mul(f_t,P,C.z)
            first=[C.z]*(C.h+1);first[0]=-C.o;first[-1]=C.o
            second=[C.z]*(3*C.h+1)
            for j,c in enumerate([1,-1,-1,1]):second[C.h*j]=C.rat(c)
            cross=poly_mul(common,first,C.z)
            internal=poly_mul(common,second,C.z)
            boundary=[(i,0) for i in range(n+1)]+[(0,j) for j in range(1,n+1)]
            inside=[(i,j) for i in range(n) for j in range(n)]
            local=0
            for a,(i,j) in enumerate(boundary):
                for b,(k,l) in enumerate(inside):
                    value=polynomial_moment(C,cross,M*(i+k),M*(j+l))
                    assert value==transformed[a][cut+b]
                    local+=1
            for a,(i,j) in enumerate(inside):
                for b,(k,l) in enumerate(inside):
                    value=polynomial_moment(C,internal,M*(i+k),M*(j+l))
                    assert value==transformed[cut+a][cut+b]
                    local+=1
            checks+=local
            rows.append(dict(M=M,q=q,n=n,m=m,checked_entries=local,
                             mixed_weight_degree=len(cross)-1,internal_weight_degree=len(internal)-1,
                             interior_dimension=n*n,all_equal=True))
    return dict(cases=len(rows),exact_entry_checks=checks,rows=rows,
                limits='Exact polynomial identities support the report; no asymptotic denominator estimate is inferred.')
if __name__=='__main__':
    t=time.monotonic();data=run();data['seconds']=time.monotonic()-t
    Path(__file__).with_name('block_polynomial_results.json').write_text(json.dumps(data,indent=2),encoding='utf8')
    print('DONE',data['cases'],data['exact_entry_checks'],data['seconds'])
