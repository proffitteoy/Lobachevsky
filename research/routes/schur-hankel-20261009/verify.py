"""Independent exact verification of field, pole and normalization identities."""
from explore import *
from itertools import product
from pathlib import Path
import random
HERE=Path(__file__).parent
checks={}
# Exact cyclic field identity and periodicity.
for M in [8,10,12,14,16,18,20,24,30,32]:
 K,ps,u=field(M)
 z=s.Symbol('z')
 assert s.rem(s.Poly(s.expand(z**ps.degree()*ps.as_expr().subs(X,z+1/z)),z),s.Poly(s.cyclotomic_poly(M,z),z)).is_zero
 assert u[M]==K.zero
checks['real_field_polynomials']=10
# Partial fractions and moment cancellation, using exact rational evaluation.
count=0
for d in range(2,6):
 for B in range(0,5):
  A=d+B-1;V=Vmatrix(A,B,d)
  for i in range(d):
   for tt in [s.Rational(1,3),s.Rational(7,3),s.Rational(A+B+3,2)]:
    lhs=sum(V[j,i]/(tt+j) for j in range(A+1))
    rhs=s.factorial(A)/s.factorial(B)*s.rf(tt-B,B)/s.rf(tt,A+1)*s.ff(tt,i)/s.factorial(i)
    assert lhs==rhs;count+=1
   for mm in range(1,B+1):
    assert sum(V[j,i]/s.Rational(mm+j) for j in range(A+1))==0;count+=1
checks['partial_fraction_and_orthogonality']=count
# Compare the two different bases and the original square case.
count=0
for M in [8,10,12,14,16,18]:
 r=int(s.totient(M))//2;q=tuple((i+1)*(-1)**i for i in range(r))
 for d,B in [(2,0),(3,1),(3,3),(4,2)]:
  a=evaluate(M,q,d,B,'compressed');b=evaluate(M,q,d,B,'legendre')
  for key in ['coefficients_desc','den_norm','gram_ratio','tau','certificate']:assert a[key]==b[key]
  if B==0:
   c=evaluate(M,q,d,0,'natural')
   for key in ['coefficients_desc','den_norm','gram_ratio','tau','certificate']:assert a[key]==c[key]
  count+=1
checks['basis_invariance_cases']=count
# Verify Smith denominator index by enumerating actual images modulo D.
rng=random.Random(20261009);count=0
for M in [8,10,12,14,16,18]:
 K,ps,u=field(M);r=ps.degree()
 for D in [2,3,5]:
  for trial in range(3):
   cs=[rng.randrange(-9,10) for i in range(r)]
   if all(c==0 for c in cs):cs[0]=1
   P=s.Poly(sum(c*X**i for i,c in enumerate(cs)),X)
   b=sum((K.convert(c)*K.unit**i for i,c in enumerate(cs)),K.zero)/K.convert(D)
   den,_,_=norm_den(b,M)
   columns=[]
   for j in range(r):
    a=(P*s.Poly(X**j,X)).rem(ps);columns.append([int(a.nth(i))%D for i in range(r)])
   images={tuple(sum(columns[j][i]*v[j] for j in range(r))%D for i in range(r)) for v in product(range(D),repeat=r)}
   assert den==len(images);count+=1
checks['denominator_ideal_enumerations']=count
# Symbolic commutator in the unipotent continuation model.
w,c,l=s.symbols('omega c ell')
T0=s.eye(4);T0[2,3]=w
Ta=s.eye(4);Ta[0,2]=-c*w;Ta[0,3]=c*w*l;Ta[1,3]=-c*w
comm=s.simplify(T0*Ta*T0.inv()*Ta.inv())
expected=s.eye(4);expected[0,3]=c*w*w
assert comm==expected
checks['monodromy_commutator']=True
# All saved certificates are checked as exact rationals, not by logarithms.
data=[]
for f in HERE.glob('scan_*.json'):data+=json.load(open(f))
data+=json.load(open(HERE/'extended_scan.json'))
assert len(data)==228
assert all(not a['zero'] and s.Rational(a['certificate'])>1 for a in data)
checks['nonzero_auxiliaries_and_positive_certificates']=len(data)
comparisons=0
for a in data:
 if a['B']:
  b=next(b for b in data if b['M']==a['M'] and b['q']==a['q'] and b['d']==a['d'] and b['B']==0)
  assert s.Rational(a['certificate'])>s.Rational(b['certificate']);comparisons+=1
checks['compression_worse_than_same_dimension_baseline']=comparisons
json.dump(checks,open(HERE/'verification.json','w'),indent=2)
print(checks)
