#!/usr/bin/env python3
"""Exact checks for the first-active-band proof and original normalization.
No finite scan is used to infer density or special-value independence.
"""
from pathlib import Path
from fractions import Fraction as Q
from math import comb,gcd
from collections import Counter
import hashlib,json,sympy as s
ROOT=Path(__file__).resolve().parent;counts=Counter()
def check(name,v):
 assert v,name
 counts[name]+=1
def ceildiv(a,b):return -((-a)//b)
def tail(m,a):return sum(comb(3*m,j)*comb(4*m+j,3*m) for j in range(max(0,a-m),3*m+1))

# Generic Chebyshev evaluation determinant: distinct real nodes imply the
# actual sine matrix is invertible after its nonzero column factors.
for r in range(1,6):
 xx=s.symbols('x:'+str(r));A=s.Matrix([[s.chebyshevu(t,x) for x in xx]for t in range(r)])
 expected=2**(r*(r-1)//2)*s.prod(xx[j]-xx[i]for i in range(r)for j in range(i+1,r))
 check('generic_Chebyshev_Vandermonde',s.expand(A.det(method='domain-ge')-expected)==0)

# Actual conductor/basis dimensions and single-source boundary inequalities.
for M in range(10,122,2):
 h=M//2;r=int(s.totient(M))//2
 check('actual_even_degree_bound',1<=r<=h/2)
 for t in range(1,r+1):
  check('all_admissible_first_source_unit_margin',7*t+3<4*h)
  C=Q(8*r*h,t*(t+1))
  check('original_full_norm_rate',C>=Q(16*h,h+2)>=Q(80,7)>11)
  for p in map(int,s.primerange(5,251)):
   if M%p==0:continue
   lo=max(1,ceildiv(t*p-r,4*h));hi=ceildiv((t+1)*p-r,4*h)-1
   a=ceildiv(t*p-r,h)
   for m in range(max(1,lo-1),hi+2):
    T=4*h*m+r
    check('exact_first_band_swapped_endpoints',(lo<=m<=hi)==(t*p<=T<(t+1)*p))
   for m in range(lo,hi+1):
    check('actual_first_band_cutoff',m<a<=4*m)
    check('actual_first_band_factorial_units',0<=a-m<=3*m+a<p and 0<=4*m-a<p and 0<=a<p)
    check('distinct_starting_residues',1<=m<p)
    if p>t:check('p2_formula_hypothesis_retained',p*p>4*h*m+r)

# The actual M18 direction and a normalizer-dividing prime inside its band.
x=s.symbols('x');F=x**3-3*x-1
def rem(f):return s.rem(s.Poly(f,x),s.Poly(F,x)).as_expr()
u=[s.S(0),s.S(1)]
for n in range(1,18):u.append(rem(x*u[-1]-u[-2]))
U=lambda t:rem(u[t%18]-u[(5*t)%18]+u[(7*t)%18])
check('M18_first_active_weight',U(1)==U(2)==0 and U(3)==3*x*x-3)
check('M18_weight_norm',s.resultant(F,U(3),x)==-81)
m,p,h,r,t=19,193,9,3,3;T=4*h*m+r;a=ceildiv(t*p-r,h)
aa=[comb(3*m,j)*comb(4*m+j,3*m) for j in range(3*m+1)];A=sum(aa);f=tail(m,a)
check('protected_nonunit_normalizer_example',T==687 and a==64 and 3*p<=T<4*p and A%p==0 and A%(p*p)!=0 and f%p==46 and f%(p*p)==818)

# Reconstruct B19 in Q[x]/(F), rather than checking only the tail formula.
def coeffs(poly):
 P=s.Poly(poly,x);return tuple(Q(int(P.nth(j).p),int(P.nth(j).q)) for j in range(3))
Ucoeff=[coeffs(U(n)) for n in range(18)]
partial=[(Q(0),Q(0),Q(0))]
for n in range(1,T+1):partial.append(tuple(a+b/Q(n*n)for a,b in zip(partial[-1],Ucoeff[n%18])))
B=tuple(sum(Q(c)*partial[h*(m+j)+r][i]for j,c in enumerate(aa))for i in range(3))
def mod_rat(q,mod):return q.numerator*pow(q.denominator,-1,mod)%mod
residue=[mod_rat(p*p*c,p*p) for c in B]
direct=coeffs(rem(U(3*p)*s.Rational(f,9)))
check('original_complete_B19_mod_p2',residue==[mod_rat(v,p*p)for v in direct])
check('nonzero_full_ring_residue',any(v%p for v in residue))
# Formula local_d(B/A)>=local_d(B) is exact for arbitrary integral A.
for vb in range(-8,9):
 for va in range(6):check('normalizer_cannot_remove_negative_valuation',max(0,va-vb)>=max(0,-vb))

out={'status':'PASS','counts':dict(counts),'exact_assertions':sum(counts.values()),
 'actual_normalizer_example':{'M':18,'q':[1,-1,1],'m':19,'T':687,'first_active_index':3,'p':193,'cutoff':64,'tail_start':45,'v_p_A':1,'tail_mod_p':46,'tail_mod_p2':818,'weight_norm':-81,'branch_denominator_exponent_B':2,'branch_denominator_exponent_b':3},
 'scope':'Exact Vandermonde, conductor, first-band boundary and ORIGINAL full numerator checks; asymptotic statements follow from written proof and inherited positive certificate asymptotic.',
 'sympy':s.__version__,'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
(ROOT/'first-active-band-exact-checks.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
