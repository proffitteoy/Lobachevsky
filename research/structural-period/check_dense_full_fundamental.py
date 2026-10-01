"""Exact full fundamental-column checks; requires the adjacent reviewed transfer script."""
import check_dense_five_state_transfer as d
import sympy as s
from math import comb,factorial

def cstate(n,z):
 t=s.symbols('t');a=[(-1)**k*comb(4*n,k)*comb(n+k,n)**2*comb(5*n-k,n)**2 for k in range(4*n+1)]
 den=s.Poly(s.prod(t+k for k in range(4*n+1)),t);num=s.Poly(s.Rational(factorial(4*n),factorial(n)**4)*s.prod(t-k for k in range(1,n+1))**2*s.prod(t+4*n+k for k in range(1,n+1))**2,t)
 li=[z/(1-z),z/(1-z)**2,z*(1+z)/(1-z)**3,z*(1+4*z+z*z)/(1-z)**4];C=[]
 for j in range(5):
  aa=[(2*n-k)**j*a[k] for k in range(4*n+1)]
  tail=-sum(aa[k]*z**(-k)*sum(z**r/s.Integer(r) for r in range(1,k+1)) for k in range(4*n+1))
  poly=s.div(num*s.Poly((t+2*n)**j,t),den)[0]
  tail+=sum(poly.nth(k)*li[k] for k in range(4));C.append(z**(2*n)*tail)
 return s.Matrix(C)
def Y(n,z):
 delta=z-1/z;S=s.diag(1,1/delta,1,1/delta,1);Sb=s.diag(1,-1/delta,1,-1/delta,1)
 Q,B=d.actual_states(n,z);Qb,Bb=d.actual_states(n,1/z);C=cstate(n,z);Cb=cstate(n,1/z)
 return s.Matrix.hstack(S*Q,(S*C+Sb*Cb)/2,(S*C-Sb*Cb)/delta,(S*B+Sb*Bb)/2,(S*B-Sb*Bb)/delta)
if __name__=='__main__':
 for n in range(5):
  z=s.Rational(2);y=Y(n,z);V=2-z-1/z;W=s.Rational(factorial(6*n+1),factorial(n)**2*factorial(4*n))
  assert y.det()==W**4/(V**4*(4-V)**2)
  print('funddet',n,'PASS')
