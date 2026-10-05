#!/usr/bin/env python3
"""All negative Smith layers for the same d=19 normalized matrix.
Uses restriction of scalars to Z_p, so split/inert/ramified primes are all included.
"""
from __future__ import annotations
import sys,json,argparse,time
from pathlib import Path
from math import comb,log
from fractions import Fraction
import numpy as np
ROOT=Path(__file__).resolve().parent;sys.set_int_max_str_digits(0)
PRIMES=(2,3,5,7,11,13,17,19,23,29,31,37,41,43)

def valuation(z,p):
 k=0
 while z%p==0:z//=p;k+=1
 return k

def norm_Q():
 ds=[]
 for name in ('plus','minus'):
  n,L,A,B=map(int,(ROOT/(name+'.det')).read_text().split());ds.append(A*A-3*B*B)
 d=19;h=1
 for j in range(d):h*=(2*j+1)*comb(2*j,j)**2
 return Fraction(ds[0]*ds[1]*h**(4*d),L**(2*d*d)*4**(d*(d-1)))

def layers(A,p,E):
 mod=p**E;A=A.copy()%mod;answer={}
 for ell in range(E):
  r=0;N=len(A)
  for c in range(N):
   rows=np.flatnonzero(A[r:,c]%p)
   if not len(rows):continue
   rr=r+int(rows[0]);A[[r,rr]]=A[[rr,r]]
   if c!=r:A[:,[r,c]]=A[:,[c,r]]
   inv=pow(int(A[r,r]),-1,mod)
   fac=A[r+1:,r]*inv%mod
   A[r+1:,r+1:]=(A[r+1:,r+1:]-fac[:,None]*A[r,r+1:])%mod
   A[r+1:,r]=0;r+=1
   if r==N:break
  answer[str(ell-E)]=r
  rem=A[r:,r:]
  assert not np.any(rem%p)
  A=rem//p;mod//=p
  if not len(A):break
 return answer

def run(p):
 assert p in PRIMES
 d=19;w=8;e=0;z=p
 while z<=45:e+=1;z*=p
 E=2*e;mod=p**E
 HI=np.array([[((-1)**(i+j)*(i+j+1)*comb(d+i,d-j-1)*comb(d+j,d-i-1)*comb(i+j,i)**2)%mod for j in range(d)]for i in range(d)],dtype=np.int64)
 H2I=np.kron(HI,HI)%mod
 D=[1,0,-1,0,1];Sa=[5,0,-4,0,3];Sb=[0,3,0,-3,0]
 Wa=[sum(D[i]*Sa[k-i]for i in range(5)if 0<=k-i<5)for k in range(9)]
 Wb=[sum(D[i]*Sb[k-i]for i in range(5)if 0<=k-i<5)for k in range(9)]
 GA=np.zeros((d*d,d*d),dtype=np.int64);GB=GA.copy()
 for k in range(9):
  X=[]
  for i in range(d):
   row=[]
   for j in range(d):
    den=i+j+k+1;v=0
    while den%p==0:den//=p;v+=1
    assert v<=e
    row.append(p**(e-v)*pow(den,-1,mod)%mod)
   X.append(row)
  hs=np.array(X,dtype=np.int64);T=np.kron(hs,hs)%mod
  GA=(GA+Wa[k]*T)%mod;GB=(GB+Wb[k]*T)%mod
 QA=H2I@GA%mod;QB=H2I@GB%mod
 R=np.block([[QA,3*QB%mod],[QB,QA]])%mod
 neg=layers(R,p,E);eminus=sum(-int(i)*m for i,m in neg.items())
 nn=norm_Q();vd=valuation(abs(nn.numerator),p)-valuation(nn.denominator,p)
 eplus=eminus+vd
 assert eplus>=0
 out={'p':p,'precision':E,'negative_smith_counts_restriction_of_scalars':neg,
 'E_minus':eminus,'valuation_norm_det_Q':vd,'E_plus':eplus}
 outpath=ROOT/'small_prime_layers';outpath.mkdir(exist_ok=True)
 (outpath/f'{p}.json').write_text(json.dumps(out,indent=2)+'\n')
 print(out,flush=True)

if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('prime',type=int);args=ap.parse_args();run(args.prime)
