#!/usr/bin/env python3
"""Exact checks only; infinite theorem is proved in REPORT_ZH.md."""
import sympy as s, math, json, platform
from pathlib import Path
x=s.symbols('x')
rows=[]
for M in [4,6,8,10,12,14,16,18,20,24,30,36,40,42,48,60]:
 P=s.Poly(s.cyclotomic_poly(M,x),x,domain=s.QQ)
 inv=s.invert(s.Poly(x-x**(M-1),x),P)
 I=[a for a in range(1,M//2) if math.gcd(a,M)==1]
 basis=[(s.Poly(x**a-x**(M-a),x)*inv).rem(P) for a in I]
 C=s.Matrix([[p.nth(j) for p in basis] for j in range(P.degree())])
 qs=[[int(i==0) for i in range(len(I))], [(-1)**i*(i+1) for i in range(len(I))]]
 for v in C.nullspace()[:2]:
  d=s.ilcm(*[a.q for a in v]) if len(v)>1 else v[0].q
  qs.append([int(a*d) for a in v])
 for q in qs:
  U=[]
  for n in range(M):
   z=sum(qi*(x**((a*n)%M)-x**((-a*n)%M)) for a,qi in zip(I,q))
   pol=(s.Poly(z,x)*inv).rem(P)
   assert all(v.q==1 for v in pol.all_coeffs())
   U.append([int(pol.nth(i)) for i in range(P.degree())])
  k0=next(n for n in range(1,M) if any(U[n]))
  assert M%k0==0
  upol=sum(c*x**i for i,c in enumerate(U[k0]))
  norm=abs(int(s.resultant(P.as_expr(),upol,x)))
  bad=set(s.factorint(M*norm))
  D=1; S=[s.Rational(0)]*P.degree(); DS=1; checks=0
  for X in range(1,251):
   c=[s.Rational(a,X*X) for a in U[X%M]]
   D=math.lcm(D,*[int(a.q) for a in c])
   S=[a+b for a,b in zip(S,c)]
   DS=math.lcm(DS,*[int(a.q) for a in S])
   assert D==DS
   for p in s.primerange(2,X+1):
    if p in bad: continue
    e=0; pe=int(p)
    while k0*pe<=X:
     e+=2; pe*=int(p)
    v=0; tmp=D
    while tmp%p==0: v+=1; tmp//=p
    assert v==e,(M,q,X,p,v,e)
    checks+=1
  rows.append(dict(M=M,q=q,k0=k0,bad_primes=sorted(map(int,bad)),X=250,prime_checks=checks,log_D_over_X=math.log(D)/250,asymptotic_slope=2/k0))
result=dict(python=platform.python_version(),sympy=s.__version__,exact_cases=len(rows),results=rows)
Path(__file__).with_name('verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
print(json.dumps(dict(cases=len(rows),prime_checks=sum(r['prime_checks'] for r in rows),k0_values=sorted(set(r['k0'] for r in rows)))))
