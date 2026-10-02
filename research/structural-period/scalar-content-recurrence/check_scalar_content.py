#!/usr/bin/env python3
"""Exact checks for scalar Casoratian/content reduction; not an asymptotic proof."""
from fractions import Fraction as F
from math import comb, gcd, lcm
from functools import lru_cache
from pathlib import Path
import json
import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form

x,z=sp.symbols('x z')

def primes_upto(t):
 return list(sp.primerange(2,t+1))

def strip_small(a,t):
 a=abs(int(a))
 for p in primes_upto(t):
  while a and a%p==0:a//=p
 return a

def matmul(a,b):
 return [[sum(a[i][k]*b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]
def matvec(a,b):return [sum(a[i][j]*b[j] for j in range(len(b))) for i in range(len(a))]
def det2(a):return a[0][0]*a[1][1]-a[0][1]*a[1][0]
def coeff(n,L):
 a=2*(n+1)*(n+L+1)*(2*n+L)
 b=(2*n+L+1)*(2*n+L)*(2*n+L+2)
 c=(2*n+L+1)*L*L
 d=2*n*(n+L)*(2*n+L+2)
 return a,b,c,d

def nmat(n,L):
 a,b,c,d=coeff(n,L)
 return [[F(3*b+c,a),-F(d,a)],[F(1),F(0)]]
def lmat(n,L):
 N=nmat(n,L)
 return [[((n+1)*N[0][0]-(n+L+1))/(2*n+L+2),(n+1)*N[0][1]/(2*n+L+2)],
         [F(n,2*n+L),-F(n+L,2*n+L)]]
def diagmat(m):
 D=lmat(3*m+3,m)
 for j in [2,1,0]:D=matmul(D,nmat(3*m+j,m))
 return D

def mellin(n,L,s):
 v,d=F(1),F(0)
 for j in range(1,n+1):v,d=v*(j-s),d*(j-s)-v
 for j in range(n+1):
  t=L+s+j;v,d=v/t,d/t-v/(t*t)
 return v,d

class Field:
 def __init__(self,M):
  self.M=M; self.h=M//2
  phi=sp.cyclotomic_poly(M,z)
  pol=sp.Poly(sp.resultant(phi,z*z-x*z+1,z),x).sqf_part().monic()
  self.r=pol.degree(); self.red=[int(pol.nth(i)) for i in range(self.r)]
  self.zero=(F(0),)*self.r; self.one=(F(1),)+(F(0),)*(self.r-1)
  self.theta=self.reduce([0,1]);self.I=[a for a in range(1,M//2) if gcd(a,M)==1]
  assert len(self.I)==self.r
  self.sines=[self.zero,self.one]
  for k in range(1,M):self.sines.append(self.sub(self.mul(self.theta,self.sines[-1]),self.sines[-2]))
  assert self.sines[M]==self.zero
 def reduce(self,a):
  a=list(map(F,a))+[F(0)]*max(0,self.r-len(a))
  for j in range(len(a)-1,self.r-1,-1):
   c=a[j]
   for k in range(self.r):a[j-self.r+k]-=c*self.red[k]
  return tuple(a[:self.r])
 def add(self,a,b):return tuple(v+w for v,w in zip(a,b))
 def sub(self,a,b):return tuple(v-w for v,w in zip(a,b))
 def scale(self,a,b):return tuple(v*b for v in a)
 def mul(self,a,b):
  v=[F(0)]*(2*self.r-1)
  for j,t in enumerate(a):
   for k,u in enumerate(b):v[j+k]+=t*u
  return self.reduce(v)
 def U(self,k,q):
  ans=self.zero
  for a,c in zip(self.I,q):ans=self.add(ans,self.scale(self.sines[(a*k)%self.M],c))
  return ans
 @lru_cache(None)
 def actual(self,n,L,q):
  partial=[self.zero]
  for k in range(1,self.h*(L+n)+self.r+1):partial.append(self.add(partial[-1],self.scale(self.U(k,q),F(1,k*k))))
  A=0;B=self.zero
  for j in range(n+1):
   w=comb(n,j)*comb(n+L+j,n);A+=w;B=self.add(B,self.scale(partial[self.h*(L+j)+self.r],w))
  return A,B
 def force(self,n,L,q):
  a,b,_,_=coeff(n,L);g=self.zero
  for v in range(1,self.h+1):
   _,vp=mellin(n,L,F(self.r+v,self.h))
   g=self.add(g,self.scale(self.U(self.r+v,q),-F(2*b,a*self.h*self.h)*((-1)**L)*vp))
  return g
 def fieldmatvec(self,A,v):
  return [sum_vectors(self,[self.scale(t,c) for c,t in zip(row,v)]) for row in A]
 def diagforce(self,m,q):
  f=[self.zero,self.zero]
  for j in range(3):
   f=self.fieldmatvec(nmat(3*m+j,m),f)
   f[0]=self.add(f[0],self.force(3*m+j,m,q))
  f=self.fieldmatvec(lmat(3*m+3,m),f)
  f[0]=self.add(f[0],self.scale(self.force(3*m+3,m,q),F(3*m+4,7*m+8)))
  return f
 def multiplication(self,a):
  cols=[]
  for j in range(self.r):cols.append(self.mul(a,tuple(F(i==j) for i in range(self.r))))
  return sp.Matrix(self.r,self.r,lambda i,j:int(cols[j][i]))
 def ideal(self,D,a):
  assert all(v.denominator==1 for v in a)
  return hermite_normal_form((sp.eye(self.r)*int(D)).row_join(self.multiplication(a)))
 def den_norm(self,a,A=1):
  d=lcm(*(v.denominator for v in a));E=self.scale(a,d);D=d*A
  return int(D)**self.r//abs(int(self.ideal(D,E).det()))

def sum_vectors(C,items):
 ans=C.zero
 for v in items:ans=C.add(ans,v)
 return ans

def symbolic_det_check():
 n,L,m=sp.symbols('n L m')
 a=2*(n+1)*(n+L+1)*(2*n+L);b=(2*n+L+1)*(2*n+L)*(2*n+L+2)
 c=(2*n+L+1)*L*L;d=2*n*(n+L)*(2*n+L+2)
 N=sp.Matrix([[(3*b+c)/a,-d/a],[1,0]])
 C=sp.Matrix([[((n+1)*N[0,0]-(n+L+1))/(2*n+L+2),(n+1)*N[0,1]/(2*n+L+2)],[n/(2*n+L),-(n+L)/(2*n+L)]])
 D=C.subs({n:3*m+3,L:m})
 for j in [2,1,0]:D=D*N.subs({n:3*m+j,L:m})
 D=D.applyfunc(sp.factor)
 assert sp.factor(D.det()+m/(m+1))==0
 common=21*(m+1)*(2*m+1)*(3*m+1)*(3*m+2)*(4*m+1)*(4*m+3)
 for e in D:assert sp.denom(sp.cancel(e*common))==1
 return {'D_entries':[[str(e) for e in D.row(i)] for i in range(2)],'determinant':'-m/(m+1)','common_denominator':str(common)}

counts={'symbolic_diagonal_block':1,'normalizer_primitive_support':0,'actual_forced_transfer':0,'actual_casoratian_recurrence':0,'all_branch_large_prime_ideal_equality':0,'denominator_difference_support':0,'telescoping_sum':0}
symbolic=symbolic_det_check()
for m in range(1,101):
 A=sum(comb(3*m,j)*comb(4*m+j,3*m) for j in range(3*m+1))
 X=sum(comb(3*m-1,j)*comb(4*m-1+j,3*m-1) for j in range(3*m))
 assert strip_small(gcd(A,X),max(7,4*m-1))==1
 counts['normalizer_primitive_support']+=1
rows=[]
for M in [4,6,8,10,12,14,16,18,20,22,24]:
 C=Field(M)
 qs=[tuple(int(j==0) for j in range(C.r)),tuple((j+1)*(-1)**j for j in range(C.r))]
 if C.r>1:qs.append(tuple(int(j==C.r-1) for j in range(C.r)))
 for q in qs:
  oldH=None;I=None
  for m in range(1,8):
   A,B=C.actual(3*m,m,q);X,Y=C.actual(3*m-1,m,q)
   H=C.sub(C.scale(Y,A),C.scale(B,X));T=4*C.h*m+C.r
   if oldH is not None:
    D=diagmat(m-1);f=C.diagforce(m-1,q)
    assert matvec(D,[oldA,oldX])==[A,X]
    predicted=C.fieldmatvec(D,[oldB,oldY])
    assert [C.add(predicted[i],f[i]) for i in range(2)]==[B,Y]
    counts['actual_forced_transfer']+=1
    K=C.sub(C.scale(f[1],A),C.scale(f[0],X))
    assert H==C.add(C.scale(oldH,-F(m-1,m)),K)
    counts['actual_casoratian_recurrence']+=1
    I=C.add(I,C.scale(K,(-1)**m*m))
   else:I=C.scale(H,-1)
   assert I==C.scale(H,(-1)**m*m);counts['telescoping_sum']+=1
   d=lcm(*(v.denominator for v in B+Y+H))
   assert strip_small(d,T)==1
   bigA=strip_small(A,T)
   HB=C.ideal(bigA,C.scale(B,d));HH=C.ideal(bigA,C.scale(H,d))
   assert HB==HH
   counts['all_branch_large_prime_ideal_equality']+=1
   db=C.den_norm(B,A);dg=C.den_norm(H,A);ratio=F(dg,db)
   assert strip_small(ratio.numerator,T)==strip_small(ratio.denominator,T)==1
   counts['denominator_difference_support']+=1
   if m in [1,7]:rows.append({'M':M,'q':list(q),'m':m,'T':T,'large_normalizer_part':str(bigA),'large_content_norm':str(abs(int(HB.det()))),'denominator_norm_ratio_gamma_over_b':str(ratio),'H_nonzero':H!=C.zero})
   oldA,oldX,oldB,oldY,oldH=A,X,B,Y,H
# Independent explicit inert-prime example, from the same full finite sums.
C=Field(12);q=(1,0);m=7;p=137
A,B=C.actual(21,7,q);X,Y=C.actual(20,7,q)
gamma=C.sub(Y,C.scale(B,F(X,A)))
W=sum(comb(21,j)*comb(28+j,21) for j in range(16,22))
Wp=sum(comb(20,j)*comb(27+j,20) for j in range(16,21))
assert (A%p,X%p,W%(p*p),Wp%(p*p))==(32,14,16851,5864)
assert pow(3,68,p)==p-1
ratio=F(C.den_norm(gamma),C.den_norm(B,A))
assert ratio==F(18769,192825891368302500)
example={'M':12,'q':[1,0],'m':7,'p':137,'P':27,'T':170,'T_prev':164,
         'A_mod_p':A%p,'X_mod_p':X%p,'W_mod_p2':W%(p*p),'W_prev_mod_p2':Wp%(p*p),
         'denominator_norm_ratio':str(ratio),'p_inert':True,'positive_gap_norm_exponent':2}
out={'status':'pass','counts':counts,'symbolic_certificate':symbolic,'sample_rows':rows,'explicit_inert_prime_example':example,'warning':'These finite checks do not prove an asymptotic cancellation bound or the original conjecture. All-branch HNF uses the standard real cyclotomic integral basis Z[zeta+zeta^-1]. No unknown periods are evaluated.'}
Path(__file__).with_name('exact-checks.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':out['status'],'counts':counts},indent=2))
