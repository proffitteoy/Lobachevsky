#!/usr/bin/env python3
"""Exact arithmetic QA for the actual third-prime band; no density inference.
Reads the pinned, published telescoping certificates without importing checkers.
"""
from pathlib import Path
from math import comb,prod,gcd
from functools import lru_cache
from collections import Counter
import json,hashlib,sympy as s
ROOT=Path(__file__).resolve().parent
m,k,z=s.symbols('m k z');counts=Counter()
def check(name,c):
 assert c,name
 counts[name]+=1
def ceildiv(a,b):return -((-a)//b)
DATA={e:json.loads((ROOT/'input'/f'telescoper_e{e}.json').read_text()) for e in (0,1)}
def coeffs(expr):return [int(v) for v in s.Poly(expr,m).all_coeffs()]
for e,d in DATA.items():
 P=[s.sympify(v) for v in d['P']];Q=sum(s.sympify(v)*k**j for j,v in enumerate(d['Q']))
 bn=s.Poly(-(k-m)*(k-e)*Q,m);bd=s.Poly(s.prod(4*m-k+j for j in range(1,9))*P[2],m)
 check('all_parameter_B_leading',bn.degree()==bd.degree()-1 and s.cancel(bn.LC()/bd.LC())==s.Rational(2921161,786432)*(k-e))
 gn=s.Poly((k-m)*s.prod(3*m+k+j-e for j in range(1,4)),m)
 gd=s.Poly(s.prod(4*m-k+j for j in range(1,5)),m)
 check('all_parameter_boundary_ratio',gn.LC()/gd.LC()==-s.Rational(27,256) and s.expand(gn.nth(3)/gn.LC()-gd.nth(3)/gd.LC())==k-e-s.Rational(1,2))
 d['Pc']=[coeffs(v) for v in P];d['Qc']=[coeffs(s.sympify(v)) for v in d['Q']]
def peval(c,x):
 y=0
 for v in c:y=y*x+v
 return y
@lru_cache(None)
def polys(e,mm):
 d=DATA[e];return [peval(v,mm) for v in d['Pc']],[peval(v,mm) for v in d['Qc']]
@lru_cache(None)
def tails(e,mm):
 terms=[comb(3*mm,j)*comb(4*mm+j-e,3*mm) for j in range(3*mm+1)]
 ans=[0]*(3*mm+2)
 for j in range(3*mm,-1,-1):ans[j]=ans[j+1]+terms[j]
 return ans
def tail(e,mm,aa):return tails(e,mm)[max(0,aa-mm)] if aa<=4*mm else 0
def boundary(e,mm,aa):return comb(3*mm,aa-mm)*comb(3*mm+aa-e,3*mm)
def bf(e,mm,aa,p):
 P,Q=polys(e,mm);den=P[2]*prod(4*mm-aa+j for j in range(1,9))
 return None if den%p==0 else -(aa-mm)*(aa-e)*peval(Q[::-1],aa)*pow(den,-1,p)%p
def matrix(e,mm,aa,p):
 P,_=polys(e,mm)
 if P[2]%p==0:return None
 rr=[]
 for a in aa:
  b,bn=bf(e,mm,a,p),bf(e,mm+1,a,p);den=prod(4*mm-a+j for j in range(1,5))
  if b in (None,0) or bn is None or den%p==0:return None
  rr.append(bn*pow(b,-1,p)*(a-mm)*prod(3*mm+a+j-e for j in range(1,4))*pow(den,-1,p)%p)
 iv=pow(P[2],-1,p)
 return [[0,1,0,0,0],[-P[0]*iv%p,-P[1]*iv%p,1,1,1]]+[[0,0]+[rr[t] if t==j else 0 for j in range(3)] for t in range(3)]

Ms=(14,16,18,20,24,30)
for M in Ms:
 h=M//2;r=int(s.totient(M))//2
 for p in s.primerange(11,300):
  p=int(p)
  if M%p==0:continue
  lo=max(1,ceildiv(3*p-r,4*h));hi=ceildiv(4*p-r,4*h)-1
  aa=[ceildiv(t*p-r,h) for t in (1,2,3)]
  ss=[(r-t*p)%h for t in (1,2,3)];kk=[s.Rational(v-r,h) for v in ss]
  check('distinct_nonresonant_cutoff_classes',len(set(kk))==3 and all(v not in (0,1) for v in kk))
  check('exact_cutoff_reduction',all(h*a==t*p+v-r for t,a,v in zip((1,2,3),aa,ss)))
  for mm in range(max(1,lo-1),hi+2):
   T=4*h*mm+r
   check('exact_swapped_interval',(lo<=mm<=hi)==(3*p<=T<4*p))
  excluded=[]
  for mm in range(lo,hi+1):
   T=4*h*mm+r
   check('second_power_exceeds_cutoff',p*p>T)
   if mm>=aa[0]:excluded.append(mm);continue
   check('three_interior_cutoffs',mm<aa[0]<aa[1]<aa[2]<=4*mm)
   check('all_boundary_factorials_below_p',3*mm+aa[2]<p)
   for e in (0,1):
    for a in aa:check('boundary_padic_unit',boundary(e,mm,a)%p!=0)
    A=matrix(e,mm,aa,p)
    if A is None or mm+1>=aa[0]:continue
    for weights in [(1,1,1),(2,-3,4),(1,0,0),(0,1,0),(0,0,1),(0,1,1),(p,1,1),(p,p,p),(0,0,0)]:
     def W(n):return sum(w*tail(e,n,a) for w,a in zip(weights,aa))
     def V(n):return [W(n)%p,W(n+1)%p]+[w*bf(e,n,a,p)*boundary(e,n,a)%p for w,a in zip(weights,aa)]
     v,vn=V(mm),V(mm+1)
     check('actual_three_source_transfer',[(sum(x*y for x,y in zip(row,v))%p) for row in A]==vn)
   for weights in [(1,1,1),(2,-3,4),(1,0,0),(0,1,0),(0,0,1),(p,p,p),(0,0,0)]:
    ww=[sum(w*tail(e,mm,a) for w,a in zip(weights,aa)) for e in (0,1)]
    tau=lambda x:int(x%p==0)+int(x%(p*p)==0)
    check('truncated_second_layer_support',abs(tau(7*ww[1])-tau(ww[0]))<=2*sum(x%p==0 for x in ww))
  check('only_one_upper_endpoint_exception',len(excluded)<=1 and all(mm==aa[0] for mm in excluded))

# Actual circular weights and every residue-field branch, including p^2.
def rem(a,F,mod=None):
 q=s.rem(s.Poly(a,z),s.Poly(F,z)).as_expr()
 return s.expand(q) if mod is None else s.Poly(q,z).trunc(mod).as_expr()
def field(M):
 w=s.symbols('w');F=s.Poly(s.resultant(s.cyclotomic_poly(M,w),w*w-z*w+1,w),z).sqf_part().monic().as_expr()
 sine=[s.S(0),s.S(1)]
 for j in range(1,M):sine.append(rem(z*sine[-1]-sine[-2],F))
 check('exact_circular_period',sine[M]==0)
 return F,sine
for M in (14,16,18,20):
 F,sine=field(M);h=M//2;r=s.degree(F,z);inds=[a for a in range(1,h) if gcd(a,M)==1]
 qs=[(0,)*len(inds),(1,)+(0,)*(len(inds)-1),(13,)+(0,)*(len(inds)-1),tuple((-1)**j for j in range(len(inds)))]
 if M==18:qs.append((1,-1,1))
 def U(t,q):return rem(sum(v*sine[(a*t)%M] for a,v in zip(inds,q)),F)
 if M==18:
  check('new_actual_direction_at_third_band',U(1,(1,-1,1))==U(2,(1,-1,1))==0 and U(3,(1,-1,1))==3*(z*z-1))
 for mm in range(1,6):
  T=4*h*mm+int(r)
  for p in s.primerange(T//4+1,T//3+1):
   p=int(p)
   if M%p==0:continue
   aa=[ceildiv(t*p-int(r),h) for t in (1,2,3)]
   branches=[]
   for fac,mult in s.factor_list(F,modulus=p)[1]:
    check('unramified_branch',mult==1)
    f=s.Poly(fac,z).monic().as_expr();g,R=s.div(F,f,z);eps=s.expand(R/p)
    inv=s.invert(g,f,domain=s.GF(p));delta=s.rem(s.Poly(eps*inv,z,modulus=p),s.Poly(f,z,modulus=p)).as_expr()
    lift=s.expand(f+p*delta)
    check('exact_hensel_branch',rem(F,lift,p*p)==0)
    branches.append((f,lift,int(s.degree(f,z))))
   check('all_branches_retained',sum(deg for f,lf,deg in branches)==r)
   theta_p=rem(sine[(p+1)%M]-sine[(p-1)%M],F)
   for q in qs:
    weights=[36*U(1,q),9*U(2,q),4*U(3,q)]
    ww=[rem(sum(w*tail(e,mm,a) for w,a in zip(weights,aa)),F) for e in (0,1)]
    for e in (0,1):
     direct=rem(sum(s.Integer(36//(t*t))*U(t*p,q)*tail(e,mm,a) for t,a in zip((1,2,3),aa)),F)
     check('actual_three_weight_frobenius',direct==rem(sine[p%M]*ww[e].subs(z,theta_p),F))
    for f,lf,deg in branches:
     tau=lambda x:int(rem(x,f,p)==0)+int(rem(x,lf,p*p)==0)
     difference=abs(tau(7*ww[1])-tau(ww[0]))
     check('all_branch_second_layer_support',difference<=2*sum(rem(x,f,p)==0 for x in ww))
     if not any(weights):check('all_zero_weights_have_zero_cost',difference==0)
out={'status':'PASS','counts':dict(counts),'exact_assertions':sum(counts.values()),
 'scope':'Exact actual third-band interval, source-transfer, circular-weight and p^2 branch checks; the infinite average is proved separately.',
 'conductors':Ms,'prime_ceiling_transfer':300,'branch_conductors':[14,16,18,20],'branch_m_ceiling':5,
 'sympy':s.__version__,'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
(ROOT/'third-band-exact-checks.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
