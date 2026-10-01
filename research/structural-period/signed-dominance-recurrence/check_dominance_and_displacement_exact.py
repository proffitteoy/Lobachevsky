#!/usr/bin/env python3
"""Original Fraction checks. No period/eigenvalue numerics."""
from fractions import Fraction as F
from math import factorial
from collections import Counter
import json

def determinant(a):
 a=[[F(x) for x in row] for row in a];ans=F(1)
 for i in range(len(a)):
  k=next((k for k in range(i,len(a)) if a[k][i]),None)
  if k is None:return F(0)
  if k!=i:a[i],a[k]=a[k],a[i];ans=-ans
  t=a[i][i];ans*=t
  for k in range(i+1,len(a)):
   r=a[k][i]/t
   for j in range(i+1,len(a)):a[k][j]-=r*a[i][j]
 return ans

def inverse(a):
 n=len(a);a=[[F(x) for x in row]+[F(i==j) for j in range(n)] for i,row in enumerate(a)]
 for i in range(n):
  k=next(k for k in range(i,n) if a[k][i]);a[i],a[k]=a[k],a[i]
  v=a[i][i];a[i]=[x/v for x in a[i]]
  for k in range(n):
   if i!=k:
    v=a[k][i];a[k]=[x-v*y for x,y in zip(a[k],a[i])]
 return [row[n:] for row in a]

counts=Counter()
# Exact certificates used for the uniform exponent bounds.
assert F(41,18)**2>5
assert F(7,8)>F(81,100)
assert F(3,2)*F(132,35)**22/F(2**32*5**5)<F(3,5)
assert -F(14,9)+F(8,5)-F(4,3)==-F(58,45)
counts['exact_uniform_exponent_certificates']=4

for N in range(1,6):
 for h in range(1,7):
  J=N+h
  for d in range(4):
   for k in range(N+1,J+1):
    z=F(k,h);s=-z*z
    direct=abs(s**d)
    for l in range(1,N+1):direct*=abs(s+F(l*l,h*h))**5
    for l in range(N+1,J+1):
     if l!=k:direct*=abs(s+F(l*l,h*h))
    fact=(F(1,2)*F(k)**(2*d-6)*F(factorial(k+N),factorial(k-N-1))**4
          *factorial(J-k)*factorial(J+k)/F(h)**(2*(d+5*N+h-1)))
    assert direct==fact
    counts['exact_relative_gram_denominators']+=1

# General symmetric rank-two-displacement matrices, including zero diagonals,
# 2x2 pivots, exact singular examples, and nonconstant generators after updates.
for n in range(1,9):
 for variant in range(12):
  nodes=[F(-(i+2)**2) for i in range(n)]
  u=[s**2+(variant+1)*s+1 for s in nodes];v=[F(1)]*n
  diag=[F((i+variant)%5-2,i+1) for i in range(n)]
  if variant in (0,1):diag=[F(0)]*n
  if variant==11:u=[F(0)]*n;diag=[F(0)]*n
  mat=[[diag[i] if i==j else (u[i]*v[j]-v[i]*u[j])/(nodes[i]-nodes[j]) for j in range(n)] for i in range(n)]
  original=determinant(mat);product=F(1)
  while mat:
   m=len(mat)
   assert all((nodes[i]-nodes[j])*mat[i][j]==u[i]*v[j]-v[i]*u[j] for i in range(m) for j in range(m))
   counts['displacement_states']=counts['displacement_states']+1
   single=next((i for i in range(m) if mat[i][i]),None)
   if single is not None:pivot=[single]
   else:
    pair=next(((i,j) for i in range(m) for j in range(i+1,m) if mat[i][j]),None)
    if pair is None:product=F(0);break
    pivot=list(pair)
   rest=[i for i in range(m) if i not in pivot]
   block=[[mat[i][j] for j in pivot] for i in pivot];dd=determinant(block);assert dd
   inv=inverse(block);product*=dd
   # Multipliers W T^-1, and the Schur generator update.
   mult=[[sum(mat[i][pivot[k]]*inv[k][j] for k in range(len(pivot))) for j in range(len(pivot))] for i in rest]
   newmat=[[mat[i][j]-sum(mult[a][k]*mat[pivot[k]][j] for k in range(len(pivot))) for j in rest] for a,i in enumerate(rest)]
   newu=[u[i]-sum(mult[a][k]*u[pivot[k]] for k in range(len(pivot))) for a,i in enumerate(rest)]
   newv=[v[i]-sum(mult[a][k]*v[pivot[k]] for k in range(len(pivot))) for a,i in enumerate(rest)]
   assert determinant(mat)==dd*determinant(newmat)
   counts['one_by_one_pivots' if len(pivot)==1 else 'two_by_two_pivots']+=1
   nodes=[nodes[i] for i in rest];u,v,mat=newu,newv,newmat
  assert product==original
  counts['complete_exact_schur_determinants']+=1

print(json.dumps({'status':'passed','counts':dict(counts),
 'certificate_ratio':str(F(3,2)*F(132,35)**22/F(2**32*5**5)),
 'scope':['Exact identities and elementary rational certificates only; no finite-to-general inference',
          'No real period approximation and no floating spectral test',
          'Schur elimination retains rank-two displacement, not rank-two matrix rank',
          'The signed-dominance obstruction is limited to the current arithmetic certificate and stated parameter/frequency regimes']},ensure_ascii=False,indent=2))
