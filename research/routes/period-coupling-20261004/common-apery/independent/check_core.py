#!/usr/bin/env python3
"""Independent small exact algebra checks; does not import the author's scripts."""
from fractions import Fraction as Q
from math import lcm
from pathlib import Path
import json,hashlib
import sympy as s
x,t=s.symbols('x t');D=(1-x)**3*(1+3*x);la=16*x**3/D
pL=(1-2*la)*s.diff(la,x)/(la*(1-la))-s.diff(la,x,2)/s.diff(la,x)
qL=-s.diff(la,x)**2/(4*la*(1-la))
pC=(1-20*t+27*t*t)/(t*(1-10*t+9*t*t));qC=(9*t-3)/(t*(1-10*t+9*t*t))
r=s.diff(D,x)/(2*D)
p0=2*x*pC.subs(t,x*x)-1/x;q0=4*x*x*qC.subs(t,x*x)
assert s.cancel(p0-2*r-pL)==0
assert s.cancel(q0-p0*r+r*r-s.diff(r,x)-qL)==0
lE=16*t*(1-4*t)
pE=(1-2*lE)*s.diff(lE,t)/(lE*(1-lE))-s.diff(lE,t,2)/s.diff(lE,t)
qE=-s.diff(lE,t)**2/(4*lE*(1-lE))
assert s.cancel(pE-(1-24*t+96*t*t)/(t*(1-12*t+32*t*t)))==0
assert s.cancel(qE-(32*t-4)/(t*(1-12*t+32*t*t)))==0
assert s.expand(D-16*x**3-(1+x)**3*(1-3*x))==0
N=36
def mul(a,b):
 c=[Q(0)]*(N+1)
 for i,z in enumerate(a):
  for j,w in enumerate(b[:N+1-i]):c[i+j]+=z*w
 return c
def inv(a):
 b=[Q(0)]*(N+1);b[0]=1/a[0]
 for k in range(1,N+1):b[k]=-sum(a[j]*b[k-j]for j in range(1,min(k,len(a)-1)+1))/a[0]
 return b
def compose(a,b):
 out=[Q(0)]*(N+1);power=[Q(1)]+[Q(0)]*N
 for v in a:
  out=[z+v*w for z,w in zip(out,power)];power=mul(power,b)
 return out
def rec(A,B,l):
 u=[Q(1),Q(l)];v=[Q(0),Q(1)]
 for n in range(1,N):
  for z in [u,v]:z.append(((A*n*(n+1)+l)*z[-1]-B*n*n*z[-2])/((n+1)**2))
 return u,v
DD=[Q(1),Q(0),Q(-6),Q(8),Q(-3)]+[Q(0)]*(N-4)
R=[Q(1)]+[Q(0)]*N
for k in range(1,N+1):R[k]=(DD[k]-sum(R[j]*R[k-j]for j in range(1,k)))/2
assert all(z.denominator==1 for z in R)
z=[Q(0)]*3+inv(DD)[:N-2];y=[Q(0)]*(N+1)
for k in range(1,N+1):y[k]=z[k]+4*sum(y[j]*y[k-j]for j in range(1,k))
assert all(z.denominator==1 for z in y)
uC,vC=rec(10,9,3);uE,vE=rec(12,32,4)
sq=[Q(0),Q(0),Q(1)]+[Q(0)]*(N-2)
F1=mul(R,compose(uC,sq));F2=compose(uE,y);assert F1==F2
U=mul(R,compose(vC,sq));V=compose(vE,y)
L=[1]
for k in range(1,N+1):L.append(lcm(L[-1],k))
for n in range(N+1):assert (U[n]*L[n//2]**2).denominator==1 and (V[n]*L[n//3]**2).denominator==1
phi=[Q(0),Q(2),Q(-3)]+[Q(0)]*(N-2)
P=[Q(1),Q(-9),Q(27),Q(-27)]+[Q(0)]*(N-3)
UU=mul(P,compose(U,phi));VV=mul(P,compose(V,phi))
for n in range(N+1):assert (UU[n]*L[n//2]**2).denominator==1 and (VV[n]*L[n//3]**2).denominator==1
out={'status':'PASS','scope':'Independent exact pullback algebra and 36-order regression; infinite integrality and rank argument reviewed in prose','operator_rational_identities':5,'series_cutoff':N,'common_period_identity':True,'U_type_floor_n_over_2_squared':True,'V_type_floor_n_over_3_squared':True,'integer_branch_pullback_and_pole_clear_type':True,'U_first_10':list(map(str,U[:10])),'V_first_10':list(map(str,V[:10])),'sympy':s.__version__}
p=Path(__file__).resolve().parent;(p/'core-results.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
