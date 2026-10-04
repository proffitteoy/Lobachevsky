from fractions import Fraction as F
from math import prod, gcd, lcm
import json
from pathlib import Path

def primes(n):
 return [p for p in range(2,n+1) if all(p%d for d in range(2,int(p**.5)+1))]
def chi(n,c):
 if c==4:return 0 if n%2==0 else (1 if n%4==1 else -1)
 return 0 if n%3==0 else (1 if n%3==1 else -1)
def mob(n):
 s=1
 for p in primes(n):
  if n%(p*p)==0:return 0
  if n%p==0:s=-s
 return s

def gcoeff(a,c,N):
 v=[F(0) for _ in range(N+1)]
 for m in range(1,N//a+1):
  w=F(chi(m,c),m*m)
  for j in range(1,N//(a*m)+1):v[a*m*j]+=w*(1 if j%2 else -1)
 return v

out=[]
for p in [5,7]:
 N=6*p*p; Z=N//3; S=[q for q in primes(Z) if q!=p]; P=prod(S); D=1
 while D<=Z:D*=2
 assert 3*D>N
 for c,a in [(4,3),(3,4)]:
  g=gcoeff(a,c,N); E=g[:]; A=F(1)
  for ell in S:
   w=F(chi(ell,c),ell*ell); prev=E[:]
   for j in range(ell,N+1,ell):E[j]-=w*prev[j//ell]
   A*=1-w
  T=[F(0) for _ in range(N+1)]; C=F(0)
  for d in range(1,Z+1):
   if d%p==0:continue
   w=F(mob(d)*chi(d,c),d*d)
   C+=w
   if w:assert P% d==0 and (P*P*w).denominator==1
   for j in range(d,N+1,d):T[j]+=w*g[j//d]
  expected=[F(0) for _ in range(N+1)]
  for m in [1,p,p*p]:
   w=F(chi(m,c),m*m)
   for k in range(1,N//(a*m)+1):expected[a*m*k]+=w*(1 if k%2 else -1)
  assert E==T==expected
  assert (P*P*A).denominator==(P*P*C).denominator==1
  out.append({'p':p,'character':c,'N':N,'checks':'full Euler = truncated Mobius = witness jets; P^2 source coefficients and totals integral'})
 L=lcm(P,2*D)
 assert L==P*D and L//(2*D)==P//2
 # The formal target identity R(s^2)-R(s) has first coefficient -r1.
 R=[F(17,5),F(7,11),F(-9,2),F(3,4)]
 delta=[F(0) for _ in range(7)]
 for j,v in enumerate(R):delta[2*j]-=2*D*v;delta[j]+=2*D*v
 assert delta[0]==0 and delta[1]==2*D*R[1]
result={'pass':True,'cases':out,'target_checks':'L=lcm(P,2D)=PD; exact jet order P/2; formal constant cancellation and leading sign', 'scope':'exact small prefix and formal-identity regression; all-prime and Bol arguments are in the proof'}
Path(__file__).with_name('UNCONDITIONAL_COMPLETION_EXACT_CHECKS.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(result,ensure_ascii=False,indent=2))
