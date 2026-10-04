#!/usr/bin/env python3
"""Independent exact eta-product/field identities and cusp orders."""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import contextlib,io,json
with contextlib.redirect_stdout(io.StringIO()):
 import check_core as v
N=v.N;zero=[F(0)]*(N+1);one=zero.copy();one[0]=1

def power(a,k):
 if k<0:a=v.inv(a);k=-k
 b=one
 while k:
  if k&1:b=v.mul(b,a)
  a=v.mul(a,a);k//=2
 return b
def eta_prod(exps,shift=0):
 a=one
 for d,e in exps.items():
  for k in range(1,N//d+1):
   f=one.copy();f[d*k]=-1;a=v.mul(a,power(f,e))
 return [F(0)]*shift+a[:N+1-shift]
def add(*rows):return [sum(z)for z in zip(*rows)]
def scale(a,k):return [F(k)*z for z in a]
def sqrt(a):
 b=one.copy()
 for n in range(1,N+1):b[n]=(a[n]-sum(b[j]*b[n-j]for j in range(1,n)))/2
 return b
x=eta_prod({2:2,12:4,4:-4,6:-2},1);x2=v.mul(x,x)
r=sqrt(add(one,scale(x,2),scale(x2,-3)));s0=sqrt(add(one,scale(x,-2),scale(x2,-3)))
p4=eta_prod({4:-1,6:4,8:-4,12:1});p6=eta_prod({6:-4,8:9,12:-6,24:1})
p4rhs=scale(v.mul(add(one,scale(x2,-1)),add(v.mul(add(one,scale(x,3)),r),v.mul(add(one,scale(x,-3)),s0))),F(1,2))
assert p4==p4rhs
A=add(scale(one,-1),scale(x,2),scale(x2,-6),scale(power(x,3),-18),scale(power(x,4),27));B=add(scale(one,-1),scale(x,-2),scale(x2,-6),scale(power(x,3),18),scale(power(x,4),27))
num=add(v.mul(v.mul(add(one,scale(x,-1)),B),s0),scale(v.mul(v.mul(add(one,x),A),r),-1))
den=scale(v.mul(power(x,3),power(add(one,scale(x2,-1)),2)),64)
assert v.mul(den,p6)==num
cs=[1,2,3,4,6,8,12,24]
exps=[{4:-1,6:4,8:-4,12:1},{6:-4,8:9,12:-6,24:1}]
orders=[]
for es in exps:
 assert sum(es.values())==sum(d*e for d,e in es.items())==sum(F(e,d)for d,e in es.items())==0
 orders.append([sum(F(gcd(c,d)**2*e,d)for d,e in es.items())/gcd(c*c,24)for c in cs])
assert orders==[[0,0,2,-1,2,-4,1,0],[0,0,-3,1,-3,8,-3,0]]
assert orders[0][2]*orders[1][3]-orders[1][2]*orders[0][3]==-1
out={'status':'PASS','series_verified_through_q_degree':N,'P4_pole_bound':16,'P4_difference_order_at_least':N+1,'P6_pole_bound':28,'P6_difference_order_at_least':N+1-3,'cusp_denominators':cs,'orders':[[str(x)for x in row]for row in orders],'divisor_minor':-1,'scope':'Exact finite coefficients plus independently checked pole/divisor bounds form all-order meromorphic identity certificates; logarithm integrality proof is in the review'}
rpath=Path(__file__).resolve().parent;(rpath/'eta-unit-results.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
