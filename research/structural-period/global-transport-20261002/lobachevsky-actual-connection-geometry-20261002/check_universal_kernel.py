#!/usr/bin/env python3
from pathlib import Path
from fractions import Fraction as F
from math import factorial
from collections import Counter
import json, hashlib
import sympy as sp
ROOT=Path(__file__).resolve().parent
SRC=(ROOT.parent.parent/'pearson-fixed-system/check_pearson_system_independent.py').read_text()
helper={}
exec(SRC.split('# Meromorphic rational identity in x=-iy')[0],helper)
counts=Counter()
def check(name,p):
    assert p,name
    counts[name]+=1

def dim_data(k,d):
    p,e=helper['PE'](1,k,2*k)
    poly,rem=helper['divide']([0]*d+list(p),e)
    vals={j:helper['value'](rem,-j*j)/helper['value'](helper['deriv'](e),-j*j) for j in range(k+1,2*k+1)}
    return poly,vals

def cfac(k,d):return F(factorial(4*k+1),factorial(k)**12*(k+1)**(2*d))
def acoef(k,d,x):
    poly,bet=dim_data(k,d)
    bern=sum(p*(-1)**(e+1)*F(sp.bernoulli(2*e+1,sp.Rational(x.numerator,x.denominator))) for e,p in enumerate(poly))
    rat=sum(b*sum(F(1,2)*(1/(n+x)**2-1/(n+1-x)**2) for n in range(j)) for j,b in bet.items())
    return (-1)**(d+1)*cfac(k,d)*(bern-rat)
def bcoef(k,d):return (-1)**(d+1)*cfac(k,d)*sum(dim_data(k,d)[1].values())
def source_coeff(k,d,x):
    r=F(1)
    for j in range(1,k+1):r*=F(j*j)-x*x
    r=r**5
    for j in range(k+1,2*k+1):r/=F(j*j)-x*x
    return cfac(k,d)*r

def source_deriv(k,d,x):
    s=source_coeff(k,d,x)
    ld=-2*x*(5*sum(1/(F(j*j)-x*x) for j in range(1,k+1))-sum(1/(F(j*j)-x*x) for j in range(k+1,2*k+1)))
    return (2*d+1)*x**(2*d)*s+x**(2*d+1)*s*ld

for k in range(1,6):
  for d in range(2,8):
    for x in (F(1,3),F(2,5),F(3,7),F(-2,3),F(4,3),F(8,3)):
      check('universal_A_reflection',acoef(k,d,1-x)==-acoef(k,d,x))
      check('universal_G_shift_after_trigamma_recurrence',acoef(k,d,x+1)-acoef(k,d,x)==source_deriv(k,d,x)+bcoef(k,d)/x**2)
    for M in (3,4,5,7):
      c=tuple(0 if r==0 else (r if r<M/2 else (0 if 2*r==M else -(M-r))) for r in range(M))
      got=M**(2*d)*sum(c[r]*acoef(k,d,F(r,M)) for r in range(1,M))
      u0,ux=helper['raw_pair'](M,c,k,2*k,d)
      original=-cfac(k,d)*u0/M**(8*k)
      originalb=-cfac(k,d)*ux/M**(8*k)
      check('actual_a_matches_original_functional',got==original)
      check('actual_b_universal_scale',originalb==M**(2*d+2)*bcoef(k,d))

# Exact source gamma/Pochhammer interpolation and beta-density shift moments.
for d in range(2,7):
  for x in (F(1,3),F(2,5),F(3,7)):
    A=[F(1,2),F(3,4),F(1),F(5,4)]+[1-x]*6+[1+x]*6+[F(1)]*(2*d)
    D=[(1-x)/2,(2-x)/2,(1+x)/2,(2+x)/2]+[F(1)]*12+[F(2)]*(2*d)
    check('density_excess',sum(D)-sum(A)==2*d-F(1,2))
    for k in range(7):
      h=F(1); hl=F(1); corr=F(1)
      for a,b in zip(A,D):
        for n in range(k):h*=F(a+n,b+n);hl*=F(a+n,b+2+n)
        corr*=F((b+k)*(b+k+1),b*(b+1))
      check('source_normalized_density_moment',h==source_coeff(k,d,x)/16**k)
      check('shifted_beta_density_operator',h==hl*corr)

# The asymptotic coefficient in (14), including epsilon and imaginary-axis signs.
d,eta,M,s,q,a=sp.symbols('d eta M s q a',integer=True,positive=True)
# Verify the constant after substituting H_eta' and kappa, without exponent bookkeeping.
kap_const=sp.Symbol('GammaMinusBeta')/(8*sp.pi**5*sp.sqrt(2*sp.pi))
exact=(-1)**d*M**(2*d+1)/s*(-2*sp.pi*a*q)*kap_const
expected=(-1)**(d+1)*M**(2*d+1)*a*q*sp.Symbol('GammaMinusBeta')/(4*sp.pi**4*s*sp.sqrt(2*sp.pi))
check('half_contour_obstruction_constant',sp.simplify(exact-expected)==0)

out={'status':'passed','counts':dict(counts),'total_checks':sum(counts.values()),'input_helper_sha256':hashlib.sha256(SRC.encode()).hexdigest(),'scope':'Exact coefficient identities, original-functional normalization and density-moment checks. Not a numerical monodromy computation or an independent analytic audit.'}
(ROOT/'exact-check-results.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
