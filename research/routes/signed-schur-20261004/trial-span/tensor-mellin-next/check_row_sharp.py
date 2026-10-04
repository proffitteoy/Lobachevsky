#!/usr/bin/env python3
"""Fixed row-clearer regressions, using only Python's standard library.
No prime scan, matrix rank, determinant, network or external input.
The all-order theorem is proved in ROW_SHARP_COMPLETE_BLOCK_THEOREM_ZH.md.
"""
from collections import defaultdict
from math import comb, lcm
from pathlib import Path
import json

def legendre(n):
    return {j: (-1)**(n-j)*comb(n,j)*comb(n+j,j) for j in range(n+1)}

def correction(a,b):
    g,h=defaultdict(int),defaultdict(int)
    for i,ci in legendre(a).items():
        for j,cj in legendre(b).items():
            c=ci*cj
            g[max(i-j,0),max(j-i,0)]+=c
            g[i,j]-=c
            for ell in range(min(i,j)):
                h[max(i-j,0)+ell,max(j-i,0)+ell]-=c
    return ({ij:c for ij,c in g.items() if c},
            {ij:c for ij,c in h.items() if c})

def mul_uv_minus_one(h):
    g=defaultdict(int)
    for (i,j),c in h.items():
        g[i+1,j+1]+=c
        g[i,j]-=c
    return {ij:c for ij,c in g.items() if c}

fixtures=[]
for k in (2,4):
    rows=[]
    for n in (k,k-1):
        for a in range(1,n):
            b=n-a
            d=max(a,b)
            g,h=correction(a,b)
            assert g==mul_uv_minus_one(h)
            assert all(max(i,j)<=d for i,j in g)
            assert all(i+j<=n for i,j in g)
            assert all(max(i,j)<=d-1 for i,j in h)
            assert all(i+j<=n-2 for i,j in h)
            # S1=(z^12-1)rho has z degree <=16.
            # S2=(z^12-1)^2 rho has z degree <=28.
            E_axis_max=12*(d-1+k)+16+1
            E_sum_max=12*(n-2+k)+2*16+2
            D_axis_max=12*(d-1+k-2)+28+1
            D_sum_max=12*(n-2+k-2)+2*28+2
            U,S=12*(k+d)+5,24*k+10
            assert E_axis_max<=U and D_axis_max<=U
            assert E_sum_max<=S and D_sum_max<=S
            rows.append({'a':a,'b':b,'d':d,'U':U,'S':S})
    assert len(rows)==2*k-3
    fixtures.append({'k':k,'rows':rows})

integer_fixtures=[]
for A,B,U,S in ((16,8,16,24),(25,9,25,34),(27,16,27,43),(32,32,32,64)):
    assert max(A,B)<=U and A+B<=S
    clearer=lcm(*range(1,U+1))*lcm(*range(1,S//2+1))
    assert clearer%(A*B)==0
    integer_fixtures.append({'A':A,'B':B,'U':U,'S':S})

out={'status':'PASS','scope':'Fixed degree and integer-LCM regressions only; all-order conclusion is a symbolic proof',
     'dependencies':'Python standard library only',
     'tensor_degree_fixtures':fixtures,'prime_power_sensitive_integer_fixtures':integer_fixtures,
     'prime_scan':False,'matrix_rank':False,'determinant':False}
Path(__file__).with_name('ROW_SHARP_EXACT_CHECKS.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(out,ensure_ascii=False))
