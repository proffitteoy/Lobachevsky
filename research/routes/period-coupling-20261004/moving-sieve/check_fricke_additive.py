#!/usr/bin/env python3
"""Exact finite checks for independently derived target Fricke formula and additive sieve."""
import sympy as s
from fractions import Fraction as F
from math import isqrt, prod, gcd
import json
from pathlib import Path
q,rho,C=s.symbols('q rho C')
N=10

def trunc(x,n=N): return s.series(x,q,0,n+1).removeO().expand()
def eta(exps,n=N):
 a=s.Integer(1)
 for d,v in exps.items():
  for k in range(1,n//d+1): a=trunc(a*(1-q**(d*k))**v,n)
 return a

def c4(n): return 0 if n%2==0 else (-1)**((n-1)//2)
def c3(n): return 0 if n%3==0 else (1 if n%3==1 else -1)
def dual(c,n): return sum(c(d)*d*d for d in s.divisors(n))
def target_coef(n):
 a=dual(c4,n)-(dual(c4,n//2) if n%2==0 else 0)
 b=dual(c3,n)-(dual(c3,n//2) if n%2==0 else 0)
 return s.Rational(a,n*n)-s.Rational(8*b,3*n*n)*rho
# First three terms from the local ODE, avoiding numerical boundary derivatives.
t=s.symbols('t'); x=(1-t*t)/3
rr=s.sqrt((1-x)*(1+3*x)); ss=t*s.sqrt(1+x); w=rr*ss
R=(1-x)*rr; zz=(1-3*x*x-w)/2; hh=(5-9*x*x+3*w)/8; R4=R/hh
S=(1+x)*ss/R; y=(1-S)/8
ap=3*s.diff(y,t)-4*rho*s.sqrt(3)*s.diff(zz*zz,t)/R4
ap0=s.simplify(ap.subs(t,0)); ap1=s.simplify(s.diff(ap,t).subs(t,0))
h1=s.simplify(-s.Rational(2,3)*ap0)
# p_t=1/t+O(t), q_t=-4+O(t^2), source=-2a(t)/(3t)+O(t)
h2=s.simplify(C-ap1/6)
assert s.simplify(2*h1-target_coef(1))==0
assert s.simplify(4*h2-4*C-target_coef(2))==0
# Character divisor recurrence at good split primes; includes the Q -> Q^2 difference.
for p in [11,13,23,37]:
 eps=c4(p); assert eps==c3(p)
 for n in range(1,33):
  rhs=(eps+s.Rational(1,p*p))*target_coef(n)
  if n%p==0: rhs-=s.Rational(eps,p*p)*target_coef(n//p)
  assert s.simplify(target_coef(p*n)-rhs)==0
# Large-prime additive and full product filters agree through N0, rational coefficient pair.
def coeff_h(n):
 a=sum(F(c4(m)*(-1)**(n//(3*m)-1),m*m) for m in s.divisors(n//3)) if n%3==0 else F(0)
 b=-sum(F(c3(m)*(-1)**(n//(4*m)-1),m*m) for m in s.divisors(n//4)) if n%4==0 else F(0)
 return a,b
examples=[]
for N0 in [99,180,300]:
 Z=N0//3
 primes=[p for p in s.primerange(isqrt(Z)+1,Z+1) if p>3 and c4(p)==c3(p)]
 P=prod(primes); divs=[1]
 for p in primes: divs += [d*p for d in divs[:]]
 for n in range(N0+1):
  add=list(coeff_h(n)) if n else [F(0),F(0)]
  full=[F(0),F(0)]
  for p in primes:
   if n and n%p==0:
    a,b=coeff_h(n//p); add[0]-=F(c4(p),p*p)*a; add[1]-=F(c4(p),p*p)*b
  for d in divs:
   if n and n%d==0:
    a,b=coeff_h(n//d); mu=(-1)**sum(d%p==0 for p in primes); wt=F(mu*c4(d),d*d)
    full[0]+=wt*a; full[1]+=wt*b
  assert add==full
  for p in primes:
   assert add[0].denominator%p and add[1].denominator%p
 # Predicted support union for local x monodromy, abstracted independently.
 support={0,P}
 for p in primes: support |= {(n*(P//p))%(2*P) for n in range(2*p)}
 rank=2+2*sum(p-1 for p in primes)
 assert len(support)==rank
 assert gcd(2*P,*support)==1
 examples.append({'N':N0,'primes':primes,'P':P,'monodromy_rank':rank,'prefix_match':True})
out={'target_coefficients':[str(target_coef(n)) for n in range(1,9)],'ODE_first_two_coefficients':True,'dual_Hecke_checks':4*32,'additive_prefix_examples':examples,'all_assertions_pass':True}
p=Path(__file__).with_name('FRICKE_ADDITIVE_CHECKS.json'); p.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
