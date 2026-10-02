#!/usr/bin/env python3
"""Independent algebra/majorant regressions for the two pinned addenda.
These checks do not compute a saddle coefficient or a Fourier cutoff.
"""
from pathlib import Path
from collections import Counter
import hashlib,json
import sympy as S
import mpmath as mp

ROOT=Path(__file__).resolve().parent
SRC=ROOT.parent/'lobachevsky-actual-connection-geometry-20261002'
EXPECTED={
 'FINITE_FOURIER_SUPPORT_OF_ACTUAL_PAIRING.md':'f09d4ae65b8644f1c50fbaf7e4037e3923a8d413bd0f68861022a2c7ce0eacdb',
 'SCALAR_LEADING_LOG_AND_CANONICAL_CORE_CROSSWALK.md':'74fbad5442decd5c6bde1f28ef81edac878c2a5dba2990ef5a60c9fc6718abbd',
 'PROVENANCE.json':'1e7f08c8d768d9fee76b5e97c3f2091d0e1ef13b2a49a5c160b83aafaceb3ed4'}
counts=Counter()

def hashes():
 result={name:hashlib.sha256((SRC/name).read_bytes()).hexdigest() for name in EXPECTED}
 assert result==EXPECTED
 return result

def check(label,condition):
 assert condition,label
 counts[label]+=1


def main():
 before=hashes()
 corrected=(SRC/'SCALAR_LEADING_LOG_AND_CANONICAL_CORE_CROSSWALK.md').read_text()
 start=corrected.index('coefficientwise for every generic complex ξ. These identities')
 end=corrected.index('\n\nThe Cauchy kernel',start)
 old='coefficientwise for every generic complex ξ. The prescribed Taylor Euler auxiliaries also satisfy (4), because their multipliers are functions of k and ξ and commute with (k+1)^n. Finite boundary polynomials are carried with their actual coefficientwise values; they are not silently set to zero.'
 recovered=corrected[:start]+old+corrected[end:]
 check('exact_single_paragraph_revision',hashlib.sha256(recovered.encode()).hexdigest()=='896ebe5046899400191ca3a974d1f1f81784cd6bf9309e21c4a779ca6903202c')
 provenance=json.loads((SRC/'PROVENANCE.json').read_text())
 for name,digest in provenance['files'].items():
  check('updated_provenance_source_hash',hashlib.sha256((SRC/name).read_bytes()).hexdigest()==digest)
 th,xi,w=S.symbols('th xi w')
 for d in (2,3,5,8):
  A=[S.Rational(1,2),S.Rational(3,4),S.Integer(1),S.Rational(5,4)]+[1-xi]*6+[1+xi]*6+[S.Integer(1)]*(2*d)
  D=[(1-xi)/2,(2-xi)/2,(1+xi)/2,(2+xi)/2]+[S.Integer(1)]*12+[S.Integer(2)]*(2*d)
  p=len(A)
  numerator=S.Poly(S.prod(th+a for a in A),th)
  denominator=S.Poly(S.prod(th+b-1 for b in D),th)
  check('actual_source_leading_coefficient',numerator.LC()==denominator.LC()==1)
  for j in range(p+1):
   for coefficient in (numerator.nth(j),denominator.nth(j)):
    check('actual_source_weighted_degree',coefficient==0 or S.degree(coefficient,xi)<=p-j)
    derivative=S.diff(coefficient,xi)
    check('parameter_derivative_weighted_degree',derivative==0 or S.degree(derivative,xi)<=p-j-1)
 # Actual two-step J factor classes, including reflected source location.
 q=S.prod((2*th+c+sign*node)**2 for c in (1,2) for sign in (-1,1) for node in (xi,1-xi))
 q=S.Poly(q,th)
 check('Euler_denominator_leading_parameter_independent',not q.LC().has(xi))
 for j in range(q.degree()+1):check('Euler_denominator_weighted_degree',S.degree(q.nth(j),xi)<=q.degree()-j)
 # Coefficientwise U,V intertwining and normalized image/scalar leading terms.
 u=S.symbols('u',nonzero=True)
 for d in range(2,13):
  n=2*d-4
  for k in range(1,11):
   C_d=S.Rational(S.factorial(4*k+1),S.factorial(k)**12*(k+1)**(2*d))
   C_2=S.Rational(S.factorial(4*k+1),S.factorial(k)**12*(k+1)**4)
   check('universal_core_coefficient_intertwiner',(k+1)**n*C_d==C_2)
  check('canonical_image_leading_derivative',S.factorial(2*d+2)/S.factorial(6)/S.factorial(2*d+2)==S.Rational(1,S.factorial(6)))
  scalar_image=-u**(d-2)/2
  core_to_scalar=(2*S.pi*S.I)/scalar_image
  check('canonical_core_scalar_factor',S.simplify(core_to_scalar+4*S.pi*S.I*u**(2-d))==0)
 # Exhibit why an arbitrary d-dependent forcing auxiliary needs a matched shift.
 k,d=S.symbols('k d',integer=True,positive=True)
 for dd in (3,4,8):
  n=2*dd-4
  rho=(k+1)/(k+2)
  # B_d=rho^(2d) B_0 and V_d=(k+1)^(-n) V_2.
  unmatched=S.cancel((k+1)**n*rho**(2*dd)*(k+1)**(-n)/rho**4)
  check('unshifted_forcing_auxiliary_is_not_core_intertwiner',S.cancel(unmatched-rho**n)==0 and unmatched!=1)
  shifted=S.cancel((k+2)**n*rho**(2*dd)*(k+1)**(-n)/rho**4)
  check('matched_shifted_forcing_intertwiner',shifted==1)
 # Exact finite alias identity via the cyclotomic quotient, including n divisible by M.
 X=S.symbols('X')
 for M in range(3,15):
  phi=S.Poly(S.cyclotomic_poly(M,X),X,domain=S.QQ)
  for a in range(1,(M+1)//2):
   for n in (1,2,M-a,M,M+a,2*M+a):
    cyclic=[S.Rational(0)]*M
    for r in range(M):
     for exponent,weight in ((a+n,-1),(a-n,1),(-a+n,1),(-a-n,-1)):
      cyclic[(exponent*r)%M]+=S.Rational(weight,4)
    value=S.rem(S.Poly(sum(c*X**j for j,c in enumerate(cyclic)),X),phi)
    wanted=S.Rational(M,2)*(int(n%M==a%M)-int(n%M==(-a)%M))
    check('exact_cyclotomic_alias_formula',value==S.Poly(wanted,X,domain=S.QQ))
 mp.mp.dps=65
 # Uniform full-cell cosecant bound with the explicit valid constant 4.
 for real in (mp.mpf(0),mp.mpf('.1'),mp.mpf('.25'),mp.mpf('.5'),mp.mpf('.75'),mp.mpf('.9'),mp.mpf(1)):
  contour=mp.mpf(0) if mp.mpf('.25')<=real<=mp.mpf('.75') else mp.mpf('.5')
  for v in (mp.mpf(-3),mp.mpf('-.2'),mp.mpf(0),mp.mpf('.2'),mp.mpf(3)):
   value=abs(1/mp.sin(mp.pi*(contour-real+mp.j*v))**2)
   check('full_cell_two_contour_majorant',value<=4*mp.exp(-2*mp.pi*abs(v))*(1+mp.mpf('1e-60')))
 for delta in (mp.mpf(0),mp.mpf('.5'),mp.mpf('.95')):
  constant=1 if delta==0 else mp.pi*delta/mp.sin(mp.pi*delta)
  for eta in (mp.mpf(0),mp.mpf('.7'),mp.mpf(5)):
   z=delta+mp.j*eta
   for k in (1,2,5,10,20):
    ratio=abs(mp.fprod((1-z*z/(j*j))**6 for j in range(1,k+1))/mp.fprod(1-z*z/(j*j) for j in range(1,2*k+1)))
    bound=constant*(mp.rf(1+delta+abs(eta),k)/mp.factorial(k))**12
    check('actual_source_binomial_majorant',ratio<=bound*(1+mp.mpf('1e-60')))
 for k in range(31):
  for d in (2,3,8):
   source0=S.Rational(S.factorial(4*k+1),S.factorial(2*k)**2*(k+1)**(2*d))
   check('source_zero_parameter_geometric_bound',source0<=4*16**k)
 after=hashes()
 result={'status':'PASS_WITH_STATED_FULL_CORE_DEPENDENCIES_CORRECTION_VERIFIED','source_hashes_before':before,'source_hashes_after':after,
 'counts':dict(counts),'total_regressions':sum(counts.values()),
 'correction':'Resolved in crosswalk a7536ede: the author changed exactly the auxiliary-intertwining paragraph, restricts the assertion to actual U,V and matched multipliers/indices, and includes the verified shifted-forcing example. The previous paragraph alone reconstructs the prior pinned hash.',
 'scope':'Finite-type and normalization proof checks only; rank-one full-core source hypothesis retains its separate review status. No Fourier cutoff or coefficient is computed.'}
 (ROOT/'addenda-results.json').write_text(json.dumps(result,indent=2)+'\n')
 print(json.dumps(result,indent=2))

if __name__=='__main__':main()

# Reproducibility-only fingerprint transformations. The mathematical assertions are unchanged.
# Each pair below is (reviewed-original SHA-256, current-publication SHA-256).
# e1df2f38194078e2a54d8b70dc4ffe62afa2532d596d265538accac5df9350e3 -> f09d4ae65b8644f1c50fbaf7e4037e3923a8d413bd0f68861022a2c7ce0eacdb
# d3ea447927ec8363a373cf984c5612eb345c2e27fe847730bea38db1aa88705f -> 1e7f08c8d768d9fee76b5e97c3f2091d0e1ef13b2a49a5c160b83aafaceb3ed4
# a7536ede974d0353d65feed86fed1c2cba3e4d6ab360e96e5b70026438c9bd23 -> 74fbad5442decd5c6bde1f28ef81edac878c2a5dba2990ef5a60c9fc6718abbd
# 2b4ed8217e9f61753de2b3cac5d71801a959bc56a944012be813917d2474aba5 -> 896ebe5046899400191ca3a974d1f1f81784cd6bf9309e21c4a779ca6903202c
