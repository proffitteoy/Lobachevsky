#!/usr/bin/env python3
"""Exact implementation checks. Finite cases are NOT an asymptotic proof."""
import json
from pathlib import Path
from math import comb,gcd,prod
from functools import lru_cache
import sympy as s
ROOT=Path(__file__).resolve().parent
m,k,z=s.symbols('m k z')
COUNTS={x:0 for x in ['symbolic_source_leading','symbolic_g_first_order','interval_endpoints','rational_cutoff_classes','boundary_units','weighted_states','p2_integer_domination','circular_weight_identity','branch_factor_lifts','p2_all_branch_domination','both_weights_zero','one_weight_zero','norm_exception_branches']}
DATA={e:json.loads((ROOT/f'telescoper_e{e}.json').read_text()) for e in (0,1)}
def coeffs(expr):return [int(v) for v in s.Poly(expr,m).all_coeffs()]
for e,d in DATA.items():
 P=[s.sympify(t) for t in d['P']];Q=sum(s.sympify(t)*k**j for j,t in enumerate(d['Q']))
 bn=s.Poly(-(k-m)*(k-e)*Q,m);bd=s.Poly(s.prod(4*m-k+v for v in range(1,9))*P[2],m)
 assert bn.degree()==bd.degree()-1
 assert s.cancel(bn.LC()/bd.LC())==s.Rational(2921161,786432)*(k-e)
 COUNTS['symbolic_source_leading']+=1
 gn=s.Poly((k-m)*s.prod(3*m+k+v-e for v in range(1,4)),m)
 gd=s.Poly(s.prod(4*m-k+v for v in range(1,5)),m)
 assert gn.LC()/gd.LC()==-s.Rational(27,256)
 assert s.expand(gn.nth(3)/gn.LC()-gd.nth(3)/gd.LC())==k-e-s.Rational(1,2)
 COUNTS['symbolic_g_first_order']+=1
 d['Pc']=[coeffs(x) for x in P];d['Qc']=[coeffs(s.sympify(x)) for x in d['Q']]
def peval(c,x):
 y=0
 for a in c:y=y*x+a
 return y
@lru_cache(None)
def polynomials(e,mm):
 d=DATA[e];return [peval(c,mm) for c in d['Pc']],[peval(c,mm) for c in d['Qc']]
@lru_cache(None)
def tails(e,mm):
 a=[comb(3*mm,j)*comb(4*mm+j-e,3*mm) for j in range(3*mm+1)];out=[0]*(3*mm+2)
 for j in range(3*mm,-1,-1):out[j]=out[j+1]+a[j]
 return out
def tail(e,mm,aa):return tails(e,mm)[max(0,aa-mm)] if aa<=4*mm else 0
def term(e,mm,aa):return comb(3*mm,aa-mm)*comb(3*mm+aa-e,3*mm)
def ceildiv(a,b):return -((-a)//b)
def bf(e,mm,aa,p):
 P,Q=polynomials(e,mm);den=P[2]*prod(4*mm-aa+v for v in range(1,9))
 if den%p==0:return None
 return -(aa-mm)*(aa-e)*peval(Q[::-1],aa)*pow(den,-1,p)%p
def mat(e,mm,aa,p):
 P,_=polynomials(e,mm)
 if P[2]%p==0:return None
 rhos=[]
 for a in aa:
  b,bn=bf(e,mm,a,p),bf(e,mm+1,a,p)
  den=prod(4*mm-a+v for v in range(1,5))
  if b in (None,0) or bn is None or den%p==0:return None
  gn=(a-mm)*prod(3*mm+a+v-e for v in range(1,4))
  rhos.append(bn*pow(b,-1,p)*gn*pow(den,-1,p)%p)
 iv=pow(P[2],-1,p)
 return [[0,1,0,0],[-P[0]*iv%p,-P[1]*iv%p,1,1],[0,0,rhos[0],0],[0,0,0,rhos[1]]]
def mv(A,v,p):return [sum(x*y for x,y in zip(row,v))%p for row in A]
Ms=(10,12,14,16,18,20,24)
for M in Ms:
 h=M//2;r=int(s.totient(M))//2
 for p in s.primerange(7,500):
  p=int(p)
  if M%p==0:continue
  lo=max(1,ceildiv(2*p-r,4*h));hi=ceildiv(3*p-r,4*h)-1
  aa=[ceildiv(t*p-r,h) for t in (1,2)]
  ss=[(r-t*p)%h for t in (1,2)];kk=[s.Rational(c-r,h) for c in ss]
  assert kk[0]!=kk[1] and all(c not in (0,1) for c in kk)
  assert all((int(h*a)-(t*p+c-r))==0 for t,a,c in zip((1,2),aa,ss))
  assert all((a*h-(c-r))%p==0 for a,c in zip(aa,ss));COUNTS['rational_cutoff_classes']+=1
  for nn in range(max(1,lo-1),hi+2):
   T=4*h*nn+r
   assert (lo<=nn<=hi)==(T<3*p and 2*p<=T);COUNTS['interval_endpoints']+=1
  for nn in range(lo,hi+1):
   assert p*p>4*h*nn+r
   if not all(nn<a<=4*nn and 3*nn+a<p for a in aa):continue
   for e in (0,1):
    assert all(term(e,nn,a)%p for a in aa);COUNTS['boundary_units']+=2
    MT=mat(e,nn,aa,p)
    if MT is None or not all(nn+1<a<=4*(nn+1) for a in aa):continue
    for wa,wb in ((1,1),(2,-3),(0,1),(1,0),(p,1)):
     def W(n):return wa*tail(e,n,aa[0])+wb*tail(e,n,aa[1])
     state=[W(nn)%p,W(nn+1)%p,wa*bf(e,nn,aa[0],p)*term(e,nn,aa[0])%p,wb*bf(e,nn,aa[1],p)*term(e,nn,aa[1])%p]
     nxt=[W(nn+1)%p,W(nn+2)%p,wa*bf(e,nn+1,aa[0],p)*term(e,nn+1,aa[0])%p,wb*bf(e,nn+1,aa[1],p)*term(e,nn+1,aa[1])%p]
     assert any(state[2:]) and mv(MT,state,p)==nxt
     COUNTS['weighted_states']+=1
   for wa,wb in ((1,1),(2,-3),(0,1),(1,0),(p,1),(p,p),(0,0)):
    ws=[wa*tail(e,nn,aa[0])+wb*tail(e,nn,aa[1]) for e in (0,1)]
    tau=lambda x:int(x%p==0)+int(x%(p*p)==0)
    if p!=7:assert abs(tau(7*ws[1])-tau(ws[0]))<=2*sum(x%p==0 for x in ws)
    COUNTS['p2_integer_domination']+=1
# Genuine real-cyclotomic branches, including extension residue fields and mod-p^2 lifts.
def rempoly(a,f,mod=None):
 q=s.rem(s.Poly(a,z),s.Poly(f,z)).as_expr()
 if mod is None:return s.expand(q)
 return s.Poly(q,z).trunc(mod).as_expr()
def theta_field(M):
 w=s.symbols('w')
 F=s.Poly(s.resultant(s.cyclotomic_poly(M,w),w*w-z*w+1,w),z).sqf_part().monic().as_expr()
 sine=[s.Integer(0),s.Integer(1)]
 for i in range(1,M):sine.append(rempoly(z*sine[-1]-sine[-2],F))
 assert sine[M]==0
 return F,sine
def nonzero_mod(x,f,p):return rempoly(x,f,p)!=0
for M in (10,12,16,18):
 F,sine=theta_field(M);h=M//2;r=s.degree(F,z);I=[a for a in range(1,h) if gcd(a,M)==1]
 qs=[(0,)*len(I),(1,)+(0,)*(len(I)-1),(13,)+(0,)*(len(I)-1),tuple(1 for _ in I),tuple((-1)**i for i in range(len(I)))]
 def U(t,q):return rempoly(sum(c*sine[(a*t)%M] for a,c in zip(I,q)),F)
 for nn in range(1,9):
  T=4*h*nn+int(r)
  for p in s.primerange(T//3+1,T//2+1):
   p=int(p)
   if M%p==0:continue
   aa=[ceildiv(t*p-int(r),h) for t in (1,2)]
   branches=[]
   factors=s.factor_list(F, modulus=p)[1]
   for ff,mult in factors:
    assert mult==1
    f=s.Poly(ff,z).monic().as_expr();g,R=s.div(F,f,z);E=s.expand(R/p)
    assert all(c.q==1 for c in s.Poly(E,z).all_coeffs())
    inv=s.invert(g,f,domain=s.GF(p));delta=s.rem(s.Poly(E*inv,z,modulus=p),s.Poly(f,z,modulus=p)).as_expr()
    lift=s.expand(f+p*delta)
    assert rempoly(F,lift,p*p)==0;branches.append((f,lift,s.degree(f,z)))
    COUNTS['branch_factor_lifts']+=1
   assert sum(d for f,lf,d in branches)==r
   for q in qs:
    A=4*U(1,q);B=U(2,q)
    ws=[rempoly(A*tail(e,nn,aa[0])+B*tail(e,nn,aa[1]),F) for e in (0,1)]
    theta_p=rempoly(sine[(p+1)%M]-sine[(p-1)%M],F)
    for e in (0,1):
     direct=rempoly(4*U(p,q)*tail(e,nn,aa[0])+U(2*p,q)*tail(e,nn,aa[1]),F)
     transformed=rempoly(sine[p%M]*ws[e].subs(z,theta_p),F)
     assert direct==transformed;COUNTS['circular_weight_identity']+=1
    if A==0 and B==0:COUNTS['both_weights_zero']+=1
    if (A==0)!=(B==0):COUNTS['one_weight_zero']+=1
    for f,lf,d in branches:
     tau=lambda x:int(not nonzero_mod(x,f,p))+int(not nonzero_mod(x,lf,p*p))
     diff=abs(tau(7*ws[1])-tau(ws[0]))
     assert diff<=2
     if p!=7:assert diff<=2*sum(not nonzero_mod(x,f,p) for x in ws)
     if A==0 and B==0:assert diff==0
     if (A!=0 and not nonzero_mod(A,f,p)) or (B!=0 and not nonzero_mod(B,f,p)):COUNTS['norm_exception_branches']+=1
     COUNTS['p2_all_branch_domination']+=1
out={'status':'passed','scope':'symbolic leading terms and finite exact recurrence/arithmetic replay only, not a prime-density argument','counts':COUNTS,'conductors_modular':Ms,'prime_ceiling_modular':500,'branch_conductors':[10,12,16,18],'branch_m_ceiling':8}
(ROOT/'second-band-checks.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
