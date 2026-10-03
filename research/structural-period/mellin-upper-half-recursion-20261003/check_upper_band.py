#!/usr/bin/env python3
"""Bounded actual first-layer verification; no scalar denominator conclusion."""
import sys,json
from pathlib import Path
from math import prod
from fractions import Fraction as F
import sympy as sp
SOURCE=Path(__file__).resolve().parent/'published/experiments/results/2026-09-30-arithmetic-integration'
sys.path.insert(0,str(SOURCE))
from algorithms import Field,make_mellin,coefficients

def modq(v,p):
 v=F(v);assert v.denominator%p;return v.numerator*pow(v.denominator,-1,p)%p

def rank(A,p):
 a=[[int(v)%p for v in row]for row in A];rr=0
 for j in range(len(a[0])):
  z=next((i for i in range(rr,len(a))if a[i][j]),None)
  if z is None:continue
  a[rr],a[z]=a[z],a[rr];u=pow(a[rr][j],-1,p);a[rr]=[(v*u)%p for v in a[rr]]
  for i in range(rr+1,len(a)):
   if a[i][j]:
    u=a[i][j];a[i]=[(v-u*w)%p for v,w in zip(a[i],a[rr])]
  rr+=1
  if rr==len(a):break
 return rr

def regular(C,A,p):
 return [[modq(C.mulmat(A[i//C.r][j//C.r])[i%C.r,j%C.r],p)for j in range(C.r*len(A))]for i in range(C.r*len(A))]

def run(M,q,n):
 C=Field(M);o=make_mellin(C,q,n,0);r=o['regularizer'];t=r['t'];W=((t**M-1)**2*r['R']**2*r['S']).exquo(r['D']);H=r['correction'];wc,hc=coefficients(C,W),coefficients(C,H)
 T=max(o['cutoff'],W.degree()+1+2*M*(n-1));rows=[];entries=0;skipped=0
 for p in sp.primerange(T//2+1,T+1):
  p=int(p)
  if 2*p<=T or M%p==0 or p<=2*n:continue
  c=(p-1)%M;k=(p-1-c)//M
  nz=[j for j in range((len(wc)-1-c)//M+1)if wc[c+M*j]!=C.z]
  if not nz:
   predicted=0
  else:
   J=max(nz)
   if k<n+J-1:skipped+=1;continue
   leading=wc[c+M*J]
   if int(C.mulmat(leading).det())%p==0:skipped+=1;continue
   L=max(0,2*n-1-k+J);predicted=C.r*L*L
  raw=[[C.rat(p*p)*z for z in row]for row in o['H']];inter=[[C.rat(p*p)*z for z in row]for row in o['interior']]
  # Independently assemble the two residues from the actual finite polynomial/source coefficients.
  ix=[(i,j)for i in range(n+1)for j in range(n+1)];iy=[(i,j)for i in range(n)for j in range(n)]
  U=C.U(q,p)
  def f(v):
   a=p-1-M*v;return (hc[a]if 0<=a<len(hc)else C.z)-(C.rat(r['lam'])*U if M*v>=p else C.z)
  full=[[f(i+k0)if i+k0==j+l else C.z for k0,l in ix]for i,j in ix]
  inside=[[wc[p-1-M*(i+k0)]if i+k0==j+l and 0<=p-1-M*(i+k0)<len(wc)else C.z for k0,l in iy]for i,j in iy]
  for a,b in [(raw,full),(inter,inside)]:
   for ra,rb in zip(a,b):
    for va,vb in zip(ra,rb):
     assert all(modq(v,p)==0 for v in C.cs(va-vb));entries+=1
  ra,ri=rank(regular(C,raw,p),p),rank(regular(C,inter,p),p)
  assert ra==ri==predicted,(M,q,n,p,ra,ri,predicted)
  rows.append({'p':p,'residue':c,'coefficient_index':k,'zero_residue_class':not bool(nz),'predicted_regular_rank':predicted,'actual_full_rank':ra,'actual_internal_rank':ri})
 return {'M':M,'q':q,'n':n,'cutoff':T,'checked_primes':len(rows),'entry_identities':entries,'fixed_width_or_bad_exclusions':skipped,'cases':rows}

def main():
 rows=[]
 for M,q,n in [(8,[1,-2],3),(8,[1,-2],4),(8,[1,-1],3),(12,[1,-2],3),(10,[1,-2],3)]:
  row=run(M,q,n);rows.append(row);print(M,q,n,row['checked_primes'],row['entry_identities'],flush=True)
 Path(__file__).with_name('upper-band-first-layer-results.json').write_text(json.dumps({'status':'PASS','scope':'Original matrices, full and internal p^-2 layers only; no higher-layer or complete denominator bound','rows':rows},indent=2)+'\n')
 print('PASS',sum(x['checked_primes']for x in rows),'primes',sum(x['entry_identities']for x in rows),'entry identities')
if __name__=='__main__':main()
