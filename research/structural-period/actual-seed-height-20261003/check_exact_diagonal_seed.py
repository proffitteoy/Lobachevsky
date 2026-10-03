#!/usr/bin/env python3
"""Exact universal rational seed reduction of original first-active tails."""
from pathlib import Path
from fractions import Fraction as F
from math import comb,prod,factorial,gcd
import json
ROOT=Path(__file__).resolve().parent

def rising(x,k):return prod((x+i for i in range(k)),start=F(1))
def falling(x,k):return prod((x-i for i in range(k)),start=F(1))
def R(l,delta,x):
 z=x*0
 for j in range(4*l+delta+1):
  shift=falling(3*x-delta,l-j) if j<=l else 1/rising(3*x-delta+1,j-l)
  z+=factorial(delta)*rising(7*x-delta+1,3*l+j)*shift/(factorial(4*l+delta-j)*rising(4*x-delta+1,j))
 return z
# Dual rational arithmetic differentiates the same finite sum exactly.
class D:
 def __init__(self,v,d=0):self.v=F(v);self.d=F(d)
 def __add__(a,b):
  if not isinstance(b,D):b=D(b)
  return D(a.v+b.v,a.d+b.d)
 __radd__=__add__
 def __neg__(a):return D(-a.v,-a.d)
 def __sub__(a,b):return a+-b
 def __rsub__(a,b):return -a+b
 def __mul__(a,b):
  if not isinstance(b,D):b=D(b)
  return D(a.v*b.v,a.d*b.v+a.v*b.d)
 __rmul__=__mul__
 def __truediv__(a,b):
  if not isinstance(b,D):b=D(b)
  return D(a.v/b.v,(a.d*b.v-a.v*b.d)/(b.v*b.v))
 def __rtruediv__(a,b):return D(b)/a

def mod(v,n):return v.numerator*pow(v.denominator,-1,n)%n
def prime(p):return p>1 and all(p%d for d in range(2,int(p**.5)+1))
def tail(m,a):return sum(comb(3*m,k-m)*comb(3*m+k,3*m) for k in range(max(a,m),4*m+1))
def term(m,a):return comb(3*m,a-m)*comb(3*m+a,3*m)
counts={'exact_finite_sum_identity':0,'mod_p_reduction':0,'mod_p2_derivative':0};examples=[]
# Moderate exact original objects; these checks do not assert first-active q existence for every t.
for M,r in [(10,2),(12,2),(14,3),(16,4),(18,3)]:
 h=M//2
 for t in range(1,r+1):
  for m in range(1,13):
   T=4*h*m+r
   for p in range(T//(t+1)+1,T//t+1):
    if not prime(p) or gcd(p,4*h)>1:continue
    a=(t*p-r+h-1)//h;n=(a+3)//4;delta=4*n-a;l=m-n
    if not(0<=l and 3*m+a<p):continue
    f=tail(m,a);base=term(n,a)
    assert R(l,delta,F(n))*base==f;counts['exact_finite_sum_identity']+=1
    b=(r-t*p)%(4*h);c=F(b-r,4*h)
    assert delta==b//h and F(n)==c+F(t*p,4*h)
    u=R(l,delta,D(c,1));q=u.v;dq=u.d
    assert gcd(q.denominator*dq.denominator*base,p)==1
    assert mod(q,p)==f*pow(base,-1,p)%p;counts['mod_p_reduction']+=1
    q2=q+F(t*p,4*h)*dq
    assert mod(q2,p*p)==f*pow(base,-1,p*p)%(p*p);counts['mod_p2_derivative']+=1
    if M==18 and t==3 and m==12:examples.append({'M':M,'t':t,'m':m,'p':p,'ell':l,'delta':delta,'c':str(c),'R':str(q),'R_prime':str(dq),'tail_mod_p2':f%(p*p)})
# Published actual nonunit-normalizer example.
M,h,r,t,m,p=18,9,3,3,19,193;a=(t*p-r+h-1)//h;n=(a+3)//4;d=4*n-a;l=m-n;c=F(((r-t*p)%(4*h))-r,4*h)
u=R(l,d,D(c,1));base=term(n,a);f=tail(m,a)
assert mod(u.v,p)==f*pow(base,-1,p)%p
assert mod(u.v+F(t*p,4*h)*u.d,p*p)==f*pow(base,-1,p*p)%(p*p)
example={'M':M,'m':m,'p':p,'t':t,'a':a,'n':n,'ell':l,'delta':d,'c':str(c),'R':str(u.v),'R_prime':str(u.d),'base_mod_p2':base%(p*p),'tail_mod_p2':f%(p*p)}
out={'status':'PASS','counts':counts,'published_actual_example':example,'sample_rows':examples,'scope':'Exact finite identities and first two p-adic layers of original tails, no pointwise asymptotic inferred.'}
(ROOT/'exact-diagonal-seed-result.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
