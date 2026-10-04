#!/usr/bin/env python3
"""Exact finite tensor-Jacobi Schur audit over Z[sqrt(3)]."""
from __future__ import annotations
from fractions import Fraction as F
from functools import lru_cache
from math import comb,gcd,lcm,log
from itertools import combinations_with_replacement
import argparse,json,time,platform,sys,hashlib
if hasattr(sys, "set_int_max_str_digits"):
 sys.set_int_max_str_digits(0)
Z=(0,0); ONE=(1,0)
def add(x,y): return (x[0]+y[0],x[1]+y[1])
def neg(x): return (-x[0],-x[1])
def sub(x,y): return (x[0]-y[0],x[1]-y[1])
def mul(x,y): return (x[0]*y[0]+3*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def scale(x,c): return (x[0]*c,x[1]*c)
def norm(x):return x[0]*x[0]-3*x[1]*x[1]
def divexact(x,y):
 d=norm(y)
 if not d:raise ZeroDivisionError("zero algebraic pivot")
 a=x[0]*y[0]-3*x[1]*y[1];b=x[1]*y[0]-x[0]*y[1]
 if a%d or b%d:raise ArithmeticError("non-exact Bareiss division")
 return a//d,b//d
def det(A):
 A=[list(row) for row in A];n=len(A);last=ONE;sign=1
 if not n:return ONE
 for k in range(n-1):
  if A[k][k]==Z:
   j=next((j for j in range(k+1,n) if A[j][k]!=Z),None)
   if j is None:return Z
   A[k],A[j]=A[j],A[k];sign=-sign
  pivot=A[k][k]
  for i in range(k+1,n):
   for j in range(k+1,n):
    A[i][j]=divexact(sub(mul(pivot,A[i][j]),mul(A[i][k],A[k][j])),last)
   A[i][k]=Z
  last=pivot
 return scale(A[-1][-1],sign)
def leg(n):return {j:(-1)**(n+j)*comb(n,j)*comb(n+j,j) for j in range(n+1)}
def tensor(a,b):return {(i,j):v*w for i,v in leg(a).items() for j,w in leg(b).items()}
def trace(P):
 out={}
 for (i,j),v in P.items():
  key=(i-j,0) if i>=j else (0,j-i)
  out[key]=out.get(key,0)+v
 return {key:v for key,v in out.items() if v}
def correction(a,b):
 P=tensor(a,b);g=trace(P)
 for key,v in P.items():g[key]=g.get(key,0)-v
 return {key:v for key,v in g.items() if v}
def alpha(n,source):
 # U_(n-1)(+/-sqrt(3)/2), 12-periodic
 seq=[(0,0),(1,0),(0,1),(2,0),(0,1),(1,0),(0,0),(-1,0),(0,-1),(-2,0),(0,-1),(-1,0)]
 x=seq[n%12]
 return x if source==1 else scale(x,(-1)**(n-1))
@lru_cache(None)
def harmonic(n,p,source):
 a=b=F(0)
 for j in range(1,n+1):
  x,y=alpha(j,source);a+=F(x,j**p);b+=F(y,j**p)
 return a,b

def finite_moment(i,j,q):
 # Monomials u^i v^j, u=x^12,v=y^12. Full integral = finite + xi_q [i=j].
 ans=(F(0),F(0))
 for source,qi in zip((1,5),q):
  if not qi:continue
  shift=0 if qi>0 else 6
  r,s=12*i+shift,12*j+shift
  if r==s:one=scale(harmonic(r,2,source),-qi)
  else:one=scale(sub(harmonic(s,1,source),harmonic(r,1,source)),F(qi,s-r))
  ans=add(ans,one)
 return ans

def primitive_quotient(x,y,scalar):
 assert y!=Z
 a,b=mul(x,(y[0],-y[1]));d=norm(y)*scalar
 if d<0:a,b,d=-a,-b,-d
 g=gcd(gcd(abs(a),abs(b)),d)
 return a//g,b//g,d//g

def den_norm(a,b,d):
 if not(a or b):return 1
 s1=gcd(abs(a),abs(b));s2=abs(a*a-3*b*b)//s1
 return (d//gcd(d,s1))*(d//gcd(d,s2))

def run(k,q):
 start=time.perf_counter();s=2*k+1
 shells=[(i,n-i) for n in (k,k-1) for i in range(1,n)]
 gs=[correction(a,b) for a,b in shells]
 assert len(gs)==2*k-3 and all(gs)
 basis=[{(0,0):1}]+[{(i,0):1} for i in range(1,k+1)]+[{(0,i):1} for i in range(1,k+1)]+gs
 T=24*k+6;L=lcm(*range(1,T+1))**2
 moments={}
 for i in range(2*k+1):
  for j in range(2*k+1-i):
   a,b=finite_moment(i,j,q)
   assert L%a.denominator==0 and L%b.denominator==0
   moments[i,j]=(a.numerator*(L//a.denominator),b.numerator*(L//b.denominator))
 n=len(basis);A=[[Z]*n for _ in range(n)]
 for i in range(n):
  for j in range(i,n):
   x=y=0
   for (a,b),v in basis[i].items():
    for (c,d),w in basis[j].items():
     z,t=moments[a+c,b+d];vw=v*w;x+=vw*z;y+=vw*t
   A[i][j]=A[j][i]=(x,y)
 z=det(A);u=det([row[s:] for row in A[s:]])
 a,b,d=primitive_quotient(z,u,L**s)
 dn=den_norm(a,b,d)
 # Exact common-factor certificate for integer pair Gamma, Delta:
 # x/y/L^s=(x*conj(y))/(N(y)*L^s); common integer gcd removes a first factor.
 return {'k':k,'q':list(q),'boundary_rank':s,'internal_rank':len(gs),'matrix_size':n,
         'log_den_norm':log(dn),'log_den_norm_over_k2':log(dn)/(k*k),
         'den_norm_digits':len(str(dn)),'scalar_denominator_digits':len(str(d)),
         'auxiliary_zero':not(a or b),'a':str(a),'b':str(b),'d':str(d),
         'den_norm':str(dn),
         'exact_sha256':hashlib.sha256(('\n'.join(map(str,(a,b,d,dn)))+'\n').encode('ascii')).hexdigest(),
         'seconds':time.perf_counter()-start}
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--max-k',type=int,default=5);ap.add_argument('--q',default='1,-1');ap.add_argument('--out',required=True)
 args=ap.parse_args();q=tuple(map(int,args.q.split(',')))
 if len(q)!=2 or not any(q):ap.error("q must have two integer components, not both zero")
 if args.max_k<2:ap.error("max-k must be at least 2")
 rows=[]
 for k in range(2,args.max_k+1):
  r=run(k,q);rows.append(r)
  print({key:r[key] for key in ('k','log_den_norm_over_k2','den_norm_digits','seconds')},flush=True)
  with open(args.out,'w') as f:json.dump({'python':platform.python_version(),'arithmetic':'exact integer pairs in Z[sqrt(3)], fraction-free Bareiss, ideal denominator via Smith invariants','rows':rows},f,indent=2)
