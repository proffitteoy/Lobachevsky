from fractions import Fraction as Q
from math import lcm
from itertools import permutations
from pathlib import Path
import json
N=120
zero=lambda:[Q(0)]*(N+1)
one=zero();one[0]=1

def chi(n,D):
 if D==3:return 0 if n%3==0 else (1 if n%3==1 else -1)
 return 0 if n%2==0 else (1 if n%4==1 else -1)
def prime(n):return n>=2 and all(n%d for d in range(2,int(n**.5)+1))
def mul(a,b):
 c=zero()
 for i,u in enumerate(a):
  if u:
   for j,v in enumerate(b[:N+1-i]):
    if v:c[i+j]+=u*v
 return c
def inv(a):
 b=zero();b[0]=Q(1)/a[0]
 for n in range(1,N+1):b[n]=-sum(a[k]*b[n-k] for k in range(1,n+1))/a[0]
 return b
def power(a,k):
 if k<0:return power(inv(a),-k)
 b=one[:]
 while k:
  if k&1:b=mul(b,a)
  a=mul(a,a);k//=2
 return b
def g(D,a=1,exclude=()):
 b=zero()
 for m in range(1,N//a+1):
  if any(m%p==0 for p in exclude):continue
  for t in range(1,N//(a*m)+1):b[a*m*t]+=Q(chi(m,D)*(-1)**(t-1),m*m)
 return b
def dil(a,d):return [a[n//d] if n%d==0 else Q(0) for n in range(N+1)]
S=[p for p in range(5,N//3+1) if prime(p) and chi(p,3)==chi(p,4)]
sieve=[]
for D,a in [(4,3),(3,4)]:
 b=g(D,a)
 for p in S:
  bp=dil(b,p);b=[u-Q(chi(p,D),p*p)*v for u,v in zip(b,bp)]
 assert b==g(D,a,S)
 for p in S:assert all(c.denominator%p for c in b)
 sieve.append({'character':D,'source_scale':a,'PASS':True})
theta=zero();theta[0]=1
for m in range(1,int((N/3)**.5)+1):theta[3*m*m]=2
F=mul(theta,theta)
content=[]
for r in (2,3,4):
 H=[]
 for j in range(r):
  e=g(4,3*2**j);c=g(3,4*2**j);H.append([u-Q(2,5)*v for u,v in zip(e,c)])
 det=zero()
 for perm in permutations(range(r)):
  term=one[:]
  for i,j in enumerate(perm):term=mul(term,[Q(n**i)*v for n,v in enumerate(H[j])])
  sign=(-1)**sum(perm[i]>perm[j] for i in range(r) for j in range(i+1,r))
  det=[u+sign*v for u,v in zip(det,term)]
 B=mul(power(F,-r*(r-2)),det)
 A=r*(r-1)*(r-2)//6;Nr=3*(2**r-1)
 for n,c in enumerate(B):
  fac=5**r*lcm(*range(1,n//3+1))**2*lcm(*range(1,n//9+1))
  assert (c*fac/Q(2**A)).denominator==1
  if n>=Nr:
   d=n-Nr;fac=5**r*lcm(*range(1,d//3+2))**2*lcm(*range(1,d//9+2))
   assert (c*fac/Q(2**A)).denominator==1
 content.append({'r':r,'A_r':A,'order':Nr,'normalized_leading':str(B[Nr]/2**A),'PASS':True})
out={'PASS':True,'N':N,'split_primes':S,'sieve':sieve,'dyadic_content':content}
p=Path(__file__).resolve().parent;(p/'FROBENIUS_SIEVE_CONTENT_CHECKS.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
