#!/usr/bin/env python3
"""Standalone exact audit checks for the factor-7 addendum; no source writes."""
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
 'SHARP_CHANNEL_NORM_ADDENDUM.md':'b178202275ffd5b2396230d4d89bd48b61089ff8fe3739e9f2851ace330c969b',
 'check_sharp_channel_norm.py':'ef45d240f521e0a38c03da2cc772c1d3410a1c80658b7d68873451827d487590',
 'sharp-channel-check-results.json':'c821f226e6a274de63aa9eab231888cd3ef45d5e233f8ca9c47bf165a82f4781',
 'LARGE_TWO_ODD_PRIME_THEOREM.md':'243e51f3539a09eaabd65d2f166baf85f1e391db089ac48d95725f13ebd9ebb7',
 'check_large_two_odd_prime_theorem.py':'fed5c5ad5e236380452813b42629c7d835e55ec6413a21de69410673cd09a490',
 'check-results.json':'99ad6714115541631e8a0a98c22433668eeb4f638645a636e3f38709a3c916d4'
}
records=[]
def record(kind,**data):
 row={'kind':kind,**data};records.append(row);print(json.dumps(row),flush=True)
for file,h in HASHES.items():assert sha256((SRC/file).read_bytes()).hexdigest()==h
record('six_source_hashes_verified',hashes=HASHES)

x,y,p,r=S.symbols('x y p r')
a,b=3*x+y,-x-3*y
assert S.expand(S.Rational(8,3)*x-b/3-a)==0
assert S.expand(-S.Rational(8,3)*y-a/3-b)==0
assert S.expand((3*a+b)/8-x)==0
assert S.expand(-(a+3*b)/8-y)==0
assert F(8,3)*F(5,2)+F(1,3)==7
assert F(3,2)+F(1,2)==2
assert S.expand((p-1)*(r-1)-7*(p+r-1)-((p-8)*(r-8)-56))==0
record('symbolic_identities_and_constants')

# Exhaustive residue geometry, not random examples, for a bounded prime set.
primes=list(S.primerange(5,44));pairs=missing=0
for i,p in enumerate(primes):
 for r in primes[i+1:]:
  pairs+=1;m=p*r
  for edge in range(m):
   t=4*edge+1
   if gcd(t,m)>1 and gcd(t+2,m)>1:
    missing+=1
    assert all(gcd(t+j,m)==1 for j in [-4,-2,4,6])
record('double_missing_edge_geometry',prime_pairs=pairs,deleted_edges=missing,maximum_prime=43)

# Arbitrary complex q, with no imposed oddness or primitive support.
def plus(u,v):return(u[0]+v[0],u[1]+v[1])
def scale(a,u):return(a*u[0],a*u[1])
def norm2(u):return u[0]**2+u[1]**2
for m in [35,55,70,175,245,299,319,323,598,638,1276,3509]:
 q=[(((7*j*j+11*j+1)%31)-15,((13*j*j+3*j+4)%37)-18) for j in range(m)]
 d=[plus(q[j],scale(-1,q[(j-1)%m])) for j in range(m)]
 h1=[plus(scale(3,d[j]),d[(j+1)%m]) for j in range(m)]
 h3=[plus(scale(-1,d[j]),scale(-3,d[(j+1)%m])) for j in range(m)]
 delta2=max([norm2(h1[j]) for j in range(m) if gcd(4*j+1,m)==1]+[norm2(h3[j]) for j in range(m) if gcd(4*j+3,m)==1])
 D2=max(map(norm2,d));H2=max(map(norm2,h1+h3))
 assert 4*D2<=25*delta2 and H2<=49*delta2
 for j in range(m):
  available=int(gcd(4*j+1,m)==1)+int(gcd(4*j+3,m)==1)
  local=max(norm2(h1[j]),norm2(h3[j]))
  assert local<={2:1,1:49,0:4}[available]*delta2
 record('complex_edgewise_norm',m=m,D_squared=D2,delta_squared=delta2,H_squared=H2)

# A deliberately adversarial odd input has its largest outputs at nonunits.
m=35;d=[-2]*m;d[16]=d[19]=33
assert sum(d)==0
q=[F(d[0],2)]
for j in range(1,m):q.append(q[-1]+d[j])
assert all(q[-j-1]==-q[j] for j in range(m))
h1=[3*d[j]+d[(j+1)%m] for j in range(m)]
h3=[-d[j]-3*d[(j+1)%m] for j in range(m)]
delta=max([abs(h1[j]) for j in range(m) if gcd(4*j+1,m)==1]+[abs(h3[j]) for j in range(m) if gcd(4*j+3,m)==1])
Hnorm=max(map(abs,h1+h3))
assert delta==27 and Hnorm==97 and Hnorm<=7*delta
record('nonunit_peak_stress_case',m=m,delta=delta,Hnorm=Hnorm,ratio=str(F(Hnorm,delta)),odd_input=True)

# Independent functional-graph solver for v-P_l v/l=h, solving each cycle
# once and propagating through the attached trees. No author code is imported.
def solve(h,l):
 N=len(h);succ=[l*j%N for j in range(N)];indegree=[0]*N
 for j in succ:indegree[j]+=1
 queue=deque(j for j in range(N) if indegree[j]==0);order=[]
 while queue:
  j=queue.popleft();order.append(j);v=succ[j];indegree[v]-=1
  if indegree[v]==0:queue.append(v)
 v=[None]*N
 for start in range(N):
  if not indegree[start] or v[start] is not None:continue
  cycle=[];j=start
  while not cycle or j!=start:cycle.append(j);j=succ[j]
  v[start]=sum((F(h[j])/l**k for k,j in enumerate(cycle)),F(0))/(1-F(1,l**len(cycle)))
  for j in reversed(cycle[1:]):v[j]=F(h[j])+v[succ[j]]/l
 for j in reversed(order):v[j]=F(h[j])+v[succ[j]]/l
 assert all(v[j]-v[succ[j]]/l==h[j] for j in range(N))
 return v

for e,p,r in [(1,11,29),(2,11,29),(1,13,23),(1,17,19)]:
 m=2**(e-1)*p*r;N=4*m
 v=[((17*j*j+7*j+3)%23)-11 for j in range(m)]
 q=[v[j]-v[-j-1] for j in range(m)]
 assert any(q[j] and gcd(4*j+2,p*r)>1 for j in range(m))
 d=[q[j]-q[(j-1)%m] for j in range(m)]
 H=[F(0)]*N
 for j in range(m):H[4*j+1]=3*d[j]+d[(j+1)%m];H[4*j+3]=-d[j]-3*d[(j+1)%m]
 units=[j for j in range(N) if gcd(j,N)==1]
 delta=max(abs(H[j]) for j in units);Hnorm=max(map(abs,H));tau=F(p+r-1,(p-1)*(r-1))
 assert Hnorm<=7*delta and 7*tau<1
 RH=solve(solve(H,p),r)
 assert RH==solve(solve(H,r),p) and RH==solve(RH,2)
 assert all(RH[j]-RH[p*j%N]/p-RH[r*j%N]/r+RH[p*r*j%N]/(p*r)==H[j] for j in range(N))
 tail=max(abs(RH[j]-H[j]) for j in units);out=max(abs(RH[j]) for j in units)
 assert tail<=tau*Hnorm
 assert out>=(1-7*tau)*delta
 assert out>=(F(1,7)-tau)*Hnorm
 assert out>0
 record('full_corrected_new_family',M=2*m,primes=[p,r],dyadic_exponent=e,
        contraction_factor=str(7*tau),earlier_factor_10_covers=10*tau<1,
        delta=delta,Hnorm=Hnorm,tail=str(tail),corrected_unit_norm=str(out),
        includes_nonprimitive=True,p2_verified=True)

expected=[]
for p,r in [(5,7),(5,11),(11,29),(13,23),(17,19)]:
 tau=F(p+r-1,(p-1)*(r-1))
 assert (7*tau<1)==((p-8)*(r-8)>56)
 expected.append(dict(primes=[p,r],contraction_factor=str(7*tau),covered=7*tau<1))
assert expected==json.loads((SRC/'sharp-channel-check-results.json').read_text())['cases']
record('published_threshold_records_reproduced')
for file,h in HASHES.items():assert sha256((SRC/file).read_bytes()).hexdigest()==h
record('six_source_hashes_unchanged')
result={'status':'PASS','reported_groups':len(records),'records':records,'scope':'Factor-7 uniform proof audited separately; exact regression evidence only.'}
(HERE/'independent-check-results.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'status':'PASS','reported_groups':len(records)}),flush=True)

# Reproducibility-only fingerprint transformations. The mathematical assertions are unchanged.
# Each pair below is (reviewed-original SHA-256, current-publication SHA-256).
# 81c1f75eff9c6b06bd02fc360b1b60b06788c027778e22ae6b41932145ac5618 -> 243e51f3539a09eaabd65d2f166baf85f1e391db089ac48d95725f13ebd9ebb7
# d4bb398e241cef6ce70ff692f8a5d239826ca28e275b6e831a3ae0106ad518e8 -> b178202275ffd5b2396230d4d89bd48b61089ff8fe3739e9f2851ace330c969b
