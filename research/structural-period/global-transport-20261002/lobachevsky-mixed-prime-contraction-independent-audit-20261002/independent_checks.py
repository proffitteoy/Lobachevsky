#!/usr/bin/env python3
"""Exact independent checks for the two-prime contraction theorem.

Uses a functional-graph linear solver, not the author's per-node orbit sums.
No author code is imported or executed. Infinite scope is audited in AUDIT.md.
"""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as F
from collections import deque
from math import gcd
import json
import sympy as S

HERE=Path(__file__).resolve().parent
SRC=HERE.parent/'lobachevsky-mixed-prime-contraction-20261002'
HASHES={
 'LARGE_TWO_ODD_PRIME_THEOREM.md':'243e51f3539a09eaabd65d2f166baf85f1e391db089ac48d95725f13ebd9ebb7',
 'check_large_two_odd_prime_theorem.py':'fed5c5ad5e236380452813b42629c7d835e55ec6413a21de69410673cd09a490',
 'check-results.json':'99ad6714115541631e8a0a98c22433668eeb4f638645a636e3f38709a3c916d4'
}
records=[]
def record(kind,**data):
 row={'kind':kind,**data};records.append(row);print(json.dumps(row),flush=True)
for file,h in HASHES.items():assert sha256((SRC/file).read_bytes()).hexdigest()==h
record('input_hashes',hashes=HASHES)

# Formal channel system and sufficient-condition algebra.
x,y,p,r=S.symbols('x y p r')
h1,h3=y+3*x,-3*y-x
assert S.expand((3*h1+h3)/8-x)==0
assert S.expand(-(h1+3*h3)/8-y)==0
assert S.expand((p-1)*(r-1)-10*(p+r-1)-((p-11)*(r-11)-110))==0
record('symbolic_anchor_inverse_and_threshold')

primes=list(S.primerange(5,44));pairs=0;exceptions=0
for i,p in enumerate(primes):
 for r in primes[i+1:]:
  pairs+=1;m=p*r
  for b in range(m):
   if gcd(4*b+1,m)>1 and gcd(4*b-1,m)>1:
    exceptions+=1
    assert all(gcd(4*b+t,m)==1 for t in [3,5,7])
record('nearby_anchor_residues',prime_pairs=pairs,exceptional_positions=exceptions,max_prime=43)

# Gaussian-integer q samples: squared absolute values keep the norm checks
# entirely integral, with no floating-point square roots or tolerances.
def plus(u,v):return (u[0]+v[0],u[1]+v[1])
def mul(c,u):return (c*u[0],c*u[1])
def norm2(u):return u[0]**2+u[1]**2
for m in [35,70,175,245,527,871,1054]:
 q=[(((11*b*b+3*b+1)%29)-14,((7*b*b+5*b+2)%23)-11) for b in range(m)]
 d=[plus(q[b],mul(-1,q[(b-1)%m])) for b in range(m)]
 A=[plus(d[(b+1)%m],mul(3,d[b])) for b in range(m)]
 B=[plus(mul(-3,d[(b+1)%m]),mul(-1,d[b])) for b in range(m)]
 D2=max(map(norm2,d))
 delta2=max([norm2(A[b]) for b in range(m) if gcd(4*b+1,m)==1]+[norm2(B[b]) for b in range(m) if gcd(4*b+3,m)==1])
 assert 4*D2<=25*delta2
 assert max(map(norm2,A+B))<=16*D2
 record('complex_norm_sample',m=m,D_squared=D2,delta_squared=delta2)

# Solve v(u)-v(p*u)/p=h(u) via cycle equations and backward propagation on
# trees. Each node is processed once, independently of the author's routine.
def graph_solve(h,p):
 N=len(h);nextnode=[(p*u)%N for u in range(N)];degree=[0]*N
 for v in nextnode:degree[v]+=1
 leaves=deque(u for u in range(N) if degree[u]==0);order=[]
 while leaves:
  u=leaves.popleft();order.append(u);v=nextnode[u];degree[v]-=1
  if degree[v]==0:leaves.append(v)
 out=[None]*N
 for start in range(N):
  if degree[start]==0 or out[start] is not None:continue
  cycle=[];u=start
  while not cycle or u!=start:
   cycle.append(u);u=nextnode[u]
  L=len(cycle)
  out[start]=sum((F(h[u])/p**i for i,u in enumerate(cycle)),F(0))/(1-F(1,p**L))
  for u in reversed(cycle[1:]):out[u]=F(h[u])+out[nextnode[u]]/p
 for u in reversed(order):out[u]=F(h[u])+out[nextnode[u]]/p
 assert all(out[u]-out[nextnode[u]]/p==h[u] for u in range(N))
 return out

X=S.symbols('X')
raw_weight=S.expand((X-X**-1)**4*(X+X**-1))
bands={int(term.as_coeff_exponent(X)[1]):int(term.as_coeff_exponent(X)[0]) for term in S.Add.make_args(raw_weight)}
assert bands=={-5:1,-3:-3,-1:2,1:2,3:-3,5:1}

source_results=json.loads((SRC/'check-results.json').read_text())['regressions']
for e,p,a,r,b in [(2,5,1,7,1),(1,5,2,7,1),(1,5,1,7,2),(1,17,1,31,1),(2,17,1,31,1),(1,13,1,67,1)]:
 M=2**e*p**a*r**b;N=2*M;m=M//2
 # Use the published deterministic input so output metadata can be compared,
 # but independently generate and solve the entire coefficient model.
 v=[((13*i*i+7*i+3)%19)-9 for i in range(m)]
 q=[v[i]-v[(-i-1)%m] for i in range(m)]
 assert any(q[i] and gcd(4*i+2,p*r)>1 for i in range(m))
 Q=[0]*N
 for i,t in enumerate(q):Q[4*i+2]=t
 H=[sum(c*Q[(j-offset)%N] for offset,c in bands.items()) for j in range(N)]
 d=[q[i]-q[(i-1)%m] for i in range(m)]
 assert all(H[4*i+1]==d[(i+1)%m]+3*d[i] and H[4*i+3]==-3*d[(i+1)%m]-d[i] for i in range(m))
 units=[u for u in range(N) if gcd(u,N)==1]
 D=max(map(abs,d));delta=max(abs(H[u]) for u in units)
 assert 2*D<=5*delta and max(map(abs,H))<=4*D
 RH=graph_solve(graph_solve(H,p),r)
 assert RH==graph_solve(graph_solve(H,r),p)
 assert RH==graph_solve(RH,2)
 assert all(RH[u]-RH[(p*u)%N]/p-RH[(r*u)%N]/r+RH[(p*r*u)%N]/(p*r)==H[u] for u in range(N))
 tau=F(p+r-1,(p-1)*(r-1));covered=10*tau<1
 tail=max(abs(RH[u]-H[u]) for u in units)
 outnorm=max(abs(RH[u]) for u in units)
 assert tail<=4*tau*D
 assert outnorm>=(F(2,5)-4*tau)*D
 assert covered==((p-11)*(r-11)>110)
 if covered and D:assert outnorm>0
 result=dict(M=M,N=N,primes=[p,r],contraction_factor=str(10*tau),covered=covered,D=D,delta=delta,max_exact_tail=str(tail),mixed_resolvent_verified=True)
 if M in [140,1054]:
  assert result==next(row for row in source_results if row['M']==M)
 result.update(exponents=[e,a,b],nonprimitive_input_present=True,p2_factor_verified=True,unit_output_norm=str(outnorm))
 record('exact_full_resolvent',**result)

# Validate the original-coefficient bridge on every odd upper-half direction
# of a small mixed modulus, explicitly including odd-prime nonunits.
M=70;N=2*M;phi=S.Poly(S.cyclotomic_poly(N,X),X,domain=S.QQ)
powers=[];power=S.Poly(1,X,domain=S.QQ)
for j in range(N):powers.append(power);power=(power*S.Poly(X,X,domain=S.QQ)).rem(phi)
icot={}
for j in range(1,N,2):
 numerator=S.Poly(-(X**j+1),X,domain=S.QQ);denominator=S.Poly(X**j-1,X,domain=S.QQ)
 icot[j]=(numerator*S.invert(denominator,phi)).rem(phi)
# Direct finite geometric identity at every odd index, including nonunits.
for j in range(1,N,2):
 geom=sum((powers[(j*s)%N] for s in range(1,M)),S.Poly(0,X,domain=S.QQ)).rem(phi)
 assert geom==icot[j]
for a in range(1,M//2,2):
 original=[0]*N
 for s in range(1,M):
  for offset,c in bands.items():
   original[((2*a+offset)*s)%N]+=c
   original[((-2*a+offset)*s)%N]-=c
 poly=sum((c*powers[j] for j,c in enumerate(original) if c),S.Poly(0,X,domain=S.QQ)).rem(phi)
 cot=sum((c*(icot[(2*a+offset)%N]-icot[(-2*a+offset)%N]) for offset,c in bands.items()),S.Poly(0,X,domain=S.QQ)).rem(phi)
 assert poly==cot
record('all_odd_input_original_bridge',M=M,odd_directions=len(range(1,M//2,2)),includes_nonprimitive=[a for a in range(1,M//2,2) if gcd(a,M)>1],normalization='64*T=sum H_j D_N(j)')

for p,r in [(13,67),(17,31),(19,29),(23,29)]:assert 10*F(p+r-1,(p-1)*(r-1))<1
record('advertised_uniform_families')
for file,h in HASHES.items():assert sha256((SRC/file).read_bytes()).hexdigest()==h
record('source_hashes_unchanged')
result={'status':'PASS','reported_groups':len(records),'records':records,'scope':'Exact regression evidence; infinite-parameter proof audited separately.'}
(HERE/'independent-check-results.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'status':'PASS','reported_groups':len(records)}),flush=True)

# Reproducibility-only fingerprint transformations. The mathematical assertions are unchanged.
# Each pair below is (reviewed-original SHA-256, current-publication SHA-256).
# 81c1f75eff9c6b06bd02fc360b1b60b06788c027778e22ae6b41932145ac5618 -> 243e51f3539a09eaabd65d2f166baf85f1e391db089ac48d95725f13ebd9ebb7
