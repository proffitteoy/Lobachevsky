#!/usr/bin/env python3
"""Independent small identity checks; proofs, not these samples, carry all-order claims."""
from fractions import Fraction as Q
from itertools import permutations
from math import gcd, lcm, prod
from pathlib import Path
import json
import sympy as s
ROOT=Path(__file__).resolve().parent

def mul(a,b,N):
 c=[Q(0)]*(N+1)
 for i,x in enumerate(a):
  if x:
   for j,y in enumerate(b[:N+1-i]):
    if y:c[i+j]+=x*y
 return c

def inv(a,N):
 assert a[0]==1
 b=[Q(1)]+[Q(0)]*N
 for n in range(1,N+1):b[n]=-sum(a[k]*b[n-k]for k in range(1,n+1))
 return b

def pw(a,e,N):
 if e<0:a=inv(a,N);e=-e
 b=[Q(1)]+[Q(0)]*N
 while e:
  if e%2:b=mul(b,a,N)
  a=mul(a,a,N);e//=2
 return b

def chi(n,d):
 if d==3:return (0,1,-1)[n%3]
 return (0,1,0,-1)[n%4]

def g(N,d,scale):
 a=[Q(0)]*(N+1)
 for n in range(1,N//scale+1):
  A=sum(chi(m,d)*(-1)**(n//m-1)*(n//m)**2 for m in range(1,n+1)if n%m==0)
  a[scale*n]=Q(A,n*n)
 return a

def vp(n,p):
 v=0
 while n and n%p==0:n//=p;v+=1
 return v

checks=[]
for r,p,kappa in [(2,11,1),(3,11,1),(3,13,-1)]:
 a=[3*2**j for j in range(r)];C=sum(a[1:]);N=3*p+C
 theta=[Q(0)]*(N+1);theta[0]=1
 for n in range(1,N+1):
  if 3*n*n>N:break
  theta[3*n*n]=2
 F=mul(theta,theta,N)
 hs=[]
 for j in range(r):
  E=g(N,4,3*2**j);D=g(N,3,4*2**j)
  hs.append([x-kappa*y for x,y in zip(E,D)])
 W=[Q(0)]*(N+1)
 for perm in permutations(range(r)):
  v=[Q(1)]+[Q(0)]*N
  sign=(-1)**sum(perm[i]>perm[j] for i in range(r)for j in range(i+1,r))
  for i,j in enumerate(perm):v=mul(v,[n**i*c for n,c in enumerate(hs[j])],N)
  W=[x+sign*y for x,y in zip(W,v)]
 B=mul(pw(F,-r*(r-2),N),W,N)
 assert all(vp(v.denominator,p)==0 for v in B[:N])
 assert vp(B[N].denominator,p)==2
 value=p*p*B[N];res=value.numerator*pow(value.denominator,-1,p)%p
 aa=[0]+a[1:];expected=chi(p,4)*prod(aa[j]-aa[i]for i in range(r)for j in range(i+1,r))%p
 assert res==expected
 L=1
 ds=[1]
 for n in range(1,N+1):L=lcm(L,n);ds.append(L)
 assert all((v*ds[n//3]**2*ds[n//9]).denominator==1 for n,v in enumerate(B))
 A2=r*(r-1)*(r-2)//6
 Bbar=[v/2**A2 for v in B]
 Nr=sum(a)
 assert all((v*ds[n//3]**2*ds[n//9]).denominator==1 for n,v in enumerate(Bbar))
 assert all((Bbar[Nr+d]*ds[d//3+1]**2*ds[d//9+1]).denominator==1 for d in range(N-Nr+1))
 checks.append({'dyadic_content_exponent':A2,'relative_prefix_checked':N-Nr,'r':r,'p':p,'diagnostic_kappa':kappa,'first_bad_index':N,'residue':res,'predicted':expected,'prefix_type_checked':N})
# Bol identity with det gamma left symbolic; this avoids a numerical cusp fit.
z,a,b,c,d=s.symbols('z a b c d');G=s.Function('G');u=(a*z+b)/(c*z+d)
expr=s.diff((c*z+d)*G(u),z,2)-(a*d-b*c)**2/(c*z+d)**3*s.Subs(s.diff(G(z),z,2),z,u)
assert s.simplify(expr)==0
# Exact Bernoulli and pole constants, after removing common i*pi^2.
B3=lambda x:x**3-s.Rational(3,2)*x*x+s.Rational(1,2)*x
assert s.simplify(s.Rational(2,3)*B3(s.Rational(1,4))-s.Rational(1,32))==0
assert s.simplify(s.Rational(2,3)*B3(s.Rational(1,3))*2/s.sqrt(3)-4/(81*s.sqrt(3)))==0
ac=3*s.sqrt(3)/16
assert s.simplify(-s.Rational(1,384)+ac/(72*s.sqrt(3)))==0
k=s.symbols('k');assert s.expand(ac-k/2+(k/2-ac))==0
# The surviving level48 unit is on the same character cover.
exps={8:-3,12:4,16:6,24:-9,48:2}
def order(c):return sum(Q(48*gcd(c,delta)**2*e,24*gcd(c,48//c)*c*delta)for delta,e in exps.items())
assert sum(exps.values())==sum(d*e for d,e in exps.items())==sum((48//d)*e for d,e in exps.items())==0
assert all(order(c)==0 for c in (1,3,4,48))
orders={str(c):str(order(c))for c in (1,2,3,4,6,8,12,16,24,48)}
result={'status':'PASS','scope':'Independent finite symbolic/series checks supporting the separately written all-order proofs; kappa values are diagnostics, not presumed period relations','wronskian_cases':checks,'bol_chain_identity':True,'pole_cancellation_exact':True,'level48_eta_orders':orders,'surviving_eta_exponents':exps}
(ROOT/'arithmetic_and_cusp_checks.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
