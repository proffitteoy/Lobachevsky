#!/usr/bin/env python3
import sympy as s, math,json
from pathlib import Path
x=s.symbols('x'); out=[]
for M in [8,10,12,14,16,18,20,24]:
 P=s.Poly(s.cyclotomic_poly(M,x),x,domain=s.QQ); r=P.degree()//2
 inv=s.invert(s.Poly(x-x**(M-1),x),P)
 I=[a for a in range(1,M//2) if math.gcd(a,M)==1]
 def red(t): return s.Poly(t,x,domain=s.QQ).rem(P)
 def mul(a,b): return (a*b).rem(P)
 def u(j): return mul(red(x**(j%M)-x**((-j)%M)),inv)
 def sig(q,b): return red(sum(v*x**((int(k[0])*b)%M) for k,v in q.terms()))
 qs=[-u(I[1]),red(1)]+[red(0)]*(r-2)
 def U(q,n): return sum((mul(a,u(b*n)) for a,b in zip(q,I)),red(0)).rem(P)
 V=[U(qs,n) for n in range(M)]
 assert V[1].is_zero
 ks={}
 for b in I:
  bi=pow(b,-1,M)
  qq=[sig(q,bi) for q in qs]
  ks[b]=next(n for n in range(1,r+1) if not U(qq,n).is_zero)
 normprod=M
 for a in V:
  if not a.is_zero: normprod*=abs(int(s.resultant(P.as_expr(),a.as_expr(),x)))
 D=1; checks=0
 for X in range(1,201):
  c=V[X%M]
  D=math.lcm(D,*[int(s.Rational(c.nth(j),X*X).q) for j in range(P.degree())])
  for p in s.primerange(M, X+1):
   if normprod%p==0:continue
   E=0; pe=int(p); e=1
   while pe<=X:
    b=pow(int(p),e,M); b=min(b,M-b)
    if ks[b]*pe<=X:E=e
    pe*=int(p);e+=1
   v=0; tmp=D
   while tmp%p==0:v+=1;tmp//=p
   assert v==2*E,(M,X,p,v,E,ks)
   checks+=1
 out.append(dict(M=M,k_by_G=ks,scalar_slope=str(s.Rational(2,r)*sum(s.Rational(1,k) for k in ks.values())),prime_checks=checks))
Path(__file__).with_name('algebraic_verification.json').write_text(json.dumps(out,indent=2))
print(json.dumps(out))
