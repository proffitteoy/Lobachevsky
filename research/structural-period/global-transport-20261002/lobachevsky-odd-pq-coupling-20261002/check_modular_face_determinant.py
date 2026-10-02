#!/usr/bin/env python3
from collections import defaultdict
from fractions import Fraction
from pathlib import Path
import json


def stencil(p):
    c={0:1}
    for step in [2,2,2,4]:
        d=defaultdict(int)
        for a,v in c.items():
            for j in range(p): d[a+step*j]+=v
        c=dict(d)
    return {a-5*(p-1):v for a,v in c.items()}


def odd_basis_value(n,index,basis):
    index%=n
    return int(index==basis)-int(index==n-basis)


def matrix(p,r):
    N=p*r
    wp,wr=stencil(p),stencil(r)
    columns=[(p,a) for a in range(1,(r+1)//2)]+[(r,a) for a in range(1,(p+1)//2)]
    rows=columns
    result=[]
    for row_prime,a in rows:
        line=[]
        for col_prime,b in columns:
            modulus=N//col_prime
            w=wp if col_prime==p else wr
            val=sum(c*odd_basis_value(modulus,(row_prime*a-s)//col_prime,b)
                    for s,c in w.items() if (row_prime*a-s)%col_prime==0)
            val*=row_prime
            if row_prime==col_prime:
                val-=odd_basis_value(modulus,row_prime*a,b)
            line.append(val)
        result.append(line)
    return result


def detmod(A,p):
    A=[[a%p for a in row] for row in A]
    d=1
    for k in range(len(A)):
        pivot=next((j for j in range(k,len(A)) if A[j][k]),None)
        if pivot is None: return 0
        if pivot!=k: A[pivot],A[k]=A[k],A[pivot]; d=-d
        v=A[k][k]; d=d*v%p; inv=pow(v,-1,p)
        for j in range(k+1,len(A)):
            factor=A[j][k]*inv%p
            for i in range(k,len(A)):
                A[j][i]=(A[j][i]-factor*A[k][i])%p
    return d%p


def order(a,p):
    x=a%p; n=1
    while x!=1: x=x*a%p; n+=1
    return n


def check(p,r):
    C=matrix(p,r)
    n=(r-1)//2
    top=[row[:n] for row in C[:n]]
    lower=[row[n:] for row in C[n:]]
    assert all(C[i][j]%p==0 for i in range(n) for j in range(n,len(C)))
    expected=1
    for j in range(1,p-1,2): expected=expected*(pow(r,4,p)-pow(r,j,p))%p
    assert detmod(lower,p)==expected
    actual=detmod(C,p)
    assert actual==detmod(top,p)*expected%p
    op=order(r,p)
    assert (actual!=0)==(op%2==0)
    return {'p':p,'r':r,'order_r_mod_p':op,'det_mod_p':actual,
            'lower_det_mod_p':expected,'covered_by_this_orientation':op%2==0}

if __name__=='__main__':
    cases=[check(p,r) for p,r in [(3,5),(3,13),(5,11),(5,13),(7,19),(7,37),(11,13),(13,17)]]
    result={'modular_block_formula':'passed','cases':cases,
            'scope':'Exact implementation checks of the uniform modular proof; not a finite-modulus extrapolation.'}
    Path(__file__).with_name('modular-face-check-results.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
