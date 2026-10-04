from pathlib import Path
from fractions import Fraction as Q
from math import gcd,lcm,comb
import json
N=60
Z=[Q(0)]*(N+1); ONE=Z[:];ONE[0]=Q(1)
X=Z[:];X[1]=Q(1)
def add(a,b):return [x+y for x,y in zip(a,b)]
def scale(a,c):return [x*c for x in a]
def mul(a,b):
 c=Z[:]
 for i,v in enumerate(a):
  if v:
   for j,w in enumerate(b[:N+1-i]):
    if w:c[i+j]+=v*w
 return c
def inv(a):
 b=Z[:];b[0]=Q(1)/a[0]
 for n in range(1,N+1):b[n]=-sum(a[k]*b[n-k] for k in range(1,n+1))/a[0]
 return b
def pw(a,k):
 if k<0:return pw(inv(a),-k)
 b=ONE[:]
 while k:
  if k%2:b=mul(b,a)
  a=mul(a,a);k//=2
 return b
def sqrt(a):
 assert a[0]==1
 b=ONE[:]
 for n in range(1,N+1):b[n]=(a[n]-sum(b[k]*b[n-k] for k in range(1,n)))/2
 return b
def shift(a,n):return Z[:n]+a[:N+1-n]
def subst(a,b):
 c=Z[:];d=ONE[:]
 for v in a:
  if v:c=add(c,scale(d,v))
  d=mul(d,b)
 return c
def dil(a,k):
 b=Z[:]
 for i in range((N//k)+1):b[i*k]=a[i]
 return b
def eta(exps):
 a=ONE[:]
 for d,r in exps.items():
  for k in range(d,N+1,d):
   v=ONE[:];v[k]=Q(-1);a=mul(a,pw(v,r))
 sh=sum(d*r for d,r in exps.items())//24
 return shift(a,sh)
def chi(n,D):
 if D==3:return 0 if n%3==0 else (1 if n%3==1 else -1)
 return 0 if n%2==0 else (1 if n%4==1 else -1)
def g(D):
 a=Z[:]
 for n in range(1,N+1):
  for k in range(1,N//n+1):a[n*k]+=Q(chi(n,D)*((-1)**(k-1)),n*n)
 return a
def recur(A,B,L):
 u=[Q(1),Q(L)];v=[Q(0),Q(1)]
 for n in range(1,N):
  u.append(((A*n*(n+1)+L)*u[-1]-B*n*n*u[-2])/(n+1)**2)
  v.append(((A*n*(n+1)+L)*v[-1]-B*n*n*v[-2])/(n+1)**2)
 return u,v
c,bc=recur(10,9,3);e,be=recur(12,32,4)
tc=eta({1:4,6:8,2:-8,3:-4});te=eta({1:4,4:2,8:4,2:-10})
assert subst(bc,tc)==mul(subst(c,tc),g(3))
assert subst(be,te)==mul(subst(e,te),g(4))
D=mul(pw(add(ONE,scale(X,-1)),3),add(ONE,scale(X,3)));R=sqrt(D)
la=scale(mul(pw(X,3),inv(D)),16)
S=sqrt(add(ONE,scale(la,-1)));y=scale(add(ONE,scale(S,-1)),Q(1,8))
U=mul(R,dil(bc,2));V=subst(be,y);F=mul(R,dil(c,2))
assert F==subst(e,y)
assert all(v.denominator==1 for v in R+y)
for n in range(N+1):
 assert (U[n]*lcm(*range(1,n//2+1))**2).denominator==1
 assert (V[n]*lcm(*range(1,n//3+1))**2).denominator==1
# x(q) = q sqrt(tC(q²)/q²); cut 2 at end for missing coefficients
xq=shift(sqrt((dil(tc,2)[2:]+Z[:2])),1)
assert subst(y,xq)[:N-2]==dil(te,3)[:N-2]
assert mul(subst(R,xq),subst(c,dil(tc,2)))[:N-2]==subst(e,dil(te,3))[:N-2]
# full constant binomial coefficient identities also tested
for n in range(25):assert c[n]==sum(comb(n,k)**2*comb(2*k,k) for k in range(n+1))
res={'N':N,'all_checks':True,'C':list(map(str,c[:12])),'BC':list(map(str,bc[:12])),'E':list(map(str,e[:12])),'BE':list(map(str,be[:12])),'tC_q':list(map(str,tc[:13])),'tE_q':list(map(str,te[:13])),'R_x':list(map(str,R[:13])),'y_x':list(map(str,y[:13])),'U_x':list(map(str,U[:13])),'V_x':list(map(str,V[:13])),'F_x':list(map(str,F[:13])),'x_q':list(map(str,xq[:13]))}
print(json.dumps(res,indent=2))
open(str(Path(__file__).resolve().parent / 'EXACT_CHECKS.json'),'w').write(json.dumps(res,indent=2)+'\n')
