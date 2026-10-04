#!/usr/bin/env python3
from fractions import Fraction as F
from math import isqrt,prod
from pathlib import Path
import sympy as S,json

def c4(n):return 0 if n%2==0 else (-1)**((n-1)//2)
def c3(n):return 0 if n%3==0 else (1 if n%3==1 else -1)
def g(c,n):return sum((F(c(int(m))*(-1)**(n//int(m)-1),int(m)**2) for m in S.divisors(n)),F(0)) if n else F(0)
def pair(n):return (g(c4,n//3) if n%3==0 else F(0),-g(c3,n//4) if n%4==0 else F(0))
def modf(f,p):
 assert f.denominator%p
 return (f.numerator*pow(f.denominator,-1,p))%p
out=[]
for p in [5,7,11]:
 N=6*p*p;Z=2*p*p;a=3*p*p;s=a+1
 T=list(map(int,S.primerange(isqrt(Z)+1,Z+1)))
 assert p not in T
 Ln=prod(int(l)**int(S.integer_log(Z,int(l))[0]) for l in S.primerange(2,isqrt(Z)+1))
 coeff=[]
 for n in range(N+1):
  E,C=pair(n)
  for ell in T:
   if n%ell==0:
    Ee,Cc=pair(n//ell);E-=F(c4(ell),ell*ell)*Ee;C-=F(c3(ell),ell*ell)*Cc
  assert (E*Ln*Ln).denominator==(C*Ln*Ln).denominator==1
  coeff.append((modf(p**4*E,p),modf(p**4*C,p)))
 assert all(x==(0,0) for x in coeff[:a]) and coeff[a]==(1,0)
 # Every antidiagonal factor is1; no determinant numerical computation is used.
 sign=(-1)**(a*(a+1)//2)
 out.append({'p':p,'N':N,'minor_size':s,'first_mod_p_nonzero':a,'p4_anti_diagonal':[1,0],'scaled_det_mod_p':sign%p,'det_valuation_at_each_prime_over_p':-4*s,'full_common_denominator_checked':True})
r={'cases':out,'all_assertions_pass':True};Path(__file__).with_name('MOVING_HANKEL_CHECKS.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(r,indent=2))
