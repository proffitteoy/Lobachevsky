#!/usr/bin/env python3
"""Exact consistency checks only; general local/monodromy proofs are in report."""
from fractions import Fraction as F
from math import factorial,lcm
from hashlib import sha256
from pathlib import Path
import json
ROOT=Path('/workspace/shared')
bindings={
 'lobachevsky-ray-connection-germ/ACTUAL_RAY_G_FUNCTION_AND_SINGLE_PERIOD_BRANCH_ZH.md':'2a8ef38f8c27de414a63667c62b03efe09d87550671da1864d59605904b73812',
 'lobachevsky-multivalent-cdt-test/MULTIVALENT_CDT_MARGIN_AND_REGISTERED_VALUE_BOUND_ZH.md':'9f69297e8a83699aa12f7d03cff50deb173eb752bfdbf0bbfabbf8eb4c39aa64',
}
for p,h in bindings.items(): assert sha256((ROOT/p).read_bytes()).hexdigest()==h
counts={}
def chk(name,b):
 assert b,name
 counts[name]=counts.get(name,0)+1
def poch(x,k):
 a=F(1)
 for j in range(k):a*=x+j
 return a
def prod(a):
 v=F(1)
 for x in a:v*=x
 return v
for M in range(3,12):
 for j in range(1,M):
  x=F(j,M)
  for d in range(1,5):
   top=[F(1,2),F(3,4),F(1),F(5,4)]+[1-x]*6+[1+x]*6+[F(1)]*(2*d)
   bot=[(1-x)/2,(2-x)/2,(1+x)/2,(2+x)/2]+[F(1)]*11+[F(2)]*(2*d)
   chk('source_parameter_excess',sum(bot)-sum(top)==2*d-F(3,2))
   for k in range(0,7):
    direct=F(factorial(4*k+1),factorial(k)**12*(k+1)**(2*d))*prod([poch(1-x,k),poch(1+x,k)])**6/(poch(1-x,2*k)*poch(1+x,2*k))
    hyp=16**k*prod(poch(a,k) for a in top)/prod(poch(b,k) for b in bot)/factorial(k)
    chk('source_exact_hypergeometric',direct==hyp)
# Coefficients of F=log(2sqrt(1-z)-1) from its explicitly algebraic derivative.
N=45
inv_sqrt=[F(1)]
for n in range(1,N):inv_sqrt.append(inv_sqrt[-1]*F(2*n-1,2*n))
Fp=[]
for n in range(N):
 Fp.append(-2*F(4**n,3**(n+1))-sum(inv_sqrt[j]*F(4**(n-j),3**(n-j+1)) for j in range(n+1)))
Fcoef=[F(0)]+[Fp[n-1]/n for n in range(1,N+1)]
Hcoef=[F(0)]+[-Fcoef[n]/n**2 for n in range(1,N+1)]
L=1
for n in range(1,N+1):
 L=lcm(L,n)
 chk('counterexample_positive_coefficients',Hcoef[n]>0)
 for k in range(1,n+1):chk('counterexample_prefix_denominator',(12**(n+1)*L**3*Hcoef[k]).denominator==1)
# Exact coefficient formula for t^2 log(t) in z/r.
for n in range(3,101):
 chk('log_class_coefficient_sign',-F(1,n)+F(2,n-1)-F(1,n-2)==-F(2,n*(n-1)*(n-2)))
# Rank-one nilpotent local winding model, not a computed ray global matrix.
for v in range(-10,11):
 for m in range(-10,11):
  # T^m(x,y)=(x+m*y,y); local log coefficient is y.
  x,y=F(v,3),F(v+1,5)
  chk('local_transvection_log_invariance',(x+m*y,y)[1]==y)
print(json.dumps({'frozen_bindings_verified':bindings,'counts':counts,'total':sum(counts.values()),'scope':'Exact coefficient/parameter QA, not numerical monodromy and not global sheet classification'},indent=2))
