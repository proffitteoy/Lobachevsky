#!/usr/bin/env python3
"""One fixed N12 boundary-row regression. All-order proof is in the theorem."""
from fractions import Fraction as F
from math import lcm
from pathlib import Path
import json

def D(m):
 out=1
 for j in range(1,m+1):out=lcm(out,j)
 return out

def add(x,y):return(x[0]+y[0],x[1]+y[1])
def scale(q,x):return(q*x[0],q*x[1])
def mul_rt(sign,x):return(3*sign*x[1],sign*x[0])
def integral(x):return all(y.denominator==1 for y in x)

M=12;h=6;k=1;n=M*k+1;s=2*k+1;T=2*n+h-1
E=lcm(D(n+h),M*D(2*k));a=D(T)**2
B=[(0,0),(M,0),(0,M)]
cs=[E*D(n+max(x,y)+h) for x,y in B]
assert all(a%c==0 for c in cs)
C=1
for c in cs:C*=c
assert a**s%C==0
checks=[]
for sign,shift in ((1,0),(-1,h)):
 eps=1 if shift==0 else -1;A=shift+1
 co=[(F(0),F(0)),(F(1),F(0))]
 for j in range(2,2*n+h+1):co.append(add(mul_rt(sign,co[-1]),scale(-1,co[-2])))
 H1=[(F(0),F(0))];H2=[(F(0),F(0))]
 for j in range(1,len(co)):
  H1.append(add(H1[-1],scale(F(1,j),co[j])))
  H2.append(add(H2[-1],scale(F(1,j*j),co[j])))
 bc=ec=0
 for row,(x,y) in enumerate(B):
  c=cs[row]
  for u,v in B:
   u+=x+shift;v+=y+shift
   value=scale(-eps,H2[u]) if u==v else scale(F(eps,v-u),add(H1[v],scale(-1,H1[u])))
   assert integral(scale(c,value));bc+=1
  for u in range(n):
   for v in range(n):
    assert (F(c,(A+x+u)*(A+y+v))).denominator==1;ec+=1
 checks.append(dict(t_sign=sign,shift=shift,boundary_entries=bc,cross_entries=ec))
local= {str(p):sum(2 for j in range(1,k+1) if p<=n+M*j+h) for p in (23,29,31)}
out=dict(status='PASS',scope='One exact N12 k1 top-row regression; no n^2 inverse or finite-q scan',M=M,k=k,n=n,clearers=list(map(str,cs)),C=str(C),old_a_power=str(a**s),universal_factor=str(a**s//C),checks=checks,upper_band_clearer_valuations=local)
Path(__file__).with_name('row_clearer_checks.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(out,ensure_ascii=False))
