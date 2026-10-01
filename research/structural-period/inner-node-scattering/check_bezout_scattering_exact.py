#!/usr/bin/env python3
"""Exact standalone QA of Bezout kernels, Schur ratios, and rational gates."""
from fractions import Fraction as F
from math import gcd
from collections import Counter
import json


def trim(a):
 a=list(a)
 while len(a)>1 and not a[-1]:a.pop()
 return a

def plus(a,b):
 out=[F(0)]*max(len(a),len(b))
 for i,x in enumerate(a):out[i]+=x
 for i,x in enumerate(b):out[i]+=x
 return trim(out)

def times(a,b):
 out=[F(0)]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):out[i+j]+=x*y
 return trim(out)

def sc(a,c):return trim([x*c for x in a])
def ev(a,x):
 out=F(0)
 for c in reversed(a):out=out*x+c
 return out

def dv(a,b):
 a=list(a);q=[F(0)]*max(1,len(a)-len(b)+1)
 while a!=[0] and len(a)>=len(b):
  k,z=len(a)-len(b),a[-1]/b[-1];q[k]+=z
  for i,x in enumerate(b):a[i+k]-=z*x
  a=trim(a)
 return trim(q),a

def diff(a):return [i*a[i] for i in range(1,len(a))] or [F(0)]
def det(a):
 a=[[F(x) for x in row] for row in a];ans=F(1)
 for i in range(len(a)):
  k=next((k for k in range(i,len(a)) if a[k][i]),None)
  if k is None:return F(0)
  if k!=i:a[k],a[i]=a[i],a[k];ans=-ans
  p=a[i][i];ans*=p
  for k in range(i+1,len(a)):
   r=a[k][i]/p
   for j in range(i+1,len(a)):a[k][j]-=r*a[i][j]
 return ans

def inverse(a):
 n=len(a);a=[[F(x) for x in row]+[F(i==j) for j in range(n)] for i,row in enumerate(a)]
 for i in range(n):
  k=next(k for k in range(i,n) if a[k][i]);a[k],a[i]=a[i],a[k]
  p=a[i][i];a[i]=[x/p for x in a[i]]
  for k in range(n):
   if k!=i:
    p=a[k][i];a[k]=[x-p*y for x,y in zip(a[k],a[i])]
 return [row[n:] for row in a]

def mm(a,b):return [[sum(a[i][k]*b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]
def transpose(a):return list(map(list,zip(*a)))
def sub(a,b):return [[x-y for x,y in zip(ra,rb)] for ra,rb in zip(a,b)]
def take(a,ii,jj):return [[a[i][j] for j in jj] for i in ii]

def poly_nodes(nodes):
 out=[F(1)]
 for x in nodes:out=times(out,[-x,1])
 return out

def bezout(E,U,h):
 K=[[F(0)]*h for _ in range(h)]
 for a,x in enumerate(E):
  for b,y in enumerate(U):
   if a>b:
    for j in range(a-b):K[b+j][a-1-j]+=x*y
   elif b>a:
    for j in range(b-a):K[a+j][b-1-j]-=x*y
 return K

counts=Counter()
for M in [3,4,6]:
 for N in range(4):
  for h in range(1,6):
   nodes=[F(-(M*k)**2) for k in range(N+1,N+h+1)];E=poly_nodes(nodes)
   for d in range(4):
    P=[F(0)]*d+[F(1)]
    for k in range(1,N+1):
     for _ in range(5):P=times(P,[(M*k)**2,1])
    U=[F(0)]
    for s in nodes:U=plus(U,sc(dv(E,[-s,1])[0],F(1)/(ev(P,s)*ev(diff(E),s))))
    assert dv(plus(times(P,U),[-1]),E)[1]==[0]
    counts['exact_modular_inverse_identities']+=1
    beta=[ev(P,s)/ev(diff(E),s) for s in nodes]
    B=[[sum(b*s**(i+j) for s,b in zip(nodes,beta)) for j in range(h)] for i in range(h)]
    K=bezout(E,U,h)
    assert K==inverse(B)
    counts['exact_bezout_inverse_matrices']+=1
    sign=(-1)**(d+N)
    assert all(sign*x>=0 for row in K for x in row)
    # Divided differences of the positive completely monotone function.
    z=[-s for s in nodes];row=[sign/ev(P,-x) for x in z];newton=[]
    for order in range(h):
     newton.append((-1)**order*row[0])
     row=[(row[j+1]-row[j])/(z[j+order+1]-z[j]) for j in range(len(row)-1)]
    assert all(x>=0 for x in newton)
    if N or d:assert all(x>0 for x in newton)
    prefix=[F(1)];reconstructed=[F(0)]
    for j,a in enumerate(newton):
     reconstructed=plus(reconstructed,sc(prefix,sign*a));prefix=times(prefix,[z[j],1])
    assert reconstructed==trim(U)
    counts['positive_newton_reconstructions']+=1
    # Exact scaling to unit Mh nodes and inverse polynomial.
    c=F(M*h)**2
    Pbar=sc([p*c**j for j,p in enumerate(P)],c**(-(d+5*N)))
    Ebar=sc([p*c**j for j,p in enumerate(E)],c**(-h))
    Ubar=sc([p*c**j for j,p in enumerate(U)],c**(d+5*N))
    Kbar=bezout(Ebar,Ubar,h)
    expected=[[K[i][j]*c**(d+5*N-h+1+i+j) for j in range(h)] for i in range(h)]
    assert Kbar==expected
    counts['exact_Mh_inverse_kernel_scalings']+=1

for h in range(2,13):
 for variant in range(3):
  X=[[F(((i+1)*(j+2)+variant)%7-3,7) for j in range(h)] for i in range(h)]
  R=mm(X,transpose(X))
  for i in range(h):R[i][i]+=F(1,2)
  eta=F(1,13) if variant%2 else F(-2,17)
  S=[(-1)**(i+variant) for i in range(h)]
  A=[[R[i][j]-(eta*S[i] if i==j else 0) for j in range(h)] for i in range(h)]
  E=[[R[i][j]+(abs(eta) if i==j else 0) for j in range(h)] for i in range(h)]
  ii=list(range(max(1,h//3)));oo=list(range(len(ii),h));W=take(R,ii,oo)
  AO=take(A,oo,oo);EO=take(E,oo,oo)
  if det(AO)==0:continue
  AS=sub(take(A,ii,ii),mm(mm(W,inverse(AO)),transpose(W)))
  ES=sub(take(E,ii,ii),mm(mm(W,inverse(EO)),transpose(W)))
  assert det(A)==det(AO)*det(AS)
  assert det(E)==det(EO)*det(ES)
  assert abs(det(A))/det(E)==abs(det(AO))/det(EO)*abs(det(AS))/det(ES)
  counts['exact_signed_schur_ratio_factorizations']+=1
  for n in range(1,len(ii)+1):
   assert det([[ES[i][j]-(abs(eta) if i==j else 0) for j in range(n)] for i in range(n)])>0
  counts['positive_schur_envelope_margins']+=1

# Exact rational gates in the all-parameter proof.
assert F(53,25)**2<5  # cot(pi/5)>4/3
assert 7*F(137,750)+F(3,5)-2*F(56,81)==F(10043,20250)<F(1,2)
assert F(91,75)-F(20,13)==-F(317,975)<0
ratio=F(5,3)*F(87,35)**29/(F(5,2)**20*F(7,2)**7)
assert ratio<1
assert F(1,3)+F(1,3)+F(3,4)*F(2,3)==F(7,6)
assert F(1,2)-F(7,6)==-F(2,3)
assert (F(1,2)-F(2,3))/2==-F(1,12)
counts['exact_refined_exponent_and_inner_band_certificates']=7

for M in range(3,61):
 upper=[a for a in range(1,(M+1)//2) if gcd(a,M)==1]
 for support in [upper[:1],upper[-1:],upper[::2],upper]:
  low=[]
  for a in upper:
   moved={min((a*b)%M,(-a*b)%M) for b in support}
   if 1 in moved:low.append(a)
  assert len(low)==len(support)
  assert len([a for a in low if a!=1])==len(support)-(1 in support)
  counts['exact_low_frequency_embedding_counts']+=1

print(json.dumps({'status':'passed','counts':dict(counts),
 'lambda_five_quarters_certificate_ratio':str(ratio),
 'scope':['Exact finite tests validate identities; the parameter-wide results use the displayed proofs',
          'Entrywise nonnegativity of a signed B inverse is never identified with positive semidefiniteness',
          'Schur corrections are retained even when exponentially small',
          'No real-period approximation, floating eigenvalue calculation, or proof of the required resonance']},ensure_ascii=False,indent=2))
