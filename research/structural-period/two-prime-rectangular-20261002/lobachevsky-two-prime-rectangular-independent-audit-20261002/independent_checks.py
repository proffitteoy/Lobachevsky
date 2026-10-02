#!/usr/bin/env python3
"""Independent exact checks. No imports from or execution of the author's code."""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction
from collections import defaultdict
from math import gcd
import json
import sympy as S

HERE=Path(__file__).resolve().parent
SRC=HERE.parent/'lobachevsky-multiple-odd-prime-research-20261002'
HASHES={
 'TWO_PRIME_RECTANGULAR_LEMMA_AND_COUPLING_OBSTRUCTION.md':'6d0a64289500be5c3cbbd089718c7b888b37a32f91909c37edff8709bc32ede9',
 'check_two_prime_obstruction.py':'6e5b34068c7efca8ac2d9f68a16b347aa5ec4f0a3e22c51dfd6b14174a0dba16',
 'exact-check-results.json':'3a0452e883f0d1ca3e5e80aae3e32d871a9268f68260bca82883c136dad513bf'
}
records=[]
def add(kind,**data):
 record={'kind':kind,**data};records.append(record);print(json.dumps(record),flush=True)
for f,h in HASHES.items(): assert sha256((SRC/f).read_bytes()).hexdigest()==h
add('source_hashes',hashes=HASHES)

# Edge states are computed directly from gcds, not from the asserted residue
# classifications. Verify every component contains an anchor, including m=1.
moduli=[]
for m in range(1,401):
 oddprimes=[p for p in S.factorint(m) if p!=2]
 if len(oddprimes)>2: continue
 states=[int(gcd(4*b+1,m)==1)+int(gcd(4*b+3,m)==1) for b in range(m)]
 deleted=[b for b,state in enumerate(states) if state==0]
 assert 2 in states
 for b in deleted:
  if states[(b+1)%m]!=2:
   assert 3 in oddprimes and states[(b+1)%m]==1 and states[(b+2)%m]==2
 # Independent zero-propagation algorithm on the actual cyclic graph.
 zero=set()
 for b,state in enumerate(states):
  if state==2:zero.update([b,(b+1)%m])
 changed=True
 while changed:
  changed=False
  for b,state in enumerate(states):
   c=(b+1)%m
   if state and ((b in zero)!=(c in zero)):
    zero.update([b,c]);changed=True
 assert len(zero)==m
 moduli.append(m)
add('anchored_components',tested_moduli=len(moduli),maximum=400,includes_m1=True)

# Derive the channel matrices from direct cyclic convolution of an impulse
# Q at index 4b+2. This also independently verifies the stencil orientation.
x=S.symbols('x')
weights=S.Poly(S.expand((x*x-1)**4*(x*x+1)),x)
bands={int(power[0])-5:int(value) for power,value in weights.terms()}
for m in [1,2,3,5,6,8,9,15,21,30,35,45,60,77,99,143]:
 N=4*m
 C=S.zeros(2*m,m)
 for b in range(m):
  for offset,value in bands.items():
   j=(4*b+2+offset)%N
   C[(j-1)//2,b]+=value
 E=S.zeros(m)
 for b in range(m):E[b,(b+1)%m]=1
 A=E+2*S.eye(m)-3*E.T
 B=-3*E+2*S.eye(m)+E.T
 assert C[0::2,:]==A and C[1::2,:]==B
 rows=[i for i in range(2*m) if gcd(2*i+1,m)==1]
 R=C.extract(rows,list(range(m)))
 rank=R.to_DM().rank()
 assert rank==m-1 and R*S.ones(m,1)==S.zeros(R.rows,1)
 add('exact_convolution_rectangular_rank',m=m,rows=R.rows,rank=rank)

M,N=30,60
qa={1:-5,7:-17,11:-1,13:3}
assert all(0<a<M/2 and gcd(a,M)==1 for a in qa)
Q=sum(c*(x**(2*a)-x**(-2*a)) for a,c in qa.items())
w=x**-5*(x*x-1)**4*(x*x+1)

def cyclic_coefficients(expr,N):
 out=[0]*N
 for term in S.Add.make_args(S.expand(expr)):
  coeff,power=term.as_coeff_exponent(x)
  out[int(power)%N]+=int(coeff)
 return out

H=cyclic_coefficients(w*Q,N)
def periodic_odd(L,a,coefficient):
 out=[0]*N
 for j in range(N):
  if j%L==a%L:out[j]+=coefficient
  if j%L==(-a)%L:out[j]-=coefficient
 return out
F3=[0]*N
for a,c in [(1,14),(3,-50),(7,-5),(9,-12)]:
 F3=[u+v for u,v in zip(F3,periodic_odd(20,a,c))]
F5=periodic_odd(12,1,-39)
G=[H[j]-F3[j]-F5[j] for j in range(N)]
assert all(G[j]==0 or gcd(j,N)>1 for j in range(N))
assert all(G[(-j)%N]==-G[j] for j in range(N))
expected_G={3:45,5:15,9:-5,15:-34,21:-13,25:48,27:10}
assert {j:G[j] for j in range(1,30) if G[j]}==expected_G
assert all(F3[(j+20)%N]==F3[j] and F5[(j+12)%N]==F5[j] for j in range(N))
add('weak_decomposition_exact',upper_half_G=expected_G)

# Compute the two distribution inverses by finite eventually-periodic orbit
# sums of f(p^v*j)/p^v, independently of the author's compressed matrix inverse.
def orbit_weights(p,N):
 seen={}; residues=[]; residue=1
 while residue not in seen:
  seen[residue]=len(residues);residues.append(residue);residue=(residue*p)%N
 begin=seen[residue]; period=len(residues)-begin
 out=defaultdict(Fraction)
 for v,r in enumerate(residues):
  weight=Fraction(1,p**v)
  if v>=begin:weight/=1-Fraction(1,p**period)
  out[r]+=weight
 return dict(out),begin,period
w3,k3,d3=orbit_weights(3,N)
w5,k5,d5=orbit_weights(5,N)
RH=[]
for j in range(N):
 RH.append(sum(a*b*H[(u*v*j)%N] for u,a in w3.items() for v,b in w5.items()))
assert RH[1]==Fraction(-1081,40)
assert all(RH[j]==0 for j in range(0,N,2))
# Verify the inverse relationship itself everywhere, not just at j=1.
for j in range(N):
 assert RH[j]-RH[(3*j)%N]/3-RH[(5*j)%N]/5+RH[(15*j)%N]/15==H[j]
add('full_coupled_distribution',RH_at_1=str(RH[1]),
    p3_tail_start=k3,p3_period=d3,p5_tail_start=k5,p5_period=d5)

# Original product, directly from raw exponential sine and cosine factors;
# do not substitute the stencil coefficients into this calculation.
original=[0]*N
for r in range(1,M):
 expr=sum(c*(x**(2*a*r)-x**(-2*a*r)) for a,c in qa.items())*(x**r-x**(-r))**4*(x**r+x**(-r))
 original=[u+v for u,v in zip(original,cyclic_coefficients(expr,N))]
phi=S.Poly(S.cyclotomic_poly(N,x),x,domain=S.QQ)
rem=S.Poly(sum(c*x**j for j,c in enumerate(original)),x,domain=S.QQ).rem(phi)
expected=136*x**15+452*x**14-56*x**12-488*x**11-912*x**10-488*x**9+508*x**6-452*x**4+488*x+428
assert rem.as_expr()==expected and rem.nth(0)==428
# A second independent equality uses cotangents obtained by polynomial inverse.
cot=S.Poly(0,x,domain=S.QQ)
for j,c in enumerate(H):
 if not c:continue
 numerator=S.Poly(-c*(x**j+1),x,domain=S.QQ)
 denominator=S.Poly(x**j-1,x,domain=S.QQ)
 cot+=(numerator*S.invert(denominator,phi)).rem(phi)
assert cot.rem(phi)==rem
add('original_product_remainder',normalization='64*i*T_M(q)',remainder=str(rem.as_expr()),constant=428,cotangent_crosscheck=True)

for f,h in HASHES.items(): assert sha256((SRC/f).read_bytes()).hexdigest()==h
add('source_hashes_unchanged')
result={'status':'PASS','reported_groups':len(records),'records':records,
        'scope':'Uniform rectangular uniqueness with at most two odd primes; M=30 disproves only sufficiency of the weakened decomposition.'}
(HERE/'independent-check-results.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'status':'PASS','reported_groups':len(records)}),flush=True)
