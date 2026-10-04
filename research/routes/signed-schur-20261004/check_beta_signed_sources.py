#!/usr/bin/env python3
"""Small exact checks for the shifted Rodrigues and signed period identities."""
from pathlib import Path
from math import comb,prod
import json,sympy as s
x,t=s.symbols('x t'); rt=s.sqrt(3)
records=[]
for A in (1,2,12):
 for m in (0,1,3,5):
  c=s.Integer(comb(2*m+A-1,m))
  total=0
  for l in range(m+1):
   B=comb(2*m+A-1,m-l)-(comb(2*m+A-1,m-l-1) if m-l-1>=0 else 0)
   P=s.Poly(s.jacobi(l,0,A-1,2*x-1),x)
   assert all(z.q==1 for z in P.all_coeffs())
   coeff=s.Rational((2*l+A)*s.factorial(m)*s.factorial(m+A-1),s.factorial(m-l)*s.factorial(m+A+l))
   integral=(2*l+A)*s.integrate(x**(m+A-1)*P.as_expr(),(x,0,1))
   assert coeff==integral==s.Rational(B,c)
   total+=B*P.as_expr()
  assert s.expand(total-c*x**m)==0
  records.append({'A':A,'m':m,'single_binomial_expansion':True})
 n,d=4,4
 H=s.Matrix(n,n,lambda i,j:s.Rational(1,i+j+A))
 L=comb(2*n+A-1,n)*prod((2*n+A+2*j-2)*(2*n+A+2*j-1) for j in range(1,d))
 Bdiag=s.diag(*[L if j>=n-d else 1 for j in range(n)])
 for a in range(d+1):
  Sa=H.inv()*s.Matrix(n,n,lambda i,j:s.Rational(1,i+j+a+A))
  assert all(z.q==1 for z in Sa*Bdiag)
  for j in range(n):
   if j+a<n:
    assert Sa[:,j]==s.eye(n)[:,j+a]
source=[]
for ti in (rt,-rt):
 Q=s.Poly(1-ti*t+t*t,t,extension=rt)
 f=s.Poly(t**11*(1-t)**2,t,extension=rt)
 quotient,rem=s.div(f,Q)
 assert rem.as_expr()==ti-2
 for co in quotient.all_coeffs():
  co=s.expand(co); a0=co.coeff(rt,0); b0=co.coeff(rt,1)
  assert s.expand(co-a0-b0*rt)==0 and a0.is_Integer and b0.is_Integer
 assert s.expand(Q.as_expr()*quotient.as_expr()+ti-2-f.as_expr())==0
 assert s.simplify((2-ti)*(2+ti))==1
 source.append({'ti':str(ti),'negative_period_remainder':str(rem.as_expr()),'quotient_degree':quotient.degree(),'lambda_denominator_is_unit':True})
out={'status':'PASS','scope':'Shifted Rodrigues/column identity and N12 Beta signed period remainder only; no high-order determinant or successful budget claimed','expansion_checks':records,'tail_column_checks':15,'N12_sources':source}
Path(__file__).with_name('beta_signed_source_checks.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(out,ensure_ascii=False))
