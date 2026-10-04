from fractions import Fraction as F
from math import comb
from pathlib import Path
import json
import sympy as s
x=s.symbols('x'); cases=[]
for n,A in [(2,1),(3,1),(2,7),(3,7)]:
 H=lambda h:s.Matrix(n,n,lambda i,j:s.Rational(1,i+j+A+h))
 S1=H(0).inv()*H(1);S2=H(0).inv()*H(2)
 polys=[]
 for j in range(n):
  pp=s.Poly(s.jacobi(j,0,A-1,2*x-1),x);polys.append(pp.as_expr()/pp.LC())
 P=s.Matrix(n,n,lambda i,j:s.expand(polys[j]).coeff(x,i))
 J=P.inv()*S1*P; Y=P.inv()*S2*P
 tau=s.Rational(n*n*(n+A-1)**2,(2*n+A-1)**2*(2*n+A-2)*(2*n+A))
 E=s.zeros(n);E[n-1,n-1]=1
 assert Y-J*J==tau*E
 JJ=s.kronecker_product(J,J)
 RR=tau*(s.kronecker_product(E,J*J)+s.kronecker_product(J*J,E))+tau*tau*s.kronecker_product(E,E)
 assert s.kronecker_product(Y,Y)-JJ*JJ==RR
 assert RR.rank()==2*n-1
 assert 0<tau<=s.Rational(1,12)
 # Commuting symbol product, without multiplying the noncommuting full K.
 z=s.symbols('z'); QQp=s.eye(n*n)-z*JJ+JJ*JJ;QQm=s.eye(n*n)+z*JJ+JJ*JJ
 product=(QQp*QQm).applyfunc(lambda v:s.expand(v).subs(z*z,3))
 assert product==s.eye(n*n)-JJ*JJ+JJ**4
 cases.append({'n':n,'A':A,'tau':str(tau),'rank_R':RR.rank()})
c=F(0)
for k in range(1,13):
 term=sum(((-1)**j*comb(k,j)*F(comb(4*k+4*j,2*k+2*j),4**(2*k+2*j))**2 for j in range(k+1)),F(0))
 assert term>0
 c+=term/k
 if k==1:assert c==F(1079,16384)
tail=F(1,4**13*13)*F(4,3)
result={'pass':True,'cases':cases,'c_lower':str(c),'c_upper':str(c+tail),'tail':str(tail),'decimal_display':[float(c),float(c+tail)],'scope':'small exact projection identities and rational integral enclosure; the all-n determinant and trace-norm estimates are proved analytically'}
Path(__file__).with_name('CONJUGATE_ARCH_EXACT_CHECKS.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
