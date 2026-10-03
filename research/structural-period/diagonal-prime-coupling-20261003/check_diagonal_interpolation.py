#!/usr/bin/env python3
"""Exact check of one-value Newton coupling on the original moving prime band."""
from seed_exact import R,D,term,tail,mod
from fractions import Fraction as F
from math import prod,gcd,isqrt,log,lcm
from functools import lru_cache
from pathlib import Path
import json,sys
ROOT=Path(__file__).resolve().parent

def prime(p):return p>=2 and all(p%d for d in range(2,isqrt(p)+1))
def phi(n):return sum(gcd(n,j)==1 for j in range(1,n))
def diffs(v):
 out=[]
 while v:
  out.append(v[0]);v=[v[i+1]-v[i] for i in range(len(v)-1)]
 return out

def evaluate_newton(co,x):
 bs=[F(1)]
 for k in range(1,len(co)):bs.append(bs[-1]*(x-k+1)/k)
 v=sum(a*b for a,b in zip(co,bs));dv=F(0)
 for k in range(1,len(co)):
  dv+=co[k]*sum(F((-1)**(i-1),i)*bs[k-i] for i in range(1,k+1))
 return v,dv
@lru_cache(None)
def prefix(c,d,L):
 vals=[R(j,d,D(c,1)) for j in range(L+1)]
 return tuple(v.v for v in vals),tuple(v.d for v in vals)
def interpolate(c,d,L,x):
 vs,ds=prefix(c,d,L);pv,pd=evaluate_newton(diffs(list(vs)),x);qv,_=evaluate_newton(diffs(list(ds)),x)
 return pv,qv-pd
counts={'simultaneous_prefix_units':0,'same_prime_value_coupling':0,'second_layer_coupling':0,'class_prime_product_divisibility':0,'exact_two_layer_radical_identity':0};rows=[]
for M in [10,12,14,16,18,24]:
 h=M//2;r=phi(M)//2;den=4*h
 for t in range(1,r+1):
  for m in range(4*(t+1),4*(t+1)+4):
   L=m//(t+1);T=den*m+r;classes={}
   for p in range(T//(t+1)+1,T//t+1):
    if not prime(p) or gcd(p,den)>1:continue
    a=(t*p-r+h-1)//h;n=(a+3)//4;d=4*n-a;ell=m-n;w=(r-t*p)%den;c=F(w-r,den);x=m-c
    assert 0<=ell<=L and 3*(n+L)+a<p and n+L<a
    vs,ds=prefix(c,d,L)
    assert all(gcd(v.denominator,p)==1 for v in vs+ds);counts['simultaneous_prefix_units']+=1
    pv,ev=interpolate(c,d,L,x);f=tail(m,a);base=term(n,a)
    assert gcd(base,p)==1 and gcd(pv.denominator*ev.denominator,p)==1
    assert mod(pv,p)==f*pow(base,-1,p)%p;counts['same_prime_value_coupling']+=1
    assert mod(pv+F(t*p,den)*ev,p*p)==f*pow(base,-1,p*p)%(p*p);counts['second_layer_coupling']+=1
    tau=0 if f%p else (1 if f%(p*p) else 2)
    z=classes.setdefault(w,{'P':pv,'E':ev,'primes':[],'product':1})
    assert z['P']==pv and z['E']==ev
    z['primes'].append([p,tau]);z['product']*=p**tau
   for w,z in classes.items():
    if z['P']:
     assert z['P'].numerator**2%z['product']==0;counts['class_prime_product_divisibility']+=1
     clear=lcm(z['P'].denominator,z['E'].denominator);N=int(clear*z['P']);W=int(clear*z['E'])
     first=[p for p,tau in z['primes'] if N%p==0]
     partial_derivative=0
     for p in first:
      v=0;k=abs(N)
      while k%p==0:v+=1;k//=p
      partial_derivative+=v*(N//p)
     J=den*partial_derivative+t*W
     assert all(gcd(clear,p)==1 for p,tau in z['primes'])
     radical_formula=prod(first)*prod(p for p in first if J%p==0)
     assert radical_formula==z['product'];counts['exact_two_layer_radical_identity']+=1
    rows.append({'M':M,'t':t,'m':m,'L':L,'omega':w,'P_numerator':str(z['P'].numerator),'P_denominator':str(z['P'].denominator),'P_nonzero':bool(z['P']),'primes_and_truncated_valuations':z['primes'],'actual_product':str(z['product'])})
# A bounded diagnostic of the resulting certified height budget, not an asymptotic fit.
budgets=[]
M,h,r,t=18,9,3,3;den=4*h;ws=sorted({(r-t*u)%den for u in range(den) if gcd(u,den)==1})
for m in [16,20,24,32]:
 L=m//(t+1);H=[]
 for w in ws:
  c=F(w-r,den);pv,_=interpolate(c,w//h,L,m-c);H.append(abs(pv.numerator));assert pv
 budgets.append({'m':m,'L':L,'class_count':len(H),'log_interpolation_defect_upper_over_m':2*r*sum(log(x) for x in H)/m,'first_band_growth_rate':8*r*h/(t*(t+1)),'needed_defect_rate_below':8*r*h/(t*(t+1))-log(4096),'all_class_interpolants_nonzero':True})
out={'status':'PASS','counts':counts,'rows':rows,'bounded_M18_budget_diagnostic':budgets,'scope':'Exact one-value diagonal coupling and conditional product divisibility; nonzero values and favorable linear constants are not proved uniformly.'}
summary={k:v for k,v in out.items() if k!='rows'}
summary.update({'classes_checked':len(rows),'zero_interpolants':sum(not x['P_nonzero'] for x in rows),'full_rows_included':False,'full_rows_regeneration':'python check_diagonal_interpolation.py --full'})
if '--full' in sys.argv:(ROOT/'diagonal-interpolation-full.json').write_text(json.dumps(out,indent=2)+'\n')
(ROOT/'diagonal-interpolation-results.json').write_text(json.dumps(summary,indent=2)+'\n');print(json.dumps(summary,indent=2))
