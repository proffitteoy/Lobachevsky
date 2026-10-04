from fractions import Fraction as Q
from math import lcm,comb
from pathlib import Path
import json
N=40
Z=[Q(0)]*(N+1);ONE=Z[:];ONE[0]=1;X=Z[:];X[1]=1
add=lambda a,b:[x+y for x,y in zip(a,b)]
sc=lambda a,b:[x*b for x in a]
def mul(a,b):
 c=Z[:]
 for i,x in enumerate(a):
  if x:
   for j,y in enumerate(b[:N+1-i]):
    if y:c[i+j]+=x*y
 return c
def inv(a):
 b=Z[:];b[0]=Q(1)/a[0]
 for n in range(1,N+1):b[n]=-sum(a[k]*b[n-k]for k in range(1,n+1))/a[0]
 return b
def pw(a,k):
 if k<0:return pw(inv(a),-k)
 b=ONE[:]
 while k:
  if k%2:b=mul(b,a)
  a=mul(a,a);k//=2
 return b
def sq(a):
 b=ONE[:]
 for n in range(1,N+1):b[n]=(a[n]-sum(b[k]*b[n-k]for k in range(1,n)))/2
 return b
def comp(a,b):
 c=Z[:];d=ONE[:]
 for v in a:
  if v:c=add(c,sc(d,v))
  d=mul(d,b)
 return c
def dil(a,k):return [a[n//k]if n%k==0 else Q()for n in range(N+1)]
def eta(exps):
 a=ONE[:]
 for d,e in exps.items():
  for k in range(d,N+1,d):
   f=ONE[:];f[k]=-1;a=mul(a,pw(f,e))
 shift=sum(d*e for d,e in exps.items())//24
 return Z[:shift]+a[:N+1-shift]
def recur(A,B,C):
 u=[Q(1),Q(C)];v=[Q(0),Q(1)]
 for n in range(1,N):
  u.append(((A*n*(n+1)+C)*u[-1]-B*n*n*u[-2])/(n+1)**2)
  v.append(((A*n*(n+1)+C)*v[-1]-B*n*n*v[-2])/(n+1)**2)
 return u,v
AC,BC=recur(10,9,3);AE,BE=recur(12,32,4)
r=sq(mul(add(ONE,sc(X,-1)),add(ONE,sc(X,3))));s=sq(mul(add(ONE,X),add(ONE,sc(X,-3))));w=mul(r,s);R=mul(add(ONE,sc(X,-1)),r)
y=sc(add(ONE,sc(mul(mul(add(ONE,X),s),inv(R)),-1)),Q(1,8))
z=sc(add(add(ONE,sc(pw(X,2),-3)),sc(w,-1)),Q(1,2));h=sc(add(add(sc(ONE,5),sc(pw(X,2),-9)),sc(w,3)),Q(1,8))
F=comp(AE,y);U4=mul(mul(R,inv(h)),comp(BC,pw(z,2)));V=comp(BE,y);xq=eta({2:2,12:4,4:-4,6:-2})
assert comp(z,xq)==dil(xq,2)
assert mul(add(ONE,sc(y,-4)),F)==comp(F,z)
records=[];xk=X[:];Jprod=ONE[:]
for k in range(5):
 m=2**k;J=mul(F,inv(comp(F,xk)));assert J==Jprod
 assert all(a.denominator==1 for a in J+xk)
 assert comp(xk,xq)==dil(xq,m)
 U=mul(J,comp(U4,xk));VV=mul(J,comp(V,xk))
 for n in range(N+1):
  assert (U[n]*lcm(*range(1,n//(4*m)+1))**2).denominator==1
  assert (VV[n]*lcm(*range(1,n//(3*m)+1))**2).denominator==1
 records.append({'k':k,'x_k_order':next((n for n,v in enumerate(xk)if v),None),'C_LCM_scale':4*m,'E_LCM_scale':3*m,'J_coefficients':list(map(str,J[:16]))})
 Jprod=mul(Jprod,inv(add(ONE,sc(comp(y,xk),-4))));xk=comp(z,xk)
res={'PASS':True,'N':N,'all_prime_type_proof':'integral unit/composition argument in TOWER_ENTRY_ZH.md; finite coefficients are replay checks only','records':records}
p=Path(__file__).resolve().parent;(p/'TOWER_SERIES_EXACT.json').write_text(json.dumps(res,indent=2)+'\n');print(json.dumps(res,indent=2))
