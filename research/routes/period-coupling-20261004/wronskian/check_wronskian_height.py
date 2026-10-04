#!/usr/bin/env python3
"""Independent small exact checks. No frozen imports or network; arithmetic proofs in companion note."""
from fractions import Fraction as Q
from itertools import permutations
from math import gcd, prod
import json
import sympy as s
N=60

def zero(): return [Q(0)]*(N+1)
def one():
 a=zero();a[0]=Q(1);return a
def add(a,b): return [u+v for u,v in zip(a,b)]
def neg(a):return [-v for v in a]
def scale(a,c):return [Q(c)*v for v in a]
def mul(a,b):
 c=zero()
 for i,aa in enumerate(a):
  if aa:
   for j,bb in enumerate(b[:N-i+1]):
    if bb:c[i+j]+=aa*bb
 return c
def inv(a):
 assert a[0]
 b=zero();b[0]=1/a[0]
 for n in range(1,N+1):b[n]=-sum(a[i]*b[n-i] for i in range(1,n+1))/a[0]
 return b
def power(a,k):
 if k<0:return power(inv(a),-k)
 b=one()
 while k:
  if k&1:b=mul(b,a)
  a=mul(a,a);k//=2
 return b
def sqrt1(a):
 assert a[0]==1
 b=one()
 for n in range(1,N+1):b[n]=(a[n]-sum(b[i]*b[n-i] for i in range(1,n)))/2
 return b
def deriv(a):return [(i+1)*a[i+1] for i in range(N)]+[Q(0)]
def integral(a):return [Q(0)]+[a[i-1]/i for i in range(1,N+1)]
def compose(a,b):
 assert b[0]==0
 ans=zero();p=one()
 for aa in a:
  if aa:ans=add(ans,scale(p,aa))
  p=mul(p,b)
 return ans
def rec(A,B,l):
 u=zero();v=zero();u[0]=1;u[1]=Q(l);v[1]=Q(1)
 for n in range(1,N):
  for a in (u,v):a[n+1]=((A*n*(n+1)+l)*a[n]-B*n*n*a[n-1])/Q((n+1)**2)
 return u,v
def lcm(a,b):return a*b//gcd(a,b)
D=[1]
for i in range(1,N+1):D.append(lcm(D[-1],i))
def first(a,m=13):return {str(i):str(z) for i,z in enumerate(a[:m]) if z}
def W(a,b):return add(mul(a,deriv(b)),neg(mul(deriv(a),b)))
x=zero();x[1]=1;x2=power(x,2);I=one()
R=sqrt1(mul(power(add(I,neg(x)),3),add(I,scale(x,3))))
w=sqrt1(mul(add(I,neg(x2)),add(I,scale(x2,-9))))
z=scale(add(add(I,scale(x2,-3)),neg(w)),Q(1,2))
h=scale(add(add(scale(I,5),scale(x2,-9)),scale(w,3)),Q(1,8))
R4=mul(R,inv(h));la=scale(mul(power(x,3),inv(power(R,2))),16)
y=scale(add(I,neg(sqrt1(add(I,neg(la))))),Q(1,8))
mu=mul(mul(mul(x,add(I,x)),add(I,scale(x,-3))),inv(power(add(I,neg(x)),2)))
uC,bC=rec(10,9,3);uE,bE=rec(12,32,4);uA,bA=rec(7,-8,2)
F=mul(R,compose(uC,x2));U2=mul(R,compose(bC,x2));U4=mul(R4,compose(bC,power(z,2)));V=compose(bE,y)
tA=mul(x2,inv(add(I,neg(x2))));RA=mul(R,inv(add(I,neg(x2))));UA=mul(RA,compose(bA,tA))
J2=mul(mu,W(F,U2));JC=mul(mu,W(F,U4));JE=mul(mu,W(F,V));JA=mul(mu,W(F,UA))
# derivatives at last stored degree need one additional input coefficient, so check <N.
assert F==compose(uE,y)
assert F==mul(RA,compose(uA,tA))
assert JE[:N]==scale(compose(integral(uE),y),3)[:N]
assert JC[:N]==scale(compose(integral(uC),power(z,2)),4)[:N]
assert JA[:N]==scale(compose(integral(uA),tA),2)[:N]
for a,k in [(JE,3),(JC,4),(JA,2)]:
 for n in range(N):
  assert (a[n]*D[n//k]).denominator==1
  assert (a[n]*n).denominator==1
for n in range(N):assert (UA[n]*D[n//2]**2).denominator==1
D0=add(U4,neg(U2));BE=mul(mu,W(V,D0));BC=neg(mul(mu,W(U4,D0)))
for a in [BE,BC]:
 for n in range(N):assert (a[n]*D[n//2]**2*D[n//5]).denominator==1

# Symbolic exact operator A pullback and Abel integrating factor.
xx=s.symbols('x');T=s.symbols('T');tt=xx**2/(1-xx**2);gg=(1-xx)**3*(1+3*xx)/(1-xx**2)**2
P=T*(1-7*T-8*T*T);aa=s.diff(gg,xx)/(2*gg)
pd=(s.diff(P,T)/P).subs(T,tt)*s.diff(tt,xx)-s.diff(tt,xx,2)/s.diff(tt,xx)
p0=(3*xx**3-9*xx*xx-3*xx+1)/(xx*(xx-1)*(xx+1)*(3*xx-1));q0=36*xx*(xx+1)/((xx-1)**2*(3*xx-1)*(3*xx+1)**2)
assert s.factor(pd-2*aa-p0)==0
assert s.factor(((-8*T-2)/P).subs(T,tt)*s.diff(tt,xx)**2-s.diff(aa,xx)+aa*aa-pd*aa-q0)==0
mus=xx*(1+xx)*(1-3*xx)/(1-xx)**2
assert s.factor(s.diff(mus,xx)-p0*mus)==0
assert s.factor(s.diff(tt,xx)**2/P.subs(T,tt)/(1-xx**2)-4/((1-xx**2)**2*(1-9*xx**2)))==0

# General tower determinant in q, exact kappa=2/5 (clear only fixed 5^r).
def chi(m,k):
 if k==3:return 0 if m%3==0 else (1 if m%3==1 else -1)
 return 0 if m%2==0 else (1 if m%4==1 else -1)
def lambert(k,f):
 a=zero()
 for m in range(1,N//f+1):
  for z in range(1,N//(f*m)+1):a[f*m*z]+=Q(chi(m,k)*((-1)**(z-1)),m*m)
 return a
def Dq(a,k):return [z*(n**k) for n,z in enumerate(a)]
def detseries(M):
 ans=zero();r=len(M)
 for p in permutations(range(r)):
  sg=(-1)**sum(p[i]>p[j] for i in range(r) for j in range(i+1,r))
  a=one()
  for i in range(r):a=mul(a,M[i][p[i]])
  ans=add(ans,scale(a,sg))
 return ans
Fq=one()
for n in range(1,N//3+1):Fq[3*n]=4*sum(chi(d,4) for d in range(1,n+1) if n%d==0)
tower=[]
for r in [2,3,4]:
 hs=[add(lambert(4,3*2**j),scale(lambert(3,4*2**j),Q(-2,5))) for j in range(r)]
 val=mul(power(Fq,-r*(r-2)),detseries([[Dq(h,i) for h in hs] for i in range(r)]))
 order=3*(2**r-1)
 for n in range(N+1):
  assert (val[n]*5**r*D[n//3]**2*D[n//9]).denominator==1
  if n>=order:
   d=n-order
   assert (val[n]*5**r*D[d//3+1]**2*D[d//9+1]).denominator==1
 lead=prod(3*(2**j-2**i) for i in range(r) for j in range(i+1,r))
 assert all(z==0 for z in val[:order]) and val[order]==lead
 tower.append({'r':r,'checked_through':N,'order':order,'leading_coefficient':lead,'denominator_profile':[3,3,9],'fixed_clearer':5**r,'shifted_profile_checked':True})
res={'exact_operator_and_mu':True,'checked_x_through':N-1,'JE':first(JE),'JC4':first(JC),'JA':first(JA),'bilinear_BE':first(BE),'bilinear_Bkappa':first(BC),'tower':tower}
print(json.dumps(res,ensure_ascii=False,indent=2))
