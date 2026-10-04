#!/usr/bin/env python3
"""Fixed local p-adic check only; not an asymptotic proof or parameter scan."""
from fractions import Fraction as F
from functools import lru_cache
import json,time

def vp(a,p):
 if not a:return 10**9
 e=0
 while a%p==0:a//=p;e+=1
 return e

def detval(mat,p,N,details=False):
 mod=p**N;n=len(mat);a=[[x%mod for x in row] for row in mat];v=0; pivots=[]
 for i in range(n):
  e,x,y=min((vp(a[j][k],p),j,k) for j in range(i,n) for k in range(i,n))
  if e>=N:return None
  a[i],a[x]=a[x],a[i]
  for row in a:row[i],row[y]=row[y],row[i]
  pe=p**e;u=pow(a[i][i]//pe,-1,mod)
  pivot=a[i]
  for j in range(i+1,n):
   row=a[j];q=(row[i]//pe)*u%mod
   if q:
    for k in range(i+1,n):row[k]=(row[k]-q*pivot[k])%mod
   row[i]=0
  v+=e;pivots.append(e)
 return dict(valuation=v,pivot_valuations=pivots) if details else v

def run(M,k,shift,p,N=100):
 assert M==4 # rational Q=1+t^2 only
 n=M*k+1;s=2*k+1;A=shift+1;eps=1 if shift==0 else -1
 B=[(0,0)]+[(M*j,0) for j in range(1,k+1)]+[(0,M*j) for j in range(1,k+1)]
 I=[(i,j) for i in range(n) for j in range(n)]
 c=lambda j:[0,1,0,-1][j%4]
 @lru_cache(None)
 def h1(d):return sum((F(c(j),j) for j in range(1,d+1)),F(0))
 @lru_cache(None)
 def h2(d):return sum((F(c(j),j*j) for j in range(1,d+1)),F(0))
 def finite(u,v):
  u+=shift;v+=shift
  return -eps*h2(u) if u==v else eps*(h1(v)-h1(u))/(v-u)
 @lru_cache(None)
 def d(x,y):return F(1,(A+x)*(A+y))+F(1,(A+x+2)*(A+y+2))
 @lru_cache(None)
 def e(x,y):return F(1,(A+x)*(A+y))
 mod=p**N
 def scaled(x):
  x*=p*p
  assert x.denominator%p
  return x.numerator*pow(x.denominator,-1,mod)%mod
 D=[[scaled(d(u+x,v+y)) for x,y in I] for u,v in I]
 E=[[scaled(e(u+x,v+y)) for x,y in I] for u,v in B]
 C=[[scaled(finite(u+x,v+y)) for x,y in B] for u,v in B]
 Full=[cr+er for cr,er in zip(C,E)]+[[E[j][i] for j in range(s)]+dr for i,dr in enumerate(D)]
 dd=detval(D,p,N,True);df=detval(Full,p,N,True);vd=dd["valuation"];vf=df["valuation"]
 Z,precision_mod=solve_integral(D,[[p*E[j][i]%mod for j in range(s)] for i in range(n*n)],p,N)
 assert precision_mod%(p**3)==0
 T2=[[(C[i][j]-sum((E[i][v]//p)*Z[v][j] for v in range(n*n)))%(p*p) for j in range(s)] for i in range(s)]
 assert all(x%p==0 for row in T2 for x in row)
 residue=[[x//p for x in row] for row in T2]
 return dict(M=M,k=k,n=n,shift=shift,p=p,precision=N,residue_pT_mod_p=residue,D_pivots=dd["pivot_valuations"],full_pivots=df["pivot_valuations"],scaled_D_val=vd,scaled_full_val=vf,b_val=None if vd is None or vf is None else vf-vd-2*s)

def solve_integral(mat,rhs,p,N):
 """Complete-pivot local solve, tracking precision lost at every division."""
 mod=p**N;n=len(mat);s=len(rhs[0]);a=[[x%mod for x in row] for row in mat];b=[[x%mod for x in row] for row in rhs];perm=list(range(n));exps=[]
 for i in range(n):
  e,x,y=min((vp(a[j][k],p),j,k) for j in range(i,n) for k in range(i,n))
  assert e<N
  a[i],a[x]=a[x],a[i];b[i],b[x]=b[x],b[i]
  for row in a:row[i],row[y]=row[y],row[i]
  perm[i],perm[y]=perm[y],perm[i]
  pe=p**e;ui=pow(a[i][i]//pe,-1,mod)
  for j in range(i+1,n):
   q=(a[j][i]//pe)*ui%mod
   if q:
    for k in range(i+1,n):a[j][k]=(a[j][k]-q*a[i][k])%mod
    for k in range(s):b[j][k]=(b[j][k]-q*b[i][k])%mod
   a[j][i]=0
  exps.append(e)
 sol=[[0]*s for _ in range(n)]
 for i in range(n-1,-1,-1):
  pe=p**exps[i]
  rr=[(b[i][k]-sum(a[i][j]*sol[j][k] for j in range(i+1,n)))%mod for k in range(s)]
  assert all(x%pe==0 for x in rr)
  mod//=pe
  ui=pow((a[i][i]//pe)%mod,-1,mod)
  sol[i]=[(x//pe)*ui%mod for x in rr]
 out=[[0]*s for _ in range(n)]
 for i,j in enumerate(perm):out[j]=[x%mod for x in sol[i]]
 return out,mod

if __name__=='__main__':
 out=run(4,2,0,13,100)
 print(json.dumps(out))
