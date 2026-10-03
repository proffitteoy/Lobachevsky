#!/usr/bin/env python3
"""Actual modular Schur elimination through p^3, checking the reduced original pair mod p."""
import json
from pathlib import Path
from check_upper_band import Field,make_mellin
from algorithms import regular_mod

def mm(A,B,m):
 if not A:return []
 if not B:return [[]for _ in A]
 bt=list(zip(*B));return [[sum(x*y for x,y in zip(row,col))%m for col in bt]for row in A]

def inv(A,m,p):
 n=len(A);a=[[x%m for x in row]+[int(i==j)for j in range(n)]for i,row in enumerate(A)]
 for k in range(n):
  z=next(i for i in range(k,n)if a[i][k]%p);a[k],a[z]=a[z],a[k];v=pow(a[k][k],-1,m);a[k]=[x*v%m for x in a[k]]
  for i in range(n):
   if i!=k:
    v=a[i][k];a[i]=[(x-v*y)%m for x,y in zip(a[i],a[k])]
 return [r[n:]for r in a]

def schur(A,k,m,p):
 if k==0:return [[v%m for v in r]for r in A]
 if k==len(A):return []
 H=[r[:k]for r in A[:k]];B=[r[k:]for r in A[:k]];C=[r[:k]for r in A[k:]];D=[r[k:]for r in A[k:]]
 v=mm(mm(C,inv(H,m,p),m),B,m);return [[(x-y)%m for x,y in zip(r,s)]for r,s in zip(D,v)]

def remainder(C,A,d,L,p):
 q=d-L;inds=[(i,j)for i in range(d)for j in range(d)];hi=[k for k,(i,j)in enumerate(inds)if i>=q and j>=q];mid=[k for k,(i,j)in enumerate(inds)if (i>=q)!=(j>=q)];lo=[k for k,(i,j)in enumerate(inds)if i<q and j<q];order=[k*C.r+a for k in hi+mid+lo for a in range(C.r)]
 a=regular_mod(C,A,p,3,scale=2);a=[[a[i][j]for j in order]for i in order]
 z=schur(a,C.r*L*L,p**3,p);assert all(v%p==0 for r in z for v in r);z=[[v//p for v in r]for r in z]
 z=schur(z,C.r*2*L*q,p**2,p);assert all(v%p==0 for r in z for v in r);return [[(v//p)%p for v in r]for r in z]

def main():
 path=Path(__file__).resolve().parent;data=json.loads((path/'upper-band-first-layer-results.json').read_text());rows=[]
 for x in data['rows']:
  C=Field(x['M']);o=make_mellin(C,x['q'],x['n'],0);n=x['n'];cache={}
  for y in x['cases']:
   p=y['p'];L=int((y['predicted_regular_rank']//C.r)**.5);j=n-L
   if j not in cache:
    cache[j]=make_mellin(C,x['q'],j,0)if j else {'H':[[o['H'][0][0]]],'interior':[]}
   small=cache[j];checks=0
   for A,d,B in [(o['H'],n+1,small['H']),(o['interior'],n,small['interior'])]:
    v=remainder(C,A,d,L,p);target=regular_mod(C,B,p,1,scale=0)if B else []
    assert v==target,(x['M'],x['q'],n,p,d,j);checks+=sum(map(len,v))
   rows.append({'M':x['M'],'q':x['q'],'n':n,'p':p,'L':L,'reduced_order':j,'reduced_regular_entry_checks':checks})
  print(x['M'],x['q'],n,'PASS',flush=True)
 out={'status':'PASS','scope':'Same34 original-prime cases; full cross-block Schur elimination modulo p^3, both integral remainders checked against the independently rebuilt smaller-order original pair modulo p; no equality at higher precision or global denominator estimate asserted','pairs':len(rows),'entry_checks':sum(x['reduced_regular_entry_checks']for x in rows),'rows':rows}
 (path/'upper-band-remainder-results.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',out['pairs'],out['entry_checks'])
if __name__=='__main__':main()
