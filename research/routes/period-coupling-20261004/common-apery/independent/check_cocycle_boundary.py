#!/usr/bin/env python3
"""Exact cyclotomic boundary constants, independently derived by reflection."""
from math import lcm
from pathlib import Path
import sympy as s,json
z=s.symbols('z')
def chi(k,D):
 k%=D
 if D==3:return {0:0,1:1,2:-1}[k]
 return {0:0,1:1,2:0,3:-1}[k]
def boundary(a,c,D):
 m=lcm(c,D);f=s.Poly(s.cyclotomic_poly(m,z),z,domain=s.QQ);v=s.Poly(0,z,domain=s.QQ)
 for k in range(1,m):
  ck=chi(k,D)
  if not ck:continue
  w=(a*k*(m//c))%m
  # 1/4 * csc^2(pi*k/m) * chi(k)*(z^w-1)/(z^w+1)
  num=s.Poly(-ck*z**k*(z**w-1),z,domain=s.QQ)
  den=s.Poly((z**k-1)**2*(z**w+1),z,domain=s.QQ)
  v=(v+num*s.invert(den,f)).rem(f)
 return m,f,(v/s.Rational(m*m)).as_expr()
rows=[]
for lab,a,c,D,target in [('C0',2,5,3,s.Rational(4,45)*(2*z**5+1)),('E0',3,5,4,-s.Rational(3,20)*z**5),('Ci',5,12,3,s.Rational(1,9)*(2*z**4+1)),('Ei',5,8,4,-s.Rational(1,8)*z**2)]:
 m,f,v=boundary(a,c,D);assert s.Poly(v-target,z,domain=s.QQ).rem(f).is_zero
 rows.append({'label':lab,'cyclotomic_order':m,'reduced_g_minus_halfL_over_pi_squared':str(v),'target_verified':str(target)})
# C/E affine polynomials from values at tau=0 and i-infinity.
tau,L,G,rho=s.symbols('tau L G rho');ii=s.I;rt=s.sqrt(3)
Pc=(12*tau+3)*L+s.Rational(4,9)*ii*rt*s.pi**2*(6*tau+1)
Pe=(12*tau+2)*G-3*ii*s.pi**2*(tau+s.Rational(1,4))
expected=(24*tau+5)*G+ii*s.pi**2*(-3*tau-s.Rational(3,4)+s.Rational(4,3)*rho*(6*tau+1))
assert s.simplify((Pe+rho*rt*Pc-expected).subs(L,G/(rho*rt)))==0
R=Path(__file__).resolve().parent;out={'status':'PASS','scope':'Four exact root-of-unity boundary identities and affine cocycle algebra; use of modular Eichler transformation reviewed separately','rows':rows,'residual_jG_verified':True};(R/'cocycle-boundary-results.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
