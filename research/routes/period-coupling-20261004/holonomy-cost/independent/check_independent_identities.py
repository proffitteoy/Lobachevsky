#!/usr/bin/env python3
from math import comb,lcm,gcd,isqrt,prod
from pathlib import Path
import hashlib,json
import sympy as s
R=Path(__file__).resolve().parent
norms={name:a*a-3*b*b for name,(a,b) in {'x1':(288,-168),'x2':(14310,-8262),'x1_minus_x2':(288-14310,-168+8262),'B1':(2,1),'A2':(81,51),'B2':(27,16)}.items()}
assert norms=={'x1':-1728,'x2':-5832,'x1_minus_x2':77976,'B1':1,'A2':-1242,'B2':-39}
assert gcd(abs(norms['A2']),abs(norms['B2']))==3
x,y=s.symbols('x y');count=0
for d in range(4):
 for m in [0,1,3]:
  A=s.Matrix([[k**j*z**k for z in [x,y]for j in range(d+1)]for k in range(m,m+2*d+2)])
  target=(x*y)**((d+1)*m+d*(d+1)//2)*(y-x)**((d+1)**2)*prod(s.factorial(j)**2 for j in range(d+1))
  assert s.expand(A.det(method='domain-ge')-target)==0;count+=1
ls=[1]
for j in range(1,451):ls.append(lcm(ls[-1],j))
for k in range(1,151):
 h=k**3*comb(2*k,k)**2*comb(3*k,k)
 assert (ls[3*k]*ls[2*k]*ls[3*k//2])%h==0
 # Independent direct integer valuation vs the stated floor-sum identity.
 for p in s.primerange(2,3*k+1):
  z=h;v=0
  while z%p==0:z//=p;v+=1
  q=p;w=0
  while q<=3*k:
   a=k%q;w+=3*int(a==0)+(2*a//q)+(3*a//q);q*=p
  assert v==w
src=R.parent/'SHARP_GERM_DENOMINATOR_ZH.md'
report={'status':'PASS','scope':'Independently implemented bounded identity checks only; all-order proof reviewed separately','norms':norms,'symbolic_confluent_identities':count,'h_lcm_and_all_prime_valuation_checks_k':150,'reviewed_author_file_sha256_at_run':hashlib.sha256(src.read_bytes()).hexdigest(),'sympy':s.__version__}
(R/'independent-results.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
