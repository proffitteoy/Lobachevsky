"""Exact first-active-band Schur continuation (numpy int64 arithmetic modulo p).
The prime bound is deliberately small enough that all intermediate products
are within int64. Singular first layers are lifted with the preceding checker.
"""
from __future__ import annotations
import sys, json, math
from pathlib import Path
import numpy as np
import sympy as sp
HERE=Path(__file__).parent
from local_arithmetic import CyclotomicRing, finite_matrices

def invdet(S,p):
 A=np.asarray(S,dtype=np.int64).copy()%p
 n=len(A);I=np.eye(n,dtype=np.int64);det=1
 for c in range(n):
  rows=np.flatnonzero(A[c:,c])
  if not len(rows):return 0,None
  j=int(rows[0])+c
  if j!=c:A[[c,j]]=A[[j,c]];I[[c,j]]=I[[j,c]];det=-det
  pivot=int(A[c,c]);det=det*pivot%p
  z=pow(pivot,-1,p);A[c]=A[c]*z%p;I[c]=I[c]*z%p
  fac=A[:,c].copy();fac[c]=0
  A=(A-fac[:,None]*A[c])%p;I=(I-fac[:,None]*I[c])%p
 return int(det%p),I

def build_low(ring,U,M,k0,p,z):
 ell=(k0*p+M-1)//M
 val=[ring.eval(u,z,p) for u in U]
 C=val[(p*k0)%M]
 if C==0:return None
 mx=M*(ell-1);S1=[0]*(mx+1);S2=[0]*(mx+1)
 for k in range(1,mx+1):
  S1[k]=S1[k-1];S2[k]=S2[k-1]
  if k%p==0:
   assert U[k%M]==ring.zero
  else:
   ik=pow(k,-1,p);S1[k]=(S1[k]+val[k%M]*ik)%p;S2[k]=(S2[k]+val[k%M]*ik*ik)%p
 low=np.zeros((ell,ell),dtype=np.int64)
 g=np.array([S1[M*a] for a in range(ell)],dtype=np.int64)
 for a in range(ell):
  low[a,a]=-S2[M*a]%p
  for b in range(a+1,ell):low[a,b]=low[b,a]=(S1[M*b]-S1[M*a])*pow(M*(b-a),-1,p)%p
 return ell,val,C,low,g

def main(PMAX=193):
 if not 2<=PMAX<=193: raise ValueError('This int64 verifier is validated only for prime bounds <=193')
 results=[];singular=[];branches=0;direct=0;failedbad=0
 for M in [8,10,12,14,16,18,20,24,30,32]:
  ring=CyclotomicRing(M);I=[a for a in range(1,M//2) if math.gcd(a,M)==1]
  qs=list(dict.fromkeys([tuple((-1)**j for j in range(len(I))),tuple((j+1)*(-1)**j for j in range(len(I)))]))
  for q in qs:
   U=[tuple(sum(qa*ring.u[(a*k)%M][i] for a,qa in zip(I,q)) for i in range(ring.d)) for k in range(M)]
   k0=next(k for k in range(1,M//2) if U[k]!=ring.zero)
   for p0 in sp.primerange(M+1,PMAX+1):
    p=int(p0)
    if p%M!=1:continue
    root=pow(int(sp.primitive_root(p)),(p-1)//M,p)
    for a in I:
     z=pow(root,a,p);v=build_low(ring,U,M,k0,p,z)
     if v is None:failedbad+=1;continue
     ell,uv,C,S,g=v;lam=C*pow(M*M,-1,p)%p
     xmax=np.array([M*i for i in range(ell)],dtype=np.int64)
     det,inverse=invdet(S,p);nmax=((k0+1)*p+M-1)//M
     for n in range(ell+1,nmax+1):
      j=n-1
      w=np.array([pow(j-i,-1,p) for i in range(ell)],dtype=np.int64)
      S=(S+lam*w[:,None]*w[None,:])%p
      g=(g+C*pow(M,-1,p)*w)%p
      assert np.array_equal((xmax[:,None]-xmax[None,:])*S%p,(g[:,None]-g[None,:])%p)
      # Exact rank-one determinant and inverse update.
      if inverse is not None:
       vcol=inverse@w%p;factor=(1+lam*int(w@vcol))%p
       det=det*factor%p
       if factor:
        inverse=(inverse-(lam*pow(factor,-1,p)%p)*(vcol[:,None]*vcol[None,:]%p))%p
       else:inverse=None
      else:det,inverse=invdet(S,p)
      check,inv0=invdet(S,p);direct+=1
      assert check==det
      if inverse is not None:assert np.array_equal(inverse,inv0)
      branches+=1
      item={'M':M,'q':q,'k0':k0,'p':p,'z':z,'n':n,'ell':ell,'det_schur_mod_p':det,'extra_valuation':0}
      if det==0:
       lifted=finite_matrices(ring,U,M,n,k0,p,z,E=5)
       assert lifted is not None
       val=lifted['valuation_of_scaled_determinant_cap3']
       item['extra_valuation']=val if val<5 else '>=5'
       item['schur_nullity']=lifted['schur_nullity_mod_p']
       singular.append(item.copy())
      results.append(item)
  print('M',M,'cases',branches,'singular',len(singular),flush=True)
  json.dump({'prime_bound':PMAX,'cases_checked':branches,'displacement_and_direct_checks':direct,'excluded_coefficient_branches':failedbad,'singular_cases':singular,'cases':results},open(HERE/'schur_scan.json','w'),indent=2)
 print('DONE',branches,'singular',len(singular))

if __name__=='__main__':main()
