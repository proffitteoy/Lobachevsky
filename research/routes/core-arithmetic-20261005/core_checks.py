#!/usr/bin/env python3
"""Exact common-ideal audit and finite-section multiplication defect.
No order/modulus search. Uses the previously fixed n=1, d=19 matrices.
"""
from __future__ import annotations
import json,sys,hashlib
from fractions import Fraction as F
from pathlib import Path
from math import gcd,log,comb
import numpy as np
ROOT=Path(__file__).resolve().parent
BASE=ROOT/'input/Lobachevsky_continuation_20261005'
sys.set_int_max_str_digits(0)
sys.path.insert(0,str(BASE))
from verify_saturated import load, block
sys.path.insert(0,str(BASE/'input/Lobachevsky_five_routes_20261005'))
from checks import Quad,ZERO
SMALL=(2,3,5,7,11,13,17,19,23,29,31,37,41,43)

def high(z:int)->int:
 z=abs(z)
 if z==0: raise ValueError('cannot strip zero')
 for p in SMALL:
  while z%p==0:z//=p
 return z

def matdet(A:np.ndarray,p:int)->int:
 A=A.copy()%p;n=A.shape[0];res=1
 for k in range(n):
  rows=np.flatnonzero(A[k:,k])
  if not len(rows):return 0
  r=k+int(rows[0])
  if r!=k:A[[k,r]]=A[[r,k]];res=-res
  pivot=int(A[k,k]);res=res*pivot%p
  if k+1<n:
   factors=A[k+1:,k]*pow(pivot,p-2,p)%p
   A[k+1:,k+1:]=(A[k+1:,k+1:]-factors[:,None]*A[k,k+1:])%p
   A[k+1:,k]=0
 return res%p

def rank_p(A:np.ndarray,p:int):
 A=A.copy()%p;r=0;pivots=[]
 for c in range(A.shape[1]):
  rows=np.flatnonzero(A[r:,c])
  if not len(rows):continue
  j=r+int(rows[0]);A[[r,j]]=A[[j,r]]
  pivots.append(c)
  A[r,c:]=A[r,c:]*pow(int(A[r,c]),p-2,p)%p
  if r+1<A.shape[0]:
   A[r+1:,c:]=(A[r+1:,c:]-A[r+1:,c,None]*A[r,c:])%p
  r+=1
  if r==A.shape[0]:break
 return r,pivots

def common_ideal_norm(x:tuple[int,int],y:tuple[int,int])->int:
 a,b=x;c,d=y
 # All maximal minors of the two multiplication matrices generate this index.
 return gcd(gcd(abs(a*a-3*b*b),abs(c*c-3*d*d)),gcd(abs(a*d-b*c),abs(a*c-3*b*d)))

def determinant_audit(name:str)->dict:
 toks=(ROOT/(name+'.det')).read_text().split()
 n,L,da,db=map(int,toks)
 nn,k,LL,A,C,FF,E,Z,np0,bits=load(name)
 assert (n,L)==(nn,LL)
 val,verified=block(name) # Independent exact rational-equation checks.
 delta=Quad(F(da),F(db))
 gamma=val*delta*(L**k)
 assert gamma.a.denominator==gamma.b.denominator==1
 ga,gb=int(gamma.a),int(gamma.b)
 nd=abs(da*da-3*db*db);ng=abs(ga*ga-3*gb*gb)
 gi=common_ideal_norm((da,db),(ga,gb))
 hn=high(nd);hg=high(gi);hd=high(val.den_norm())
 assert hn//hg==hd and hn%hg==0
 checks=[]
 for p in (1009,1069,1093):
  sq=next(x for x in range(1,p) if x*x%p==3)
  for root in (sq,p-sq):
   M=np.array([[(a+b*root)%p for a,b in row]for row in A],dtype=np.int64)
   got=matdet(M,p);wanted=(da+db*root)%p
   assert got==wanted
   checks.append({'prime':p,'sqrt3':root,'det':got})
 print(name,'high internal=',log(hn),'common ideal high=',hg,'survives=',log(hd),flush=True)
 return {'internal_dimension':n,'boundary_dimension':k,'integer_equations_verified':verified['exact_integer_residuals_checked'],
  'det_internal_A':str(da),'det_internal_B':str(db),'det_full_A':str(ga),'det_full_B':str(gb),
  'log_high_internal_norm':log(hn),'high_internal_norm':str(hn),
  'log_high_denominator_norm':log(hd),'high_denominator_norm':str(hd),
  'high_common_ideal_norm':str(hg),'common_ideal_norm_integerized_pair':str(gi),
  'no_common_prime_ideal_above_45':hg==1,
  'raw_norm_gcd_high':str(high(gcd(nd,ng))),
  'modular_det_checks':checks,
  'exact_bareiss_quadratic_divisions':comb(n,3)}

def multiplication_defect()->dict:
 d=19;a=4;p=1009;sqrt3=next(x for x in range(1,p)if x*x%p==3)
 H=np.array([[pow(i+j+1,p-2,p)for j in range(d)]for i in range(d)],dtype=np.int64)
 HI=np.array([[((-1)**(i+j)*(i+j+1)*comb(d+i,d-j-1)*comb(d+j,d-i-1)*comb(i+j,i)**2)%p for j in range(d)]for i in range(d)],dtype=np.int64)
 assert np.array_equal(H@HI%p,np.eye(d,dtype=np.int64))
 Ts=[]
 for k in range(9):
  Hk=np.array([[pow(i+j+k+1,p-2,p)for j in range(d)]for i in range(d)],dtype=np.int64)
  T=HI@Hk%p;Ts.append(np.kron(T,T)%p)
 D=[1,0,-1,0,1];S=[5,3*sqrt3,-4,-3*sqrt3,3]
 W=[sum(D[i]*S[k-i]for i in range(len(D))if 0<=k-i<len(S))for k in range(9)]
 def mpol(c):
  return sum(((int(v)%p)*Ts[k]%p for k,v in enumerate(c)),np.zeros((d*d,d*d),dtype=np.int64))%p
 AD,BS,CW=mpol(D),mpol(S),mpol(W)
 E=(CW-BS@AD)%p
 bulk=[i*d+j for i in range(d-a)for j in range(d-a)]
 assert not np.any(E[:,bulk])
 r,pivots=rank_p(E,p)
 upper=2*a*d-a*a;lower=max(0,2*a*d-3*a*a)
 assert r==upper==136 and lower==104
 print('actual finite-section defect rank:',r,flush=True)
 return {'d':d,'n':1,'a':a,'prime':p,'sqrt3':sqrt3,'rank_mod_p':r,
         'exact_rank_over_K':r,'theoretical_upper':upper,'theoretical_lower':lower,
         'zero_bulk_columns':len(bulk),'pivot_columns':pivots,
         'matrix_sha256_mod_p':hashlib.sha256(E.astype('<i8').tobytes()).hexdigest()}

def main():
 out={'baseline':'995355a9c74885918bfaeea7ea8a495dbc952b1f','fixed_n':1,
      'blocks':{name:determinant_audit(name)for name in ('minus','plus')},
      'multiplication_defect':multiplication_defect()}
 high_delta=1;high_gcd=1
 for v in out['blocks'].values():high_delta*=int(v['high_internal_norm']);high_gcd*=int(v['high_common_ideal_norm'])
 prior=json.loads((BASE/'saturated_exact_results.json').read_text())
 target=int(prior['results']['full_original_saturated']['outside_45_denominator_norm'])
 # Cross-block cancellation is independently checked in the prior exact data and again here.
 assert gcd(int(out['blocks']['plus']['high_internal_norm']),int(out['blocks']['minus']['high_internal_norm']))==1
 assert high_gcd==1 and high_delta==target
 out['full']={'high_internal_norm':str(high_delta),'high_common_ideal_norm':'1',
  'high_final_denominator_norm':str(target),'log_high_internal_norm':log(high_delta),
  'all_high_internal_prime_ideals_survive':True}
 out['all_assertions_passed']=True
 (ROOT/'core_results.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
 print('all assertions passed',flush=True)
if __name__=='__main__':main()
