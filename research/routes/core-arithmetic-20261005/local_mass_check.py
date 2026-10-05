#!/usr/bin/env python3
"""Check the two negative Smith layers on the fixed d=19 matrix at p=37.
Finite verification only; the all-order argument is in REPORT_ZH.md.
"""
from math import comb,log,sin,pi,sqrt
from pathlib import Path
import numpy as np,json
ROOT=Path(__file__).resolve().parent

def negative_layers(p2A,p):
 """Smith exponents of A below zero, given p^2 A integral mod p^2."""
 mod=p*p;A=p2A.copy()%mod;n=len(A);k=0
 while k<n:
  ri,ci=np.nonzero(A[k:,k:]%p)
  if not len(ri):break
  rr=k+int(ri[0]);cc=k+int(ci[0])
  A[[k,rr]]=A[[rr,k]];A[:,[k,cc]]=A[:,[cc,k]]
  inv=pow(int(A[k,k]),-1,mod)
  fac=A[k+1:,k]*inv%mod
  A[k+1:,k+1:]=(A[k+1:,k+1:]-fac[:,None]*A[k,k+1:])%mod
  A[k+1:,k]=0;k+=1
 rem=A[k:,k:]
 assert not np.any(rem%p)
 rem=(rem//p)%p;r=0
 for c in range(len(rem)):
  rows=np.flatnonzero(rem[r:,c])
  if not len(rows):continue
  rr=r+int(rows[0]);rem[[r,rr]]=rem[[rr,r]]
  inv=pow(int(rem[r,c]),-1,p)
  rem[r,c:]=rem[r,c:]*inv%p
  rem[r+1:,c:]=(rem[r+1:,c:]-rem[r+1:,c,None]*rem[r,c:])%p
  r+=1
  if r==len(rem):break
 return {'minus_two':k,'minus_one':r,'negative_mass':2*k+r}

def run():
 d=19;w=8;p=37;mod=p*p
 # exact H^{-1}; all operations reduced mod p^2, no float linear algebra.
 HI=np.array([[((-1)**(i+j)*(i+j+1)*comb(d+i,d-j-1)*comb(d+j,d-i-1)*comb(i+j,i)**2)%mod for j in range(d)]for i in range(d)],dtype=np.int64)
 H2I=np.kron(HI,HI)%mod
 hs=[]
 for k in range(w+1):
  X=[]
  for i in range(d):
   row=[]
   for j in range(d):
    den=i+j+k+1
    if den%p==0:
     row.append(pow(den//p,-1,mod))
    else:row.append(p*pow(den,-1,mod)%mod)
   X.append(row)
  hs.append(np.array(X,dtype=np.int64))
 rows=[]
 roots=[]
 for t in range(p):
  if t*t%p==3:
   # Hensel lift of sqrt(3) to Z/p^2Z.
   tl=t+p*((3-t*t)//p*pow(2*t,-1,p)%p)
   assert (tl*tl-3)%mod==0;roots.append(tl)
 for rt in roots:
  D=[1,0,-1,0,1];S=[5,3*rt,-4,-3*rt,3]
  W=[sum(D[i]*S[k-i]for i in range(5)if 0<=k-i<5)%mod for k in range(9)]
  p2G=sum(((c*np.kron(hs[k],hs[k]))%mod for k,c in enumerate(W)),np.zeros((d*d,d*d),dtype=np.int64))%mod
  p2Q=H2I@p2G%mod
  p2H=np.kron(hs[0],hs[0])%mod
  G=negative_layers(p2G,p);H=negative_layers(p2H,p);Q=negative_layers(p2Q,p)
  ell=2*d-p+w;ell0=2*d-p
  assert G=={'minus_two':ell*ell,'minus_one':2*ell*(d-ell),'negative_mass':2*d*ell}
  assert H['negative_mass']==2*d*ell0
  assert Q['negative_mass']>=2*w*d
  rows.append({'sqrt3_mod_p2':rt,'weighted':G,'reference':H,'normalized':Q,
               'guaranteed_normalized_negative_mass':2*w*d})
  print(rows[-1],flush=True)
 c=1+2*sin(pi/24);rho=c+sqrt(c*c-1);C=24*log(rho*rho/((c+1)/2))
 out={'fixed_d':d,'fixed_n':1,'p':p,'rows':rows,'C12':C,
  'fixed_old_regularizer_mass_constant':144*(32+2*log(15/16)),
  'all_possible_q_uniform_mass_constant':144*(32+2*log(3/4)),
  'all_possible_q_required_compensation':144*(32+2*log(3/4))-C,
  'all_assertions_passed':True}
 (ROOT/'local_mass_results.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':run()
