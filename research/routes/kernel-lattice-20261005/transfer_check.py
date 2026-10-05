#!/usr/bin/env python3
"""Verify the exact symbolic block-transfer construction on the same d=19 object.
Finite-field checks supplement, and do not replace, the all-degree proof.
"""
from __future__ import annotations
import sys,json,math,time
from pathlib import Path
import numpy as np
sys.set_int_max_str_digits(0)
ROOT=Path(__file__).resolve().parent
D=19;WDEG=8
DP=[(1,0),(0,0),(-1,0),(0,0),(1,0)];SP=[(5,0),(0,3),(-4,0),(0,-3),(3,0)];RP=[(-1,0),(0,3),(-1,0)]
def conv(A,B):
 C=[(0,0)]*(len(A)+len(B)-1)
 for i,(a,b)in enumerate(A):
  for j,(c,d)in enumerate(B):x,y=C[i+j];C[i+j]=(x+a*c+3*b*d,y+a*d+b*c)
 return C
W=conv(DP,SP);Z=conv(RP,SP)
def inv(A,p):
 A=np.concatenate([A%p,np.eye(len(A),dtype=np.int64)],axis=1)
 n=len(A)
 for j in range(n):
  ks=np.flatnonzero(A[j:,j]);assert len(ks);k=j+int(ks[0]);A[[j,k]]=A[[k,j]];A[j]=A[j]*pow(int(A[j,j]),-1,p)%p
  f=A[:,j].copy();f[j]=0;A=(A-f[:,None]*A[j][None,:])%p
 return A[:,n:]
def det(A,p):
 A=A.copy()%p;n=len(A);d=1
 for j in range(n):
  ks=np.flatnonzero(A[j:,j]);
  if not len(ks):return 0
  k=j+int(ks[0]);
  if k!=j:A[[j,k]]=A[[k,j]];d=-d
  piv=int(A[j,j]);d=d*piv%p
  if j+1<n:
   f=A[j+1:,j]*pow(piv,-1,p)%p;A[j+1:,j+1:]=(A[j+1:,j+1:]-f[:,None]*A[j,j+1:][None,:])%p
 return d%p

def old_solution(name,sg,p,r):
 ts=(ROOT/'input'/f'{name}.solution').read_text().split();n,s=map(int,ts[:2]);E=int(ts[4]);assert E%p;it=iter(map(int,ts[5:]));vals=np.array([[(next(it)+r*next(it))*pow(E%p,-1,p)%p for j in range(s)]for i in range(n)],dtype=np.int64)
 ids=[(i,j)for i in range(D)for j in range(i if sg==1 else i+1,D)];assert len(ids)==n
 out=np.zeros((s,D,D),dtype=np.int64)
 for l,(i,j)in enumerate(ids):
  out[:,i,j]=vals[l]
  if i!=j:out[:,j,i]=sg*vals[l]%p
 return out

def run(p,r):
 d=D;w=WDEG;N=d+w
 J=np.zeros((N,N),dtype=np.int64)
 for j in range(N):
  J[j,j]=pow(2,-1,p)
  if j:J[j-1,j]=j*pow(2*(2*j+1),-1,p)%p
  if j+1<N:J[j+1,j]=(j+1)*pow(2*(2*j+1),-1,p)%p
 P=np.array([[((-1)**(j-i)*math.comb(j,i)*math.comb(j+i,i))%p if i<=j else 0 for j in range(d)]for i in range(d)],dtype=np.int64)
 Pinv=inv(P,p);Hnorm=np.diag([2*i+1 for i in range(d)]).astype(np.int64)
 powers=[];cur=np.eye(N,dtype=np.int64)
 for a in range(w+1):
  ka=cur[:d,:d].copy();Ca=np.array([[pow(i+j+a+1,-1,p)for j in range(d)]for i in range(d)],dtype=np.int64)
  independent=(Hnorm@(P.T@Ca%p@P%p))%p;assert np.array_equal(ka,independent)
  assert all(ka[i,j]==0 for i in range(d)for j in range(d)if abs(i-j)>a)
  powers.append(ka);cur=cur@J%p
 wp=[(a+r*b)%p for a,b in W];M=sum((c*np.kron(K,K)%p for c,K in zip(wp,powers)),np.zeros((d*d,d*d),dtype=np.int64))%p
 Kw=powers[w];Kinv=inv(Kw,p);dk=det(Kw,p);formula=1
 for i in range(d):
  for j in range(d):formula=formula*(i+j+1)*pow(i+j+w+1,-1,p)%p
 assert dk==formula
 for i in range(d-w):
  theta=1
  for j in range(i+1,i+w+1):theta=theta*j*pow(2*(2*j+1),-1,p)%p
  assert np.array_equal(M[i*d:(i+1)*d,(i+w)*d:(i+w+1)*d],wp[w]*theta*Kw%p)
 # Homogeneous propagation from the first w block coordinates.
 width=w*d;U=np.zeros((d*d,width),dtype=np.int64);U[:width]=np.eye(width,dtype=np.int64);prod=1
 for i in range(d-w):
  theta=1
  for j in range(i+1,i+w+1):theta=theta*j*pow(2*(2*j+1),-1,p)%p
  a=wp[w]*theta%p;prod=prod*pow(a,d,p)*dk%p
  rhs=(-M[i*d:(i+1)*d,:(i+w)*d]@U[:(i+w)*d])%p
  U[(i+w)*d:(i+w+1)*d]=Kinv@rhs%p*pow(a,-1,p)%p
 assert not np.any(M[:(d-w)*d]@U%p)
 Terminal=M[(d-w)*d:]@U%p
 dm=det(M,p);dt=det(Terminal,p);sg=(-1)**(w*(d-w)*d*d);assert dm==sg*prod*dt%p
 # Cross-check against frozen exact internal determinants in the original basis.
 dg=1
 for name in ['plus','minus']:
  n,L,a,b=map(int,(ROOT/'input'/f'{name}.det').read_text().split());dg=dg*(a+r*b)*pow(pow(L%p,n,p),-1,p)%p
 dg=dg*pow(pow(2,d*(d-1),p),-1,p)%p
 Hil=np.array([[pow(i+j+1,-1,p)for j in range(d)]for i in range(d)],dtype=np.int64)
 olddm=dg*pow(pow(det(Hil,p),2*d,p),-1,p)%p;assert dm==olddm
 # Exact rational source solutions, reduced modulo this prime; no new solves.
 plus=old_solution('plus',1,p,r);minus=old_solution('minus',-1,p,r)
 mon=[plus[0],(plus[1]+minus[0])*pow(2,-1,p)%p,(plus[1]-minus[0])*pow(2,-1,p)%p]
 sol=np.stack([(Pinv@a%p@Pinv.T%p).reshape(d*d)for a in mon],axis=1)
 fp=[]
 for ii,jj in [(0,0),(12,0),(0,12)]:
  a=np.zeros((d,d),dtype=np.int64)
  for l,(x,y)in enumerate(Z):a[l+ii,l+jj]=(x+r*y)%p
  fp.append((Pinv@a%p@Pinv.T%p).reshape(d*d))
 F=np.stack(fp,axis=1);assert np.array_equal(M@sol%p,F)
 predict=sol.copy();predict[width:]=0
 for i in range(d-w):
  theta=1
  for j in range(i+1,i+w+1):theta=theta*j*pow(2*(2*j+1),-1,p)%p
  rhs=(F[i*d:(i+1)*d]-M[i*d:(i+1)*d,:(i+w)*d]@predict[:(i+w)*d])%p
  predict[(i+w)*d:(i+w+1)*d]=Kinv@rhs%p*pow(wp[w]*theta%p,-1,p)%p
 assert np.array_equal(predict,sol)
 return {'p':p,'sqrt3':r,'original_dimension':d*d,'terminal_dimension':width,'state_dimension_bound':2*w*d,
 'det_original':int(dm),'det_terminal':int(dt),'det_eliminated_pivots':int(prod),'determinant_identity':True,
 'projection_entries_cross_checked':(w+1)*d*d,'same_original_source_coordinates_cross_checked':d*d*3,
 'old_exact_determinants_checked_mod_p':True,'all_assertions_passed':True}
if __name__=='__main__':
 out=[]
 for p in [1009,1069]:
  r=next(r for r in range(1,p)if r*r%p==3)
  for r in [r,p-r]:
   row=run(p,r);print(row,flush=True);out.append(row)
 (ROOT/'transfer_results.json').write_text(json.dumps({'fixed_n':1,'d':D,'w':WDEG,'checks':out,'scope':'finite exact modular checks; all-degree theorem is proved separately','all_assertions_passed':True},indent=2)+'\n')
