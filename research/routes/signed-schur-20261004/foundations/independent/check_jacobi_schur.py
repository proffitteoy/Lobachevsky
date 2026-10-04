#!/usr/bin/env python3
"""Independent exact checks of finite Jacobi identities and two reference Schur bounds."""
import sympy as s
import json
from pathlib import Path
X,Y,t,z=s.symbols('X Y t z'); h=6;alpha=s.Rational(1,h);beta=alpha/2

def hv(m,b):return s.rf(m+1,b)/((2*m+b+beta)*s.rf(m+beta,b))
def vv(m,b):return sum(s.binomial(m+beta-1,i)*2**i*s.binomial(m+b,m-i)for i in range(m+1))
def filt(m,b):return s.jacobi(m,b,beta-1,2*t-1)/vv(m,b)
def angular(j):
 if not j:return s.Integer(1)
 w=s.symbols('w')
 # use exact Rational, not a floating power of 2
 q=s.Poly(s.Rational(1,2**(2*j-1))*s.chebyshevt(j,2*w-1),w)
 return s.expand(sum(c*(X-Y)**(2*power[0])*(1-X*Y)**(2*j-2*power[0]) for power,c in q.terms()))
def mom(poly):
 return sum(c/s.Integer((1+h*i)*(1+h*j))for (i,j),c in s.Poly(s.expand(poly),X,Y).terms())
def gram(ps):return s.Matrix([[mom(p*q)for q in ps]for p in ps])
norms=[]
for m,b in [(0,0),(2,0),(0,4),(2,4)]:
 P=s.Poly(s.expand((1-t)**b*s.jacobi(m,b,beta-1,2*t-1)**2),t)
 actual=sum(c/(i[0]+beta)for i,c in P.terms())
 assert s.factor(actual-hv(m,b))==0
 assert s.factor(s.jacobi(m,beta-1,b,3)-vv(m,b))==0
 norms.append({'m':m,'b':b,'h':str(hv(m,b)),'V':str(vv(m,b))})
rows=[]
for k in (1,2):
 boundary=[s.Integer(1)]+[X**(2*j)for j in range(1,k+1)]+[Y**(2*j)for j in range(1,k+1)]
 interior=[(X*Y+1)*X**i*Y**j for i in range(2*k)for j in range(2*k)if(i+j)%2==0]
 G=gram(boundary+interior);q=2*k+1
 S=G[:q,:q]-G[:q,q:]*G[q:,q:].inv()*G[q:,:q]
 actual=s.factor(S.det())
 def fk(K):return s.prod(hv(2*(K-j),4*j)/vv(2*(K-j),4*j)**2 for j in range(K+1))
 bound=alpha**q*s.Rational(1,2**(4*k*k-2*k+2))*fk(k)*fk(k-1)
 assert 0<actual<=bound
 trial=[s.expand(angular(j)*filt(2*(k-j),4*j).subs(t,X*Y))for j in range(k+1)]
 trial += [s.expand((X*X-Y*Y)*angular(j)*filt(2*(k-1-j),4*j).subs(t,X*Y))for j in range(k)]
 exps=[0]+[2*j for j in range(1,k+1)]+[-2*j for j in range(1,k+1)]
 R=s.Matrix([[s.expand(p.subs(Y,-1/X)).coeff(X,e)for p in trial]for e in exps])
 assert abs(R.det())==2**k
 for p in trial:
  pp=s.Poly(p,X,Y);assert all(i<=2*k and j<=2*k and(i+j)%2==0 for(i,j),c in pp.terms())
 rows.append({'k':k,'reference_h':h,'dimension':len(boundary+interior),'boundary_det':str(R.det()),'det_S':str(actual),'rational_bound':str(bound),'status':'PASS'})
D=1+2*z+2*z*z;a=(1-2*z*z)/D
expr=(1-a)**2*s.diff(s.log(z*(1+z)/(1+2*z)),z)
assert s.factor(expr-(4/(1+z)-4/D))==0
# Algebraic constants needed for the exact endpoint simplification.
assert s.simplify((1+1/s.sqrt(2))**4-(3+2*s.sqrt(2))**2/4)==0
out={'status':'PASS','scope':'Four Jacobi identities and two exact rho=1 reference Schur checks; no period relation or asymptotic scan','jacobi_norms':norms,'schur_checks':rows,'saddle_integrand_identity':True,'exact_constant':'8*log(2)+2*pi'}
path=Path(__file__).with_name('jacobi_schur_checks.json');path.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
