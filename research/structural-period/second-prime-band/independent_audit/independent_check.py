#!/usr/bin/env python3
"""Independent exact audit replay; asymptotics are proved in AUDIT.md, not by scans."""
from pathlib import Path
from math import comb, gcd
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
import json, hashlib
import sympy as s
HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
m,a=s.symbols('m a')
counts={key:0 for key in ['polynomial_certificates','generic_source_leads','generic_boundary_first_coefficients','generic_confluent_identity','confluent_gap_coefficients','interval_equivalences','cutoff_specializations','boundary_units','weighted_state_transitions','quadratic_algebra_state_transitions','inert_extension_state_transitions','split_algebra_state_transitions','actual_all_branch_normalizations','truncated_valuation_costs']}
DATA={}
for e in (0,1):
 d=json.loads((ROOT/f'telescoper_e{e}.json').read_text())
 P=list(map(s.sympify,d['P']))
 Q=sum(s.sympify(v)*a**j for j,v in enumerate(d['Q']))
 lhs=(3*m+a+1-e)*(4*m-a+8)*Q.subs(a,a+1)-(a-m)*(a-e)*Q
 rhs=sum(P[i]*s.rf(3*m+a+1-e,3*i)*s.ff(a-m,i)*s.rf(4*m-a+4*i+1,8-4*i) for i in range(3))
 assert s.Poly(s.expand(lhs-rhs),m,a).is_zero
 counts['polynomial_certificates']+=1
 den=s.prod(4*m-a+j for j in range(1,9))*P[2]
 num=-(a-m)*(a-e)*Q
 np,dp=s.Poly(num,m),s.Poly(den,m)
 assert np.degree()==dp.degree()-1
 lead=s.cancel(np.LC()/dp.LC())
 assert s.expand(lead-s.Rational(2921161,786432)*(a-e))==0
 counts['generic_source_leads']+=1
 gn=s.Poly((a-m)*s.prod(3*m+a+j-e for j in range(1,4)),m)
 gd=s.Poly(s.prod(4*m-a+j for j in range(1,5)),m)
 assert gn.LC()/gd.LC()==-s.Rational(27,256)
 correction=s.cancel(gn.nth(3)/gn.LC()-gd.nth(3)/gd.LC())
 assert s.expand(correction-(a-e-s.Rational(1,2)))==0
 counts['generic_boundary_first_coefficients']+=1
 DATA[e]={'P':[[int(c) for c in s.Poly(v,m).all_coeffs()] for v in P], 'Q':[[int(c) for c in s.Poly(s.sympify(v),m).all_coeffs()] for v in d['Q']]}

v=s.Rational(186623,432); lam=-s.Rational(27,256)
C=s.Matrix([[0,1,0,0],[1,v,1,1],[0,0,lam,0],[0,0,0,lam]])
u1,v1,b1,b2=s.symbols('u1 v1 b1 b2')
C1=s.Matrix([[0,0,0,0],[u1,v1,0,0],[0,0,lam*b1,0],[0,0,0,lam*b2]])
powers=[s.eye(4)]; diffs=[s.zeros(4)]
for n in range(20):
 diffs.append(C*diffs[-1]+C1*powers[-1]);powers.append(C*powers[-1])
pref=s.Rational(46897456405219363125,2251799813685248)
# Subtracting the equal limiting source columns isolates the exact derivative.
for aa,bb,cc in combinations(range(1,11),3):
 ns=[0,2*aa,2*bb,2*cc]
 obs=s.Matrix([[powers[n][0,0],powers[n][0,1],powers[n][0,2],diffs[n][0,3]-diffs[n][0,2]] for n in ns])
 actual=s.expand(obs.det())
 rp=s.Integer(432);rm=-s.Rational(1,432)
 P=lambda z:z*z-v*z-1
 W=s.Matrix([[rp**(2*k),rm**(2*k),lam**(2*k),k*lam**(2*k)] for k in (0,aa,bb,cc)]).det()
 predicted=-2*(b2-b1)*W/((rp-rm)*P(lam)**2)
 assert s.expand(actual-predicted)==0
 assert W<0
 assert not actual.has(u1,v1)
 if (aa,bb,cc)==(1,2,3):
  assert s.expand(actual-pref*(b2-b1))==0
  counts['generic_confluent_identity']+=1
 counts['confluent_gap_coefficients']+=1

def peval(cs,x):
 z=0
 for c in cs:z=z*x+c
 return z
@lru_cache(None)
def coeffs(e,n):
 d=DATA[e]
 return [peval(cs,n) for cs in d['P']], [peval(cs,n) for cs in d['Q']]
@lru_cache(None)
def tail_list(e,n):
 out=[0]*(3*n+2)
 for j in range(3*n,-1,-1):out[j]=out[j+1]+comb(3*n,j)*comb(4*n+j-e,3*n)
 return out
def tail(e,n,aa):
 j=max(0,aa-n)
 return tail_list(e,n)[j] if j<=3*n else 0
def term(e,n,aa):
 return comb(3*n,aa-n)*comb(3*n+aa-e,3*n)
def bf(e,n,aa,p):
 ps,qs=coeffs(e,n); den=ps[2]
 for k in range(1,9):den*=4*n-aa+k
 if den%p==0:return None
 return -(aa-n)*(aa-e)*peval(qs[::-1],aa)*pow(den,-1,p)%p
def rho(e,n,aa,p):
 b,bn=bf(e,n,aa,p),bf(e,n+1,aa,p)
 if b in (None,0) or bn is None:return None
 num=aa-n;den=1
 for j in range(1,4):num*=3*n+aa+j-e
 for j in range(1,5):den*=4*n-aa+j
 if den%p==0:return None
 return bn*pow(b,-1,p)*num*pow(den,-1,p)%p
def ceil(a,b):return -((-a)//b)
def pair_add(z,w):return (z[0]+w[0],z[1]+w[1])
def pair_scale(z,t):return (z[0]*t,z[1]*t)
def pair_mul(z,w):return (z[0]*w[0]+3*z[1]*w[1],z[0]*w[1]+z[1]*w[0])
def pair_mod(z,p):return (z[0]%p,z[1]%p)
def scalar_mv(mat,vec,p):
 return [sum(a*b for a,b in zip(row,vec))%p for row in mat]
def pair_mv(mat,vec,p):
 return [pair_mod((sum(a*b[0] for a,b in zip(row,vec)),sum(a*b[1] for a,b in zip(row,vec))),p) for row in mat]

def all_taus(z,p):
 roots=[t for t in range(p) if (t*t-3)%p==0]
 if not roots:
  return [(int(z[0]%p==0 and z[1]%p==0)+int(z[0]%(p*p)==0 and z[1]%(p*p)==0),2)]
 ans=[]
 for t in roots:
  lift=t+p*((-(t*t-3)//p)*pow(2*t,-1,p)%p)
  w=z[0]+z[1]*lift
  ans.append((int(w%p==0)+int(w%(p*p)==0),1))
 return ans

def uq12(k,q):
 sin=[(0,0),(1,0),(0,1),(2,0),(0,1),(1,0),(0,0),(-1,0),(0,-1),(-2,0),(0,-1),(-1,0)]
 return pair_add(pair_scale(sin[k%12],q[0]),pair_scale(sin[(5*k)%12],q[1]))

for M in (10,12,14,16,18,20,24,30,40):
 h=M//2;r=int(s.totient(M))//2
 for p in s.primerange(11,600):
  p=int(p)
  if M%p==0:continue
  lo=max(1,ceil(2*p-r,4*h));hi=ceil(3*p-r,4*h)-1
  ats=[ceil(t*p-r,h) for t in (1,2)]
  kappas=[F((r-t*p)%h-r,h) for t in (1,2)]
  assert kappas[0]!=kappas[1] and all(k not in (0,1) for k in kappas)
  for aa,k in zip(ats,kappas):
   assert (aa-k.numerator*pow(k.denominator,-1,p))%p==0
   counts['cutoff_specializations']+=1
  for n in range(max(1,lo-1),hi+2):
   assert (lo<=n<=hi)==(2*p<=4*h*n+r<3*p)
   counts['interval_equivalences']+=1
  for n in range(lo,hi+1):
   assert p*p>4*h*n+r
   if not n<ats[0]<ats[1]<=4*n or 3*n+ats[1]>=p:continue
   for e in (0,1):
    for aa in ats:
     assert term(e,n,aa)%p
     counts['boundary_units']+=1
    rs=[rho(e,n,aa,p) for aa in ats]
    if None in rs or not n+1<ats[0]:continue
    ps,_=coeffs(e,n)
    if ps[2]%p==0:continue
    z=pow(ps[2],-1,p)
    mat=[[0,1,0,0],[-ps[0]*z%p,-ps[1]*z%p,1,1],[0,0,rs[0],0],[0,0,0,rs[1]]]
    src=[bf(e,n,aa,p)*term(e,n,aa)%p for aa in ats]
    srcn=[bf(e,n+1,aa,p)*term(e,n+1,aa)%p for aa in ats]
    for w in ((4,3),(1,-1),(0,1),(1,0)):
     obs=lambda nn:sum(wt*tail(e,nn,aa) for wt,aa in zip(w,ats))%p
     vec=[obs(n),obs(n+1),w[0]*src[0]%p,w[1]*src[1]%p]
     nxt=[obs(n+1),obs(n+2),w[0]*srcn[0]%p,w[1]*srcn[1]%p]
     assert scalar_mv(mat,vec,p)==nxt
     counts['weighted_state_transitions']+=1
    if M==12:
     w=((4,0),(0,1))
     obs=lambda nn:pair_mod(pair_add(pair_scale(w[0],tail(e,nn,ats[0])),pair_scale(w[1],tail(e,nn,ats[1]))),p)
     vec=[obs(n),obs(n+1),pair_mod(pair_scale(w[0],src[0]),p),pair_mod(pair_scale(w[1],src[1]),p)]
     nxt=[obs(n+1),obs(n+2),pair_mod(pair_scale(w[0],srcn[0]),p),pair_mod(pair_scale(w[1],srcn[1]),p)]
     assert pair_mv(mat,vec,p)==nxt
     counts['quadratic_algebra_state_transitions']+=1
     counts['inert_extension_state_transitions' if pow(3,(p-1)//2,p)==p-1 else 'split_algebra_state_transitions']+=1
   if M==12:
    for q in ((1,0),(1,1),(1,-1),(0,0),(11,0),(2,-3)):
     W=[];actual=[]
     for e in (0,1):
      ff=[tail(e,n,aa) for aa in ats]
      ww=pair_add(pair_scale(uq12(1,q),4*ff[0]),pair_scale(uq12(2,q),ff[1]))
      ss=pair_add(pair_scale(uq12(p,q),4*ff[0]),pair_scale(uq12(2*p,q),ff[1])) # 4S, a p-adic unit scaling
      sig=1 if p%12 in (1,11) else -1
      up=1 if p%12 in (1,5) else -1
      assert ss==pair_scale((ww[0],sig*ww[1]),up)
      W.append(pair_scale(ww,7 if e else 1));actual.append(pair_scale(ss,7 if e else 1))
     wts=[all_taus(w,p) for w in W];atsv=[all_taus(w,p) for w in actual]
     cost=lambda ts:sum(abs(a[0]-b[0])*a[1] for a,b in zip(ts[0],ts[1]))
     assert cost(wts)==cost(atsv)
     assert cost(wts)<=4
     counts['actual_all_branch_normalizations']+=1
     counts['truncated_valuation_costs']+=1
theta=s.symbols('theta')
minimal=theta**3-3*theta-1
sines=[s.Integer(0),s.Integer(1)]
for j in range(1,18):sines.append(s.rem(theta*sines[-1]-sines[-2],minimal,theta))
for t in (1,2):assert s.rem(sines[t]-sines[(5*t)%18]+sines[(7*t)%18],minimal,theta)==0
counts['nonzero_direction_both_zero_weights']=2
out={'status':'passed','scope':'Exact algebraic certificates and finite implementation checks; no empirical asymptotic inference.','counts':counts,'conductors':[10,12,14,16,18,20,24,30,40],'prime_ceiling':600,'confluent_gap_bound':10,'source_sha256':{str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in [ROOT/'ACTUAL_SECOND_BAND_THEOREM.md',ROOT/'confluent/confluent_short_gap_lemma.md',ROOT/'telescoper_e0.json',ROOT/'telescoper_e1.json']}}
(HERE/'independent-checks.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
