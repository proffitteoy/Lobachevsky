#!/usr/bin/env python3
"""Fixed exact identity checks, not evidence for asymptotic claims."""
from fractions import Fraction as F
from math import comb, factorial
import json
from pathlib import Path

def det(A):
    A=[list(map(F,r)) for r in A]; ans=F(1)
    for i in range(len(A)):
        j=next(j for j in range(i,len(A)) if A[j][i])
        if j!=i:A[i],A[j]=A[j],A[i];ans=-ans
        x=A[i][i];ans*=x
        for j in range(i+1,len(A)):
            q=A[j][i]/x
            for a in range(i,len(A)):A[j][a]-=q*A[i][a]
    return ans

def inv(A):
    n=len(A);A=[[F(v) for v in r]+[F(i==j) for j in range(n)] for i,r in enumerate(A)]
    for i in range(n):
        j=next(j for j in range(i,n) if A[j][i])
        A[i],A[j]=A[j],A[i]
        x=A[i][i];A[i]=[v/x for v in A[i]]
        for j in range(n):
            if j!=i:
                x=A[j][i];A[j]=[a-x*b for a,b in zip(A[j],A[i])]
    return [r[n:] for r in A]

def prod(a):
    out=F(1)
    for x in a:out*=x
    return out

k=3
C=[[F(1,12*(j+l)+1) for l in range(1,k+1)] for j in range(1,k+1)]
Ci=inv(C)
a=F(1,12)
for j in range(1,k+1):
    exact=12*prod(j+m+a for m in range(1,k+1))**2/((2*j+a)*(factorial(j-1)*factorial(k-j))**2)
    assert Ci[j-1][j-1]==exact
assert det(C)==F(1,12**k)*prod((l-j)**2 for j in range(1,k+1) for l in range(j+1,k+1))/prod(j+l+a for j in range(1,k+1) for l in range(1,k+1))
Cov=[[C[j-1][l-1]-F(1,(12*j+1)*(12*l+1)) for l in range(1,k+1)] for j in range(1,k+1)]
for j in range(1,k+1):
    for l in range(1,k+1):
        assert Cov[j-1][l-1]==F(12*j,12*j+1)*F(12*l,12*l+1)*C[j-1][l-1]

# B columns: 1, x^(12j), y^(12j); actual unweighted polynomial integration.
B=[(0,0)]+[(12*j,0) for j in range(1,k+1)]+[(0,12*j) for j in range(1,k+1)]
G=[[F(1,(u+v+1)*(a+b+1)) for v,b in B] for u,a in B]
assert det(G)==det(Cov)**2
# Coordinates for the exact sparse beta basis.
cols=[]
cols.append([int(i==0) for i in range(2*k+1)])
for j in range(1,k+1):cols.append([int(i in (j,k+j)) for i in range(2*k+1)])
for j in range(k):
    c=[0]*(2*k+1)
    for l,sgn in ((j+1,1),(j-1,-1)):
        if l>=1:c[l]+=sgn;c[k+l]-=sgn
    cols.append(c)
T=[list(r) for r in zip(*cols)]
assert abs(det(T))==2**k
Gb=[[sum(F(cols[i][a])*G[a][b]*cols[j][b] for a in range(2*k+1) for b in range(2*k+1)) for j in range(2*k+1)] for i in range(2*k+1)]
assert det(Gb)==4**k*det(Cov)**2
for i in range(k+1):
    for j in range(k+1,2*k+1):assert Gb[i][j]==0
# Only two fixed degrees, all indices within them, to validate the indexing of (4).
count=0
for K in (2,3):
    for j in range(K+1):
        m=2*(K-j);b=4*j
        V=sum(comb(m,i)*2**i*comb(m+b,m-i) for i in range(m+1))
        lam=(1 if j==0 else 4**j//2)*V
        for u in range(j,K+1):
            val=comb(K+u,K-u)*comb(2*u,u)
            assert 2*lam>=val
            count+=1
out={'status':'PASS','fixed_cauchy_degree':k,'lambda_fixed_degrees':[2,3],'lambda_comparisons':count,'det_beta_change':str(det(T)),'cauchy_inverse_diagonals':[str(Ci[j][j]) for j in range(k)],'scope':'Exact fixed-degree indexing checks only; all-order and asymptotic claims are proved in the companion manuscript.'}
p=Path(__file__).with_name('CAUCHY_LEVERAGE_EXACT_CHECKS.json');p.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(out))
