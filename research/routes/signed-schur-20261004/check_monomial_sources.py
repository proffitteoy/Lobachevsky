#!/usr/bin/env python3
"""One exact N12 signed-kernel interface check, not an asymptotic experiment."""
from pathlib import Path
from itertools import permutations
from math import comb
import json,sympy as s
x,t=s.symbols('x t'); rt=s.sqrt(3);w1,w2=s.symbols('w1 w2')
exps=[(0,0),(12,0),(0,12)]; Bs=[];Es=[];Ds=[];Ts=[]
for ti,shift in ((rt,0),(-rt,6)):
 Q=s.Poly(1-ti*t+t*t,t,extension=rt)
 assert s.rem(s.Poly(t**6+1,t,extension=rt),Q).is_zero
 # Canonical coefficients of 1/Q satisfy an integer Chebyshev recurrence.
 coeff=[s.Integer(0),s.Integer(1)]
 for j in range(2,32):coeff.append(s.expand(ti*coeff[-1]-coeff[-2]))
 p1=[s.Integer(0)];p2=[s.Integer(0)]
 for j in range(1,31):
  p1.append(s.expand(p1[-1]+coeff[j]/j));p2.append(s.expand(p2[-1]+coeff[j]/j**2))
 eps=1 if shift==0 else -1
 def finite(u,v):
  u+=shift;v+=shift
  return -eps*p2[u] if u==v else eps*(p1[v]-p1[u])/(v-u)
 Bi=s.Matrix(3,3,lambda i,j:finite(exps[i][0]+exps[j][0],exps[i][1]+exps[j][1])).applyfunc(s.expand)
 A=shift+1
 Ei=s.Matrix(1,3,lambda i,j:s.Rational(1,(A+exps[j][0])*(A+exps[j][1])))
 Di=s.expand(s.Rational(1,A*A)-ti/s.Integer((A+1)**2)+s.Rational(1,(A+2)**2))
 assert Di>0 and Di.xreplace({rt:-rt})>0
 Ti=(Bi-Ei.T*Ei/Di).applyfunc(s.simplify)
 Bs.append(Bi);Es.append(Ei);Ds.append(Di);Ts.append(Ti)
S=w1*Ts[0]+w2*Ts[1]
b=s.Poly(s.expand(S.det()),w1,w2,extension=rt)
assert b.total_degree()==3 and all(sum(mon)==3 for mon,c in b.terms())
A=s.zeros(5);A[:3,:3]=w1*Bs[0]+w2*Bs[1]
for i,w in enumerate((w1,w2)):
 A[:3,3+i]=w*Es[i].T;A[3+i,:3]=Es[i];A[3+i,3+i]=Ds[i]
z=0
for p in permutations(range(5)):
 sign=(-1)**sum(p[i]>p[j] for i in range(5) for j in range(i+1,5))
 z+=sign*s.prod(A[i,p[i]] for i in range(5))
assert s.Poly(s.expand(z-Ds[0]*Ds[1]*b.as_expr()),w1,w2,extension=rt).is_zero
# Final construction's shifted reference uses A=1 or h+1=7.
rod=[]
for A in (1,7):
 for m in (0,2,5):
  c=comb(2*m+A-1,m);tot=0
  for l in range(m+1):
   B=comb(2*m+A-1,m-l)-(comb(2*m+A-1,m-l-1) if m-l else 0)
   tot+=B*s.jacobi(l,0,A-1,2*x-1)
  assert s.expand(tot-c*x**m)==0
  rod.append([A,m])
out={'status':'PASS','scope':'One N12 k1 minimal-interior 5x5 block; not the n=13 analytic family','canonical_denominators':['1-sqrt(3)t+t^2','1+sqrt(3)t+t^2'],'negative_half_period_shift':6,'reference_offsets':[1,7],'internal_values':[str(d) for d in Ds],'homogeneous_degree':3,'zero_direction':0,'block_identity':True,'shifted_Rodrigues_checks':rod}
Path(__file__).with_name('monomial_source_checks.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(out,ensure_ascii=False))
