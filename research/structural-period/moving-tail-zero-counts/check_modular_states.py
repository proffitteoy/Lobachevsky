#!/usr/bin/env python3
"""Exact finite replay of swapped intervals, boundary units, transfer states and p^2 costs.
This is an implementation check; the asymptotic argument is in the proof document.
"""
import json, sympy as s
from functools import lru_cache
from fractions import Fraction
from math import comb
from pathlib import Path
ROOT=Path(__file__).parent
m,k=s.symbols('m k')
def polycoeff(expr):return [int(x) for x in s.Poly(s.sympify(expr),m).all_coeffs()]
DATA={e:json.loads((ROOT/f'telescoper_e{e}.json').read_text()) for e in (0,1)}
for e,d in DATA.items():
 d['Pc']=[polycoeff(x) for x in d['P']];d['Qc']=[polycoeff(x) for x in d['Q']]
def peval(cs,x):
 y=0
 for c in cs:y=y*x+c
 return y
@lru_cache(None)
def polynomials(e,mm):
 d=DATA[e];return [peval(c,mm) for c in d['Pc']],[peval(c,mm) for c in d['Qc']]
def qeval(q,aa):return peval(q[::-1],aa)
@lru_cache(None)
def tails(e,mm):
 cs=[comb(3*mm,j)*comb(4*mm+j-e,3*mm) for j in range(3*mm+1)]
 out=[0]*(3*mm+2)
 for j in range(3*mm,-1,-1):out[j]=out[j+1]+cs[j]
 return tuple(out)
def tail(e,mm,aa):
 j=max(0,aa-mm)
 return tails(e,mm)[j] if j<=3*mm else 0
def term(e,mm,aa):return comb(3*mm,aa-mm)*comb(3*mm+aa-e,3*mm)
def bfactor(e,mm,aa,p):
 P,Q=polynomials(e,mm);den=P[2]
 for v in range(1,9):den*=4*mm-aa+v
 if den%p==0:return None
 return -(aa-mm)*(aa-e)*qeval(Q,aa)*pow(den,-1,p)%p

def mat(e,mm,aa,p):
 P,Q=polynomials(e,mm)
 if P[2]%p==0:return None
 b=bfactor(e,mm,aa,p);bn=bfactor(e,mm+1,aa,p)
 if b in (None,0) or bn is None:return None
 den=1;num=aa-mm
 for v in range(1,5):den*=4*mm-aa+v
 for v in range(1,4):num*=3*mm+aa+v-e
 if den%p==0:return None
 rho=bn*pow(b,-1,p)*num*pow(den,-1,p)%p
 z=pow(P[2],-1,p)
 return [[0,1,0],[-P[0]*z%p,-P[1]*z%p,1],[0,0,rho]]
def mv(A,v,p):return [sum(a*b for a,b in zip(row,v))%p for row in A]
def mmul(A,B,p):return [[sum(A[i][k]*B[k][j] for k in range(3))%p for j in range(3)] for i in range(3)]
def determinant(A,p=None):
 z=sum(A[0][j]*(A[1][(j+1)%3]*A[2][(j+2)%3]-A[1][(j+2)%3]*A[2][(j+1)%3]) for j in range(3))
 return z if p is None else z%p
# Explicit cyclic expansion above has all positive cyclic terms and negative anticyclic terms.
assert determinant([[1,2,3],[0,1,4],[5,6,0]])==1

def ceildiv(a,b):return -((-a)//b)
counts={'boundary_units':0,'states':0,'interval_equivalences':0,'p2_domination':0,'finite_transfer_determinants':0,'limiting_determinants':0,'old_examples':0}
rows=[]
PR=list(s.primerange(5,1200))
for M in (6,8,12,18,24):
 h=M//2;r=int(s.totient(M))//2
 for p in PR:
  if M%p==0:continue
  lo=max(1,ceildiv(p-r,4*h));hi=ceildiv(2*p-r,4*h)-1
  aa=ceildiv(p-r,h)
  for nn in range(max(1,lo-1),hi+2):
   assert (lo<=nn<=hi)==((4*h*nn+r)/2<p<=4*h*nn+r);counts['interval_equivalences']+=1
  for nn in range(lo,hi+1):
   if not nn<aa<=4*nn or 3*nn+aa>=p:continue # finite small-prime margins; not an asymptotic assumption
   ff=[tail(e,nn,aa) for e in (0,1)]
   taus=[int(z%p==0)+int(z%(p*p)==0) for z in ff]
   assert abs(taus[1]-taus[0])<=2*sum(z%p==0 for z in ff);counts['p2_domination']+=1
   for e in (0,1):
    tt=term(e,nn,aa);assert tt%p;counts['boundary_units']+=1
    A=mat(e,nn,aa,p)
    if A is None or not nn+1<aa<=4*(nn+1):continue
    bf=bfactor(e,nn,aa,p);bn=bfactor(e,nn+1,aa,p)
    state=[tail(e,nn,aa)%p,tail(e,nn+1,aa)%p,bf*tt%p]
    expected=[tail(e,nn+1,aa)%p,tail(e,nn+2,aa)%p,bn*term(e,nn+1,aa)%p]
    assert state[2]!=0
    assert mv(A,state,p)==expected,(M,p,e,nn,state,expected,mv(A,state,p));counts['states']+=1
    # Sparse modular matrix replays, independent of whether this point is a tail zero.
    if nn==lo+2 and hi-lo>=8:
     mats=[mat(e,nn+j,aa,p) for j in range(6)]
     if all(t is not None for t in mats):
      Phi=[[1,0,0],[0,1,0],[0,0,1]];rs={0:[1,0,0]}
      for j,Aa in enumerate(mats,1):
       Phi=mmul(Aa,Phi,p)
       if j in (2,4,6):rs[j]=Phi[0]
      for d1,d2 in ((2,4),(2,6),(4,6)):
       for jj in (d1,d2):assert sum(rs[jj][i]*state[i] for i in range(3))%p==tail(e,nn+jj,aa)%p
       if all(tail(e,nn+j,aa)%p==0 for j in (0,d1,d2)):assert determinant([rs[0],rs[d1],rs[d2]],p)==0
       counts['finite_transfer_determinants']+=1
# Limiting generalized Vandermonde matrices: exact rational nonzero for every tested pair.
lam=[Fraction(432),-Fraction(1,432),-Fraction(27,256)]
for a in range(1,15):
 for b in range(a+1,16):
  D=determinant([[1,1,1],[z**(2*a) for z in lam],[z**(2*b) for z in lam]])
  assert D!=0;counts['limiting_determinants']+=1
for nn,p,aa,sign in ((7,137,23,-1),(24,359,60,1)):
 ff=[tail(e,nn,aa) for e in (0,1)];ts=[int(z%p==0)+int(z%(p*p)==0) for z in ff]
 assert ts[1]-ts[0]==sign;counts['old_examples']+=1
out={'status':'passed','scope':'finite exact checks only; no extrapolated prime density','counts':counts,'conductors':[6,8,12,18,24],'prime_ceiling':1200}
(ROOT/'modular-state-checks.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
