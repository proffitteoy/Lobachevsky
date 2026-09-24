#!/usr/bin/env python3
"""End-to-end rereading of all 35 models and all selected subdivided certificates.
Symbolic identities and rational bounds are exact. mpmath checks are diagnostics.
"""
import json,math,platform
from pathlib import Path
from fractions import Fraction as F
import sympy as sp
import mpmath as mp
import cancellation_refinement as cr
from subdivision_bound import subdivided,positive_moments,log_interval
from arithmetic_audit import audit_one
ROOT=Path(__file__).resolve().parent
mp.mp.dps=110

def rat(x):
 x=F(x);return mp.mpf(x.numerator)/x.denominator

def sources():
 return sorted((cr.BASE/'results').glob('N*_n*_m*.json'))+sorted((ROOT/'extension_inputs').glob('N*_n*_m*.json'))

def det_descent(field,data):
 f=field;r=f.r;n=data['model']['n'];m=data['model']['m'];s=n-2*m;d=r*s
 det=cr.anp(f,data['model']['auxiliary_determinant_power_basis_descending']);W=f.one
 for a in f.I:W*=f.u[a]
 for i,a in enumerate(f.I):
  for b in f.I[i+1:]:W*=f.v[b]-f.v[a]
 value=det/W**s;assert value and len(value.to_list())==1
 for b in f.I:
  perm=[];sgn=1
  for a in f.I:
   c=(a*b)%f.N
   if 2*c>f.N:c=f.N-c;sgn=-sgn
   perm.append(f.I.index(c))
  sgn*=(-1)**sum(perm[i]>perm[j] for i in range(r) for j in range(i+1,r))
  sd=f.zero
  for c in det.to_list():
   cc=cr.fraction(c);sd=sd*f.v[b]+f.rational(cc.numerator,cc.denominator)
  assert sd==f.rational(sgn**s)*det/f.u[b]**d
 return {'N':f.N,'n':n,'m':m,'s':s,'normalizing_factor_W_N':f.serial(W),
  'normalized_auxiliary_determinant_rational':str(cr.fraction(value.to_list()[0])),
  'exact_Galois_covariance_checked_for_b':f.I,'exact_rational_descent':True}

def main():
 certs={(x['N'],x['n'],x['m']):x for x in json.loads((ROOT/'SUBDIVIDED_LEVEL_3.json').read_text())}
 cache={};records=[];descent=[];arithmetic=[]
 for p in sources():
  data=json.loads(p.read_text());N=data['N'];n=data['model']['n'];m=data['model']['m'];M=data['model']['M']
  f=cache.setdefault(N,cr.RealCyclotomic(N));r=f.r;Z=f.zero
  # Independent full Taylor and endpoint verification from stored coefficients.
  P0=[[cr.anp(f,c) for c in poly] for poly in data['model']['P0']]
  P=[[[cr.anp(f,c) for c in poly] for poly in fam] for fam in data['model']['P']]
  for ell in range(r):
   rem=[Z]*M;assert sum(P0[ell],Z)==Z
   for a,pa in enumerate(P[ell]):
    assert sum(pa,Z)==(f.one if a==ell else Z)
    h=[f.coeff(f.I[a],k) for k in range(M)];v=f.conv(pa,h,M)
    rem=[x+y for x,y in zip(rem,v)]
   for k in range(M):assert rem[k]+(P0[ell][k] if k<=n else Z)==Z
  # Recompute the subdivided rational certificate, with no numerical period input.
  model=subdivided(f,data,3);stored=certs[N,n,m]['best_certificate'];new=cr.score(stored['rows'],model)
  assert new==stored
  a=audit_one(p);arithmetic.append(a);descent.append(det_descent(f,data))
  lambdas=[mp.im(mp.polylog(2,mp.exp(2j*mp.pi*a/N)))/2 for a in f.I]
  ratio=mp.mpf(0)
  for q,b in zip(stored['rows'],stored['row_bounds']):
   value=abs(sum(c*v for c,v in zip(q,lambdas)));bound=rat(b)
   assert value<=bound;ratio=max(ratio,value/bound)
  # Independent spot checks of moments (not a replacement for the rational proof).
  combined=cr.combine(f,data);d=combined['degree'];k=M-n
  for j in [0,d//2,d]:
   aa=F(1,8);bb=F(2,8);hi=positive_moments(k,m,d,aa,bb)[j]
   fun=lambda t:t**(k-1)*(1-t)**m*(-mp.log(t))*math.comb(d,j)*((t-rat(aa))/(rat(bb)-rat(aa)))**j*((rat(bb)-t)/(rat(bb)-rat(aa)))**(d-j)
   v=mp.quad(fun,[rat(aa),rat(bb)]);assert abs(v-rat(hi))<mp.mpf('1e-80')
  records.append({'N':N,'n':n,'m':m,'exact_Taylor_and_endpoints':True,'rational_bound_recalculated':True,
   'integral_lift_Smith_audit':True,'rational_determinant_descent':True,'numerical_bound_sanity_check':True,
   'numerical_moment_spot_checks':3,'actual_to_bound_ratio_diagnostic':str(ratio)})
  print(N,n,m,'verified',flush=True)
 # Exact interval formulas rigorously enclose log; numerical comparison uses a slack.
 for x in [F(1,8),F(3,8),F(5,8),F(7,8),F(1)]:
  lo,hi=log_interval(x);assert rat(lo)-mp.mpf('1e-100')<=mp.log(rat(x))<=rat(hi)+mp.mpf('1e-100')
 (ROOT/'DETERMINANT_DESCENT.json').write_text(json.dumps(descent,indent=2),encoding='utf-8')
 (ROOT/'ARITHMETIC_ALL_35.json').write_text(json.dumps(arithmetic,indent=2),encoding='utf-8')
 report={'all_passed':True,'record_count':len(records),'records':records,
  'environment':{'python':platform.python_version(),'sympy':sp.__version__,'mpmath':mp.__version__,'mpmath_dps':mp.mp.dps},
  'exact_proofs_location':'ARITHMETIC_AND_NORMALITY_ZH.md',
  'not_proved':['Milnor B','score tends to zero','normality for s growing with m','an explicit uniform threshold m0','global optimality of selected integer bases']}
 (ROOT/'VERIFICATION_ALL.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
 print('ALL',len(records),'PASS',flush=True)
if __name__=='__main__':main()
