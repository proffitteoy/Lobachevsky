"""Exact checks for the zero-start contiguous order; depends on adjacent transfer script."""
import check_dense_five_state_transfer as d
import sympy as s
from math import comb

def raw(n,z):
 a=[-4*n]*3+[n+1]*2;b=[-5*n]*2+[1]*2;T=s.eye(5)
 for k in range(3,5):
  alpha=a[k];T=(alpha*s.eye(5)-d.companion(a,b,z))/alpha*T;a[k]+=1
 for k in range(2):
  for _ in range(5):
   alpha=b[k]-1;T=(alpha*s.eye(5)-d.companion(a,b,z))/alpha*T;b[k]-=1
 for k in range(3):
  for _ in range(4):
   a[k]-=1;alpha=a[k];T=((alpha*s.eye(5)-d.companion(a,b,z))/alpha).inv()*T
 return s.Rational(comb(5*n+5,n+1),comb(5*n,n))**2*T
for n in range(5):
 z=s.Rational(2);T=z*z*d.shift(n+1)*raw(n,z)*d.shift(n).inv();Q,B=d.actual_states(n,z);Q1,B1=d.actual_states(n+1,z)
 assert T.det()==s.Rational(s.rf(6*n+2,6),(n+1)**2*s.rf(4*n+1,4))**4
 assert T*Q==Q1 and T*B==B1
 Z=s.diag(1,-1,1,-1,1);zz=1/z
 reflected=zz**2*d.shift(n+1)*raw(n,zz)*d.shift(n).inv()
 assert reflected==Z*T*Z
 print('PASS zero-start full Q/B, determinant and parity:',n)
 if n==4:assert T==d.transfer(n,z)
print('PASS agrees with reviewed positive-index transfer')
