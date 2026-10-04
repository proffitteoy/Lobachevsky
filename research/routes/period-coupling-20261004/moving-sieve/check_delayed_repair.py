#!/usr/bin/env python3
"""Exact rational, two-character regression for the delayed all-prime repair."""
from fractions import Fraction as F
from math import isqrt,prod
from pathlib import Path
import sympy as s, json

def c4(n):return 0 if n%2==0 else (-1)**((n-1)//2)
def c3(n):return 0 if n%3==0 else (1 if n%3==1 else -1)
def g(c,n):
 if n<=0:return F(0)
 return sum((F(c(int(m))*(-1)**(n//int(m)-1),int(m)**2) for m in s.divisors(n)),F(0))
def pair(n):return (g(c4,n//3) if n%3==0 else F(0),-g(c3,n//4) if n%4==0 else F(0))
results=[]
for N in [99,180,300,600]:
 Z=N//3; D=1
 while D<=Z:D*=2
 T=[int(p) for p in s.primerange(isqrt(Z)+1,Z+1) if p>3]
 inert=[p for p in T if c4(p)!=c3(p)]
 S4=sum((F(c4(p),p*p) for p in T),F(0));S3=sum((F(c3(p),p*p) for p in T),F(0));c=S4-S3
 assert 1-S4+c==1-S3
 assert c.denominator==prod(p*p for p in inert)
 small=prod(int(p)**(2*int(s.integer_log(Z,int(p))[0])) for p in s.primerange(2,isqrt(Z)+1))
 coeff=[]
 for n in range(3*D+1):
  a,b=pair(n)
  for p in T:
   if n%p==0:
    aa,bb=pair(n//p);a-=F(c4(p),p*p)*aa;b-=F(c3(p),p*p)*bb
  if n%(3*D)==0:a+=c*g(c4,n//(3*D))
  coeff.append((a,b))
  if n<=N:assert (a*small).denominator==(b*small).denominator==1
 a,b=coeff[3*D]
 for p in inert:
  assert a.denominator%(p*p)==0 and a.denominator%(p**3)!=0
  assert b.denominator%p!=0
 for p in inert:
  if p*p>4*Z:
   assert all(aa.denominator%p and bb.denominator%p for aa,bb in coeff[:3*D])
 results.append({'N':N,'D':D,'repair_degree':3*D,'inert_primes':inert,'repair_denominator':c.denominator,'prefix_small_prime_clear':True,'first_restoration_for_p_gt_2sqrtZ':True})
out={'cases':results,'all_assertions_pass':True};Path(__file__).with_name('DELAYED_REPAIR_CHECKS.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
