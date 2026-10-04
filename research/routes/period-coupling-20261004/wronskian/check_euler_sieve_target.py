#!/usr/bin/env python3
"""Small exact Fricke/local-source checks, independent of frozen checkers."""
import sympy as s
import json
from math import prod
T,q,rho=s.symbols('t q rho',real=True)
x=(1-T*T)/3
r=s.sqrt((1-x)*(1+3*x));ss=T*s.sqrt(1+x);w=r*ss
R=(1-x)*r;z=(1-3*x*x-w)/2;h=(5-9*x*x+3*w)/8;R4=R/h
S=(1+x)*ss/R;y=(1-S)/8;t4=z*z
mu=x*(1+x)*(1-3*x)/(1-x)**2
ap=3*s.diff(y,T)-4*rho*s.sqrt(3)*s.diff(t4,T)/R4
a0=s.simplify(ap.subs(T,0));h1=s.simplify(-s.Rational(2,3)*a0)
assert a0==2*rho-s.Rational(3,4)
assert h1==s.Rational(1,2)-4*rho/3
xx=s.symbols('x')
p=(3*xx**3-9*xx**2-3*xx+1)/(xx*(xx-1)*(xx+1)*(3*xx-1))
qq=36*xx*(xx+1)/((xx-1)**2*(3*xx-1)*(3*xx+1)**2)
pT=s.factor(p.subs(xx,x)*s.diff(x,T)-s.diff(x,T,2)/s.diff(x,T))
qT=s.factor(qq.subs(xx,x)*s.diff(x,T)**2)
assert s.limit(T*pT,T,0)==1
assert s.limit(qT,T,0)==-4
assert s.simplify(s.limit(T*s.diff(x,T)*ap/mu,T,0))==h1
# Eta S-transform prefactors, before replacing zeta=-1/(24*tau).
Fpref=s.Rational(4)**5/(s.Rational(8)**2*s.Rational(2)**2)
Xpref=s.Rational(12)*s.Rational(2)**2/(s.Rational(6)**2*s.Rational(4))
assert Fpref==4 and Xpref==s.Rational(1,3)
def eta(e,N):
 a=s.Integer(1)
 for d,v in e.items():
  for k in range(1,N//d+1):a=s.series(a*(1-q**(d*k))**v,q,0,N+1).removeO()
 return s.expand(a)
A=eta({2:-4,4:10,8:-4},8)
X=eta({2:4,4:-2,6:-4,12:2},10)/3
tq=s.series(2*q*s.sqrt((1-3*X)/(4*q*q)),q,0,8).removeO()
assert A.coeff(q,0)==1 and A.coeff(q,1)==0 and A.coeff(q,2)==4
assert X.coeff(q,0)==s.Rational(1,3) and X.coeff(q,2)==-s.Rational(4,3)
assert tq.coeff(q,1)==2
b1=s.expand(2*h1);assert b1==1-8*rho/3
examples=[]
for primes in [[],[11],[11,13]]:
 P=prod(primes);divs=[1]
 for p0 in primes:divs += [d*p0 for d in divs[:]]
 C=s.symbols('C');const=0;linear=0
 for d in divs:
  omega=sum(d%p0==0 for p0 in primes)
  mob=(-1)**omega;chi=1 if d%4==1 else -1
  wt=s.Rational(mob*chi,d*d)
  const+=wt*d*C
  if P//d==1:linear+=wt*d*b1
 eps=prod(1 if p0%4==1 else -1 for p0 in primes)
 expected=s.Rational((-1)**len(primes)*eps,P)*b1
 assert s.simplify(linear-expected)==0
 assert s.simplify(const-C*prod(1-s.Rational(1 if p0%4==1 else -1,p0) for p0 in primes))==0
 examples.append({'P':P,'q_star_linear_coefficient':str(s.factor(linear)),'constant':str(s.factor(const)),'actual_ramification':2*P})
res={'Abel_source_a0':str(a0),'H_target_t_linear':str(h1),'H_target_Q_linear':str(b1),'F_Frike_prefactor':'i/(6 tau)','A_Q':str(A),'x_Q':str(X),'t_Q':str(tq),'transformed_p_residue':1,'transformed_q_constant':-4,'examples':examples,'all_assertions_pass':True}
print(json.dumps(res,indent=2,ensure_ascii=False))
