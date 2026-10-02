#!/usr/bin/env python3
"""Rigorous rational beta-series bounds for the actual complete signed residual.
Runs the main exact suite on import. No periods are numerically evaluated.
"""
import check_two_row as c
from fractions import Fraction as F
from math import comb,lcm
from functools import lru_cache
from pathlib import Path
import json,hashlib

@lru_cache(None)
def t_interval(m,s,signed,J=96):
 N=3*m-1 if signed else 3*m
 ps=[F(1)];ds=[F(0)]
 for j in range(1,N+1):
  ps.append(ps[-1]*(j-s)/j)
  ds.append((ds[-1]*(j-s)-ps[-2])/j)
 center=F();radius=F()
 for k in range(N+1):
  a=m+s+k;b=N+1
  beta=F(1,a);harm=F(1,a)
  for ell in range(1,b):beta*=F(ell,a+ell);harm+=F(1,a+ell)
  b0,h0=beta,harm
  coeff=F(1,2**(k+1));p,dp=ps[N-k],ds[N-k]
  for j in range(J):
   if signed:
    t=a/(a+b+j)
    moment=beta*(1-4*t)
    logmoment=beta*(harm-4*t*(harm-1/a+1/(a+b+j)))
   else:moment=beta;logmoment=beta*harm
   center+=coeff*(-dp*moment+p*logmoment)
   beta*=F(b+j,a+b+j);harm+=1/(a+b+j)
   coeff*=F(k+j+1,2*(j+1))
  # All terms j>=J: coefficient ratio decreases and is bounded by rho<1.
  rho=F(k+J+1,2*(J+1));assert rho<1
  tail=coeff/(1-rho)
  radius+=(3 if signed else 1)*tail*b0*(abs(dp)+abs(p)*h0)
 if signed:center*=F(7,3);radius*=F(7,3)
 return center,radius

def Us(q,k):
 us=[c.Q(),c.Q(1)]
 for i in range(1,12):us.append(c.sub(c.mul(c.Q(0,1),us[-1]),us[-2]))
 return c.add(c.scale(us[k%12],q[0]),c.scale(us[(5*k)%12],q[1]))

def error_bounds(m,q,signed,J=96):
 center0=c.Q();radius0=c.Q();center1=c.Q();radius1=c.Q()
 for k in range(3,9):
  U=Us(q,k)
  if U==c.Q():continue
  a,e=t_interval(m,F(k,6),signed,J)
  center0=c.add(center0,c.scale(U,a));radius0=c.add(radius0,c.scale(c.absq(U),e))
  U=c.conj(U)
  center1=c.add(center1,c.scale(U,a));radius1=c.add(radius1,c.scale(c.absq(U),e))
 return c.scale(c.add(c.absq(center0),radius0),F(1,36)),c.scale(c.add(c.absq(center1),radius1),F(1,36)),c.scale(radius0,F(1,36))

def budget(m,q,signed,J=96):
 A,B=c.actual(3*m,m,q);X,Y=c.actual(3*m-1,m,q)
 z,w=(c.Q(4*A-3*X),c.sub(c.scale(B,4),c.scale(Y,3))) if signed else(c.Q(A),B)
 e0,e1,tail=error_bounds(m,q,signed,J)
 C=c.ideal(z,w)
 b=c.scale(c.mul(e0,c.add(c.scale(c.absq(c.conj(z)),6*sum(map(abs,q))),e1)),1/c.ni(C))
 return b,C,tail,e0

rows=[]
for q in [(1,0),(1,-2),(2,-1),(1,1)]:
 m=7
 old,C0,_,_=budget(m,q,False)
 new,C1,tail,e0=budget(m,q,True)
 A,B=c.actual(3*m,m,q);X,Y=c.actual(3*m-1,m,q)
 common=c.ideal(c.Q(A),c.Q(X),B,Y)
 assert c.isum(C0,C1)==c.ideal(c.Q(A),B,c.Q(3*X),c.scale(Y,3))
 J0=c.product_ideal(C0,c.inverse_ideal(common));J1=c.product_ideal(C1,c.inverse_ideal(common))
 assert c.contains(c.isum(J0,J1),3*c.O)
 assert c.ni(c.isum(J0,J1))<=9
 ratio=c.div(new,old)
 # Exact sign checks: no floating-point decision is made.
 improved=c.sign(c.sub(old,new))>0
 tail_small=c.sign(c.sub(c.scale(e0,F(1,10**18)),tail))>0
 rows.append({'q':q,'m':m,'content_ratio_new_over_old':str(c.ni(C1)/c.ni(C0)),
  'shared_excess_content_norm':str(c.ni(c.isum(J0,J1))),
  'new_complete_signed_certificate_smaller':improved,'new_certificate_less_than_one':c.sign(c.sub(new,c.Q(1)))<0,'relative_signed_tail_below_1e-18':tail_small,
  'signed_tail_over_error_bound_Qsqrt3':c.stringify(c.div(tail,e0)),
  'old_certificate_Qsqrt3':c.stringify(old),'new_certificate_Qsqrt3':c.stringify(new),
  'certificate_ratio_Qsqrt3':c.stringify(ratio)})
assert any(r['new_complete_signed_certificate_smaller'] for r in rows)
# Decimal displays below are bounded by exact rational/field sign decisions.
for row in rows:
 ratio=c.Q(*map(F,row['certificate_ratio_Qsqrt3']))
 lo=F(0);hi=F(2)
 assert c.sign(c.sub(ratio,c.Q(lo)))>0 and c.sign(c.sub(c.Q(hi),ratio))>0
 for _ in range(40):
  mid=(lo+hi)/2
  if c.sign(c.sub(ratio,c.Q(mid)))>0:lo=mid
  else:hi=mid
 row['certificate_ratio_rational_interval']=[str(lo),str(hi)]
assert not any(r['new_certificate_less_than_one'] for r in rows)
out={'status':'pass','method':'Exact rational beta series; rigorous geometric tail, J=96. Bounds the original complete integral including 1/(1+u).','cases':rows,
 'warning':'Finite exact paid comparisons, not an asymptotic content estimate or a winning certificate for the conjecture.'}
Path(__file__).with_name('signed-budget-checks.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':'pass','cases':[{k:v for k,v in x.items() if 'Qsqrt3' not in k} for x in rows]},ensure_ascii=False,indent=2))
