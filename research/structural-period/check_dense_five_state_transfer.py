"""Exact rational checks of the explicit contiguous five-state transfer."""
import sympy as s
from math import comb, factorial

def companion(a,b,z):
 t=s.symbols('t'); C=s.Poly(s.expand(z*t*s.prod(t+1-v for v in b)-s.prod(t-v for v in a)),t)
 J=s.zeros(5)
 for j in range(4):J[j,j+1]=1
 for j in range(5):J[4,j]=-C.nth(j)/C.nth(5)
 return J

def raw_transfer(n,z):
 a=[-4*n]*3+[n+1]*2;b=[-5*n]*2+[1]*2;T=s.eye(5)
 for k in range(3):
  for _ in range(4):
   a[k]-=1;alpha=a[k];L=(alpha*s.eye(5)-companion(a,b,z))/alpha;T=L.inv()*T
 for k in range(3,5):
  alpha=a[k];L=(alpha*s.eye(5)-companion(a,b,z))/alpha;T=L*T;a[k]+=1
 for k in range(2):
  for _ in range(5):
   alpha=b[k]-1;L=(alpha*s.eye(5)-companion(a,b,z))/alpha;T=L*T;b[k]-=1
 return s.Rational(comb(5*n+5,n+1),comb(5*n,n))**2*T

def shift(n):return s.Matrix(5,5,lambda i,j:comb(i,j)*(2*n)**(i-j) if j<=i else 0)
def transfer(n,z):return z**2*shift(n+1)*raw_transfer(n,z)*shift(n).inv()

def actual_states(n,z):
 t=s.symbols('t');a=[(-1)**k*comb(4*n,k)*comb(n+k,n)**2*comb(5*n-k,n)**2 for k in range(4*n+1)]
 den=s.Poly(s.prod(t+k for k in range(4*n+1)),t)
 num=s.Poly(s.Rational(factorial(4*n),factorial(n)**4)*s.prod(t-k for k in range(1,n+1))**2*s.prod(t+4*n+k for k in range(1,n+1))**2,t)
 Q=[];B=[];li=[z/(1-z),z/(1-z)**2,z*(1+z)/(1-z)**3]
 for j in range(5):
  residues=[(2*n-k)**j*a[k] for k in range(4*n+1)]
  q=sum(residues[k]*z**(-k) for k in range(4*n+1))
  tail=-sum(residues[k]*z**(-k)*sum(z**r/s.Integer(r)**2 for r in range(1,k+1)) for k in range(4*n+1))
  poly=s.div(num*s.Poly((t+2*n)**j,t),den)[0].diff()
  tail-=sum(poly.nth(d)*li[d] for d in range(3))
  Q.append(z**(2*n)*q);B.append(z**(2*n)*tail)
 return s.Matrix(Q),s.Matrix(B)
if __name__=='__main__':
 for n,z in [(4,s.Rational(2)),(5,s.Rational(-2)),(6,s.Rational(3,2))]:
  T=transfer(n,z)
  d=s.Rational(s.rf(6*n+2,6),(n+1)**2*s.rf(4*n+1,4))**4
  assert T.det()==d
  Q,B=actual_states(n,z);Q1,B1=actual_states(n+1,z)
  assert T*Q==Q1 and T*B==B1
  print('PASS exact full Q and harmonic-plus-polynomial B transfer:',n,z)
 print('PASS determinant factorial-ratio identity in all test cases')
