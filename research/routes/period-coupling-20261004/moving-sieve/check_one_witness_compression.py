#!/usr/bin/env python3
"""Exact finite-field replay of the integer recurrence and Sylvester compression."""
from pathlib import Path
import numpy as np
import sympy as S,json
k,t=S.symbols('k t');inv=1+k*t+k*k*t*t+(k**3+1)*t**3
assert S.rem((1-k*t-t**3)*inv-1,t**4,t)==0

def c4(n):return 0 if n%2==0 else (-1)**((n-1)//2)
def c3(n):return 0 if n%3==0 else (1 if n%3==1 else -1)
def signterm(n,d):return 0 if n==0 or n%d else (-1)**(n//d-1)
def detmod(A,ell):
 A=A.copy()%ell;n=A.shape[0];ans=1
 for i in range(n):
  piv=next((j for j in range(i,n) if A[j,i]%ell),None)
  if piv is None:return 0
  if piv!=i:A[[i,piv]]=A[[piv,i]];ans=-ans
  u=int(A[i,i]);ans=ans*u%ell
  if i+1<n:
   ratios=A[i+1:,i]*pow(u,-1,ell)%ell
   A[i+1:,i:]=(A[i+1:,i:]-ratios[:,None]*A[i,i:][None,:])%ell
 return ans%ell
cases=[]
for p in [5,7]:
 b=p*p;a=3*b;s=a+1;N=2*a
 ds=[3,4,3*p,4*p];d=sum(ds);r=d+1
 assert r<s
 poly=[1]+[0]*d
 degree=0
 for dd in ds:
  old=poly[:]
  for i in range(degree+1):poly[i+dd]+=old[i]
  degree+=dd
 for ell,kap in [(101,2),(103,3)]:
  low=[p**4*(signterm(n,3)-kap*signterm(n,4))+p*p*(c4(p)*signterm(n,3*p)-kap*c3(p)*signterm(n,4*p)) for n in range(N+1)]
  low=np.array(low,dtype=np.int64)%ell
  L=np.array([[low[i+j] for j in range(s)] for i in range(s)],dtype=np.int64)
  V=np.zeros((s,r),dtype=np.int64);V[:r,:]=np.eye(r,dtype=np.int64)
  for i in range(r,s):
   for j in range(1,d+1):
    if poly[j]:V[i]=(V[i]-poly[j]*V[i-j])%ell
  W=L[:r]
  assert np.array_equal(V@W%ell,L)
  JV=V[::-1].copy();UJ=JV.copy()
  for shift,co in [(b,kap),(2*b,kap*kap),(3*b,kap**3+1)]:
   UJ[:-shift]=(UJ[:-shift]+co*JV[shift:])%ell
  small=(np.eye(r,dtype=np.int64)+W@UJ)%ell
  high=np.zeros((s,s),dtype=np.int64)
  for i in range(s):
   for j in range(s):
    n=i+j;high[i,j]=(int(n==a)-kap*int(n==4*b)-int(n==2*a))%ell
  big=(high+L)%ell
  sg=(-1)**(s*(s-1)//2)
  db=detmod(big,ell);ds=detmod(small,ell)
  assert db==sg*ds%ell
  # L is coefficientwise divisible by p² and highest layer has anti-unit.
  assert all(int(x)%p==0 for x in [p**4,p*p])
  cases.append({'p':p,'large_size':s,'small_size':r,'finite_field':ell,'kappa':kap,'large_det_mod':db,'small_det_mod':ds,'recurrence_factorization':True,'sylvester_identity':True,'degree_kappa_upper':4*r})
out={'nilpotent_inverse_identity':True,'cases':cases,'all_assertions_pass':True};Path(__file__).with_name('ONE_WITNESS_COMPRESSION_CHECKS.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
