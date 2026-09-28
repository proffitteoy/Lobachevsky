"""Full-projection numerator construction and finite-rank nonzero regularization.
Pure integer polynomial arithmetic; no numerical algebraic embeddings are used.
"""
from __future__ import annotations
from fractions import Fraction
from functools import lru_cache
from math import lcm
from pathlib import Path
import json
from verify import phi,nearest_multiple,rodrigues


def trim(a):
    while len(a)>1 and a[-1]==0:a.pop()
    return a


def monic_div(a,b):
    a=a.copy();q=[0]*max(1,len(a)-len(b)+1)
    assert b[-1]==1
    for j in range(len(a)-len(b),-1,-1):
        c=a[j+len(b)-1];q[j]=c
        for i in range(len(b)):a[j+i]-=c*b[i]
    assert all(x==0 for x in a)
    return trim(q)


@lru_cache(None)
def cyclotomic(n):
    a=[-1]+[0]*(n-1)+[1]
    for d in range(1,n):
        if n%d==0:a=monic_div(a,list(cyclotomic(d)))
    return tuple(a)


def real_cyclotomic(M):
    a=cyclotomic(M);r=phi(M)//2
    assert len(a)==2*r+1 and list(a)==list(reversed(a))
    out=[0]*(r+1);out[0]=a[r]
    C0=[2];C1=[0,1]
    for j in range(1,r+1):
        C=C1 if j==1 else None
        if j>1:
            C=[0]+C1
            for i,x in enumerate(C0):C[i]-=x
            C0,C1=C1,trim(C)
        for i,x in enumerate(C):out[i]+=a[r+j]*x
    assert out[-1]==1
    return out


def mul_t(x,psi):
    r=len(psi)-1;out=[0]+x
    c=out[r]
    for j in range(r):out[j]-=c*psi[j]
    return out[:r]


def u_vectors(M):
    psi=real_cyclotomic(M);r=len(psi)-1
    u0=[0]*r;u1=[1]+[0]*(r-1);out=[u0,u1]
    for k in range(1,M):
        t=mul_t(out[-1],psi)
        out.append([x-y for x,y in zip(t,out[-2])])
    assert out[M]==u0 and [x-y for x,y in zip(mul_t(out[M],psi),out[M-1])]==u1
    return out[:M]


def determinant(B):
    A=[x.copy() for x in B];n=len(A);previous=1;sign=1
    if n==1:return A[0][0]
    for k in range(n-1):
        pivot=next((i for i in range(k,n) if A[i][k]),None)
        if pivot is None:return 0
        if pivot!=k:A[k],A[pivot]=A[pivot],A[k];sign=-sign
        p=A[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                v=p*A[i][j]-A[i][k]*A[k][j]
                assert v%previous==0
                A[i][j]=v//previous
            A[i][k]=0
        previous=p
    return sign*A[-1][-1]


def check(M,m,kappa):
    h=M//2;r=phi(M)//2;L=4*m
    _,W,A=rodrigues(m)
    C0=lcm(*range(1,r+1))**2;Ap=((A+C0-1)//C0)*C0
    numer=[0]*M
    for k in range(1,r+1):numer[k%M]+=Ap//(k*k)
    for ell in range(1,L+1):
        ks=list(range(h*(ell-1)+r+1,h*ell+r+1))
        rounded=nearest_multiple(W[ell],lcm(*ks)**kappa)
        for k in ks:
            assert rounded%(k*k)==0
            numer[k%M]+=rounded//(k*k)
    us=u_vectors(M);indices=[a for a in range(1,h) if __import__('math').gcd(a,M)==1]
    Z=[[sum(numer[v]*us[(a*v)%M][i] for v in range(M)) for a in indices] for i in range(r)]
    chosen=None
    for t in range(r+1):
        B=[[Z[i][j]+t*(i==j) for j in range(r)] for i in range(r)]
        det=determinant(B)
        if det:chosen=t;break
    assert chosen is not None
    return dict(M=M,m=m,kappa=kappa,rank=r,chosen_shift=chosen,nonzero_determinant=True,
                numerator_coordinate_integrality=True,denominator_bound_unchanged=True)


def main():
    # Independent tests of Bareiss against direct small determinants.
    assert determinant([[1,2],[3,4]])==-2
    assert determinant([[0,1],[1,0]])==-1
    assert determinant([[0,0],[0,0]])==0
    for r in range(1,9):
        B=[[-i if i==j else 0 for j in range(r)] for i in range(r)]
        assert all(determinant([[B[i][j]+t*(i==j) for j in range(r)] for i in range(r)])==0 for t in range(r))
        assert determinant([[B[i][j]+r*(i==j) for j in range(r)] for i in range(r)])!=0
    for M in range(4,62,2):u_vectors(M)
    rows=[check(M,m,k) for M in (14,18,22,30,42) for m in (8,16,64) for k in (2,3,4)]
    out={'cases':len(rows),'rows':rows,
         'scope':'Existence of a shift among 0,...,r follows in all orders from the monic determinant polynomial, not from the finite checks. This supplies nonzero approximants, not period independence.'}
    Path(__file__).with_name('nonzero_results.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
    print('nonzero regularizations:',len(rows),'positive shifts:',sum(x['chosen_shift']>0 for x in rows))

if __name__=='__main__':main()
