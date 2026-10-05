#!/usr/bin/env python3
"""Rebuild the supplied symmetric determinants in Z[sqrt(3)] with Python integers.
Run in a restored external package layout; frozen .matrix and .det files are read-only.
"""
from pathlib import Path
from math import comb
import json,sys,time
ROOT=Path(__file__).resolve().parent
sys.set_int_max_str_digits(0)

def verify(name):
    started=time.perf_counter()
    tokens=(ROOT/'input/Lobachevsky_continuation_20261005'/(name+'.matrix')).read_text().split()
    n,k,L=map(int,tokens[:3])
    assert len(tokens)==3+2*(n*n+n*k+k*k)
    it=iter(map(int,tokens[3:3+2*n*n]))
    A=[[(next(it),next(it)) for _ in range(n)] for _ in range(n)]
    assert all(A[i][j]==A[j][i] for i in range(n) for j in range(n))
    previous=(1,0);divisions=0
    for i in range(n-1):
        pa,pb=A[i][i]
        assert pa or pb,('zero pivot',name,i)
        da,db=previous;norm=da*da-3*db*db
        assert norm
        pivot_row=A[i]
        for j in range(i+1,n):
            ca,cb=pivot_row[j];row=A[j]
            for ell in range(j,n):
                xa,xb=row[ell];ra,rb=pivot_row[ell]
                za=pa*xa+3*pb*xb-ca*ra-3*cb*rb
                zb=pa*xb+pb*xa-ca*rb-cb*ra
                if i:
                    aa,rem_a=divmod(za*da-3*zb*db,norm)
                    bb,rem_b=divmod(zb*da-za*db,norm)
                    assert rem_a==rem_b==0,('non-exact division',name,i,j,ell)
                    za,zb=aa,bb;divisions+=1
                row[ell]=(za,zb)
        previous=(pa,pb)
        if i%20==0 or i==n-2:
            print(f'{name}: pivot {i+1}/{n-1}, {time.perf_counter()-started:.1f}s',flush=True)
    frozen=list(map(int,(ROOT/(name+'.det')).read_text().split()))
    assert frozen==[n,L,*A[-1][-1]],('determinant mismatch',name)
    assert divisions==comb(n,3)
    return {'internal_dimension':n,'all_frozen_integer_tokens_equal':True,
            'exact_quadratic_divisions':divisions,'exact_integer_divisions':2*divisions,
            'elapsed_seconds':time.perf_counter()-started}

if __name__=='__main__':
    results={name:verify(name) for name in ('minus','plus')}
    assert sum(r['exact_quadratic_divisions']for r in results.values())==1943985
    (ROOT/'determinant_replay.recomputed.json').write_text(json.dumps(results,indent=2)+'\n')
    print('Both exact determinants match; 3,887,970 integer divisions checked.',flush=True)