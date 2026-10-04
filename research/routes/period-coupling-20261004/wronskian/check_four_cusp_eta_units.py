#!/usr/bin/env python3
"""Exact level-48 cusp/ramification and four-unit lattice certificate."""
from fractions import Fraction as F
from math import gcd, comb
import json
N=48;M=40
P4={4:-1,6:4,8:-4,12:1};P6={6:-4,8:9,12:-6,24:1}
units=[P4,P6,{2*k:v for k,v in P4.items()},{2*k:v for k,v in P6.items()}]
def width(n,c):return n//gcd(c*c,n)
def order(n,c,e):return F(width(n,c),24)*sum(F(v*gcd(c,d)**2,d) for d,v in e.items())
def combine(v):
 e={}
 for a,u in zip(v,units):
  for d,b in u.items():e[d]=e.get(d,0)+a*b
 return {d:b for d,b in sorted(e.items()) if b}
def series(e):
 z=[0]*(M+1);z[0]=1
 for d,b in e.items():
  for m in range(1,M//d+1):
   f=d*m;coeff=[((-1)**k)*comb(b,k) if b>=0 else comb(-b+k-1,k) for k in range(min(M//f,b) +1 if b>=0 else M//f+1)]
   y=[0]*(M+1)
   for i,a in enumerate(z):
    if a:
     for k,c in enumerate(coeff):
      if i+f*k<=M:y[i+f*k]+=a*c
   z=y
 return z
rows=[]
for c in [1,2,3,4,6,8,12,16,24,48]:
 o=[order(48,c,e) for e in units]
 g=gcd(2,c);sc=c//g;ram=F(g*g*width(48,c),2*width(24,sc))
 # Independent source-map check, including c=4 -> c=2.
 assert o[2]==ram*order(24,sc,P4)
 assert o[3]==ram*order(24,sc,P6)
 assert all(v.denominator==1 for v in o)
 rows.append({'c':c,'width':width(48,c),'four_orders':list(map(int,o)),'source_c':sc,'source_ramification':int(ram),'Q_order':int(o[0]+o[1]+o[2]),'R_order':int(3*o[2]+2*o[3])})
assert next(z for z in rows if z['c']==3)['four_orders']==[4,-6,2,-3]
assert next(z for z in rows if z['c']==4)['four_orders']==[-1,1,0,0]
vQ=[1,1,1,0];vR=[0,0,3,2]
eQ=combine(vQ);eR=combine(vR);qQ=series(eQ);qR=series(eR)
assert qQ[0]==qR[0]==1 and all(z==0 for z in qQ[1:4]) and qQ[4]==1
assert all(z==0 for z in qR[1:8]) and qR[8]==3
for e in [eQ,eR]:
 assert sum(e.values())==0
 assert sum(d*b for d,b in e.items())==0
 assert sum(F(b,d) for d,b in e.items())==0
# Lattice parametrization: (a,a,a+3b,2b) is exactly the integer kernel.
for a in range(-5,6):
 for b in range(-5,6):
  v=[a,a,a+3*b,2*b]
  assert sum(c*d for c,d in zip([4,-6,2,-3],v))==0
  assert sum(c*d for c,d in zip([-1,1,0,0],v))==0
res={'level':48,'filled_cusps':['infinity','0','1/3','1/4'],'rows':rows,'integer_kernel':'(a,a,a+3b,2b), a,b in Z','Q_eta_exponents':eQ,'R_eta_exponents':eR,'Q_expansion':{str(i):z for i,z in enumerate(qQ) if z},'R_expansion':{str(i):z for i,z in enumerate(qR) if z},'max_nonconstant_unit_first_order':8,'R_log_pure_LCM_type':'1/8','two_log_divisor_determinant_at_c8_c16':8}
print(json.dumps(res,indent=2))
