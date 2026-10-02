#!/usr/bin/env python3
"""Exact all-branch ideal/lattice checks for actual two-row sums in Q(sqrt(3)).
Finite tests audit the formulas; they do not establish a winning subsequence.
Python 3 + SymPy. No period values or remote services are used.
"""
from fractions import Fraction as F
from math import comb,gcd,lcm,factorial
from itertools import product
from pathlib import Path
import json
import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form,smith_normal_form

O=sp.eye(2)
def Q(a=0,b=0): return (F(a),F(b))
def add(x,y):return Q(x[0]+y[0],x[1]+y[1])
def neg(x):return Q(-x[0],-x[1])
def sub(x,y):return add(x,neg(y))
def mul(x,y):return Q(x[0]*y[0]+3*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def scale(x,t):return Q(x[0]*t,x[1]*t)
def conj(x):return Q(x[0],-x[1])
def norm(x):return x[0]*x[0]-3*x[1]*x[1]
def inv(x):return scale(conj(x),1/norm(x))
def div(x,y):return mul(x,inv(y))
def mat(x):return sp.Matrix([[x[0],3*x[1]],[x[1],x[0]]])
def col(x):return sp.Matrix(x)
def pair(x):return Q(x[0],x[1])
def sign(x):
 a,b=x
 if not b:return (a>0)-(a<0)
 if not a:return (b>0)-(b<0)
 if a>0 and b>0:return 1
 if a<0 and b<0:return -1
 c=a*a-3*b*b
 return ((c>0)-(c<0))*(1 if a>0 else -1)
def absq(x):return x if sign(x)>=0 else neg(x)
def hnf(X):
 d=lcm(*(int(v.q) for v in X));return hermite_normal_form((X*d).applyfunc(int))/d
def isum(*Bs):return hnf(sp.Matrix.hstack(*Bs))
def inter(B,C):return hnf(isum(B.inv().T,C.inv().T).inv().T)
def product_ideal(B,C):return hnf(sp.Matrix.hstack(*(mat(pair(B[:,j]))*C for j in range(2))))
def inverse_ideal(B):
 ans=None
 for j in range(2):
  L=mat(pair(B[:,j])).inv()
  ans=L if ans is None else inter(ans,L)
 return hnf(ans)
def ideal(*xs):return hnf(sp.Matrix.hstack(*(mat(x) for x in xs)))
def ni(B):return abs(F(B.det()))
def integral(B):return all(v.q==1 for v in B)
def contains(B,C):return integral(B.inv()*C) # lattice B contains C

def actual(n,L,q):
 us=[Q(0),Q(1)]
 for k in range(1,12):us.append(sub(mul(Q(0,1),us[-1]),us[-2]))
 def U(k):return add(scale(us[k%12],q[0]),scale(us[(5*k)%12],q[1]))
 partial=[Q()]
 for k in range(1,6*(L+n)+3):partial.append(add(partial[-1],scale(U(k),F(1,k*k))))
 A=0;B=Q()
 for j in range(n+1):
  w=comb(n,j)*comb(n+L+j,n);A+=w;B=add(B,scale(partial[6*(L+j)+2],w))
 return A,B

def eps(n,L,q):
 total=F()
 for k in [3,4,5,7,8]:
  s=F(k,6);p=F(1);dp=F();S=F(1,2**n);T=F()
  for j in range(1,n+1):
   p,dp=p*(j-s)/j,(dp*(j-s)-p)/j
   S+=F(2**j,2**n)*abs(p);T+=F(2**j,2**n)*abs(dp)
  beta=F(factorial(n));harm=F()
  for j in range(n+1):beta/=L+s+j;harm+=1/(L+s+j)
  total+=beta*(S*harm+T)
 return F(sum(map(abs,q)),12)*total

def outrow(A,X,B,Y,u,v):return add(scale(u,A),scale(v,X)),add(mul(u,B),mul(v,Y))
def cert(A,X,B,Y,u,v,e,ep,Qnorm):
 z,w=outrow(A,X,B,Y,u,v)
 C=ideal(z,w)
 S0=add(scale(absq(u),e),scale(absq(v),ep))
 S1=add(scale(absq(conj(u)),e),scale(absq(conj(v)),ep))
 Z1=absq(conj(z)); bound1=add(scale(Z1,6*Qnorm),S1)
 return scale(mul(S0,bound1),1/ni(C))
def stringify(x):return [str(t) for t in x]
def dennorm(x):
 d=lcm(*(a.denominator for a in x));return F(d*d)/ni(ideal(Q(d),scale(x,d)))

counts={'actual_cases':0,'full_smith_saturation':0,'intermediate_index_and_projection':0,'primitive_rows':0,'exact_denominator_formula':0,'common_unit_certificate_invariance':0,'triangle_certificate_less_than_one':0}
rows=[]
# Exact signed-kernel identity (8a), independently of all field arithmetic.
x=sp.symbols('x')
for m in range(1,8):
 n=3*m;L=m
 K=sp.diff(x**(n+L)*(1-x)**n,x,n)/factorial(n)
 Kp=sp.diff(x**(n+L-1)*(1-x)**(n-1),x,n-1)/factorial(n-1)
 signed=sp.diff(sp.Rational(7,3)*(1-4*x)*x**(n+L-1)*(1-x)**(n-1),x,n-1)/factorial(n-1)
 assert sp.expand(4*K-3*Kp-signed)==0
counts['exact_signed_kernel_identity']=7
for q in [(1,0),(1,-2),(2,-1),(1,1)]:
 for m in range(1,8):
  A,B=actual(3*m,m,q);X,Y=actual(3*m-1,m,q);H=sub(scale(Y,A),scale(B,X))
  assert H!=Q()
  T=sp.Matrix.vstack(sp.Matrix.hstack(A*O,X*O),sp.Matrix.hstack(mat(B),mat(Y)))
  C=ideal(Q(A),Q(X),B,Y); Cmax=hnf(mat(H)*inverse_ideal(C))
  assert product_ideal(C,Cmax)==hnf(mat(H))
  Lmax=T.inv()*sp.diag(Cmax,Cmax)
  assert integral(Lmax)
  assert abs(F(Lmax.det()))==ni(Cmax)**2/abs(norm(H))
  counts['full_smith_saturation']+=1
  JA=ideal(Q(A),Q(X));JB=ideal(B,Y);K=hnf(mat(H)*inverse_ideal(JB))
  # Full rational-lattice computation is independent of prime splitting/ramification.
  d=lcm(*(a.denominator for a in B+Y));E=d*T
  for n in [2,3,5,7,25,137]:
   I=F(n,d)*O
   L=inter(sp.eye(4),T.inv()*sp.diag(I,I))
   index=abs(F(L.det()))
   index_formula=ni(inter(I,C))/ni(C)*ni(inter(I,Cmax))/ni(Cmax)
   assert index==index_formula
   SN=smith_normal_form(E.applyfunc(int),domain=sp.ZZ)
   assert index==sp.prod(n//gcd(n,abs(int(SN[j,j]))) for j in range(4))
   image=T*L; projected=hnf(image[2:4,:])
   Jformula=inter(inter(JB,I),product_ideal(product_ideal(JB,isum(I,K)),inverse_ideal(JA)))
   assert projected==Jformula
   assert ni(inter(K,I))*ni(projected)==abs(norm(H))*index
   counts['intermediate_index_and_projection']+=1
  e=eps(3*m,m,q);ep=eps(3*m-1,m,q)
  candidates=[(Q(1),Q()),(Q(),Q(1)),(Q(4),Q(-3)),(Q(2,1),Q(1))]
  # Find one primitive maximal-Smith vector in a small finite search, not an asymptotic algorithm.
  found=None
  for a in product([-1,0,1],repeat=4):
   if not any(a):continue
   w=Lmax*sp.Matrix(a);u,v=pair(w[:2,0]),pair(w[2:,0])
   if ideal(u,v)==O:
    z,t=outrow(A,X,B,Y,u,v)
    if z!=Q() and t!=Q():found=(u,v);break
  if found:candidates.append(found)
  for u,v in candidates:
   assert ideal(u,v)==O
   z,w=outrow(A,X,B,Y,u,v)
   assert z!=Q() and w!=Q()
   Cout=ideal(z,w)
   assert contains(C,Cout) and contains(Cout,Cmax)
   assert u==div(sub(mul(Y,z),scale(w,X)),H)
   assert v==div(sub(scale(w,A),mul(B,z)),H)
   assert dennorm(div(w,z))==abs(norm(z))/ni(Cout)
   counts['exact_denominator_formula']+=1;counts['primitive_rows']+=1
   cu=cert(A,X,B,Y,u,v,e,ep,sum(map(abs,q)))
   counts['triangle_certificate_less_than_one']+=int(sign(sub(cu,Q(1)))<0)
   eta=Q(2,1)
   assert cu==cert(A,X,B,Y,mul(eta,u),mul(eta,v),e,ep,sum(map(abs,q)))
   counts['common_unit_certificate_invariance']+=1
   if m in [1,7]:
    rows.append({'q':q,'m':m,'u':stringify(u),'v':stringify(v),'content_norm':str(ni(Cout)),
       'content_relative_to_first_row':str(ni(Cout)/ni(ideal(Q(A),B))),
       'certificate_Qsqrt3':stringify(cu),'certificate_less_than_one':sign(sub(cu,Q(1)))<0,
       'maximal_smith_content':Cout==Cmax})
  counts['actual_cases']+=1
out={'status':'pass','field':'Q(sqrt(3)), O=Z[sqrt(3)]','counts':counts,'samples':rows,
 'warning':'Exact finite implementation checks only. No unknown period was evaluated; no asymptotic gain, primitive-vector height bound, or original conjecture is inferred.'}
Path(__file__).with_name('exact-checks.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':'pass','counts':counts},indent=2))
