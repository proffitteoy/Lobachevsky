#!/usr/bin/env python3
"""Original exact rational checks; analytic phase proofs are in the manuscript."""
from fractions import Fraction as F
from collections import Counter
import json


def det(a):
 a=[[F(x) for x in row] for row in a];r=F(1)
 for i in range(len(a)):
  k=next((k for k in range(i,len(a)) if a[k][i]),None)
  if k is None:return F(0)
  if k!=i:a[k],a[i]=a[i],a[k];r=-r
  z=a[i][i];r*=z
  for k in range(i+1,len(a)):
   q=a[k][i]/z
   for j in range(i+1,len(a)):a[k][j]-=q*a[i][j]
 return r

def inv(a):
 n=len(a);a=[[F(x) for x in row]+[F(i==j) for j in range(n)] for i,row in enumerate(a)]
 for i in range(n):
  k=next(k for k in range(i,n) if a[k][i]);a[k],a[i]=a[i],a[k]
  z=a[i][i];a[i]=[x/z for x in a[i]]
  for k in range(n):
   if k!=i:
    z=a[k][i];a[k]=[x-z*y for x,y in zip(a[k],a[i])]
 return [x[n:] for x in a]

def mm(a,b):return [[sum(a[i][k]*b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]
def tr(a):return list(map(list,zip(*a)))
def sub(a,b):return [[x-y for x,y in zip(ra,rb)] for ra,rb in zip(a,b)]
def sc(a,z):return [[x*z for x in row] for row in a]
def block(a,ii,jj):return [[a[i][j] for j in jj] for i in ii]
def positive(a):return all(det([row[:k] for row in a[:k]])>0 for k in range(1,len(a)+1))

counts=Counter()
for j in range(1,100):
 v=F(1,3)+F(j,600)
 D=6*v-v*v-1;r=4*(1-v)/D
 assert r*v*v-(6*r+4)*v+r+4==0
 ratio=(1+v)**4*(1+r*r*v)/(256*v**5*(r+1)**2)
 assert ratio==(1+v)**6/(256*v**5*(3-v)**2)
 assert v*v+10*v-15<0
 assert ratio<F(3,4)
 counts['exact_phase_derivative_reductions']+=1
assert 2**12*59**2==14258176<3**15==14348907
assert F(3,2)*F(923,840)-2*F(56,81)==F(12043,45360)
assert F(31,96)-F(12043,45360)==F(5209,90720)>0
counts['exact_phase_endpoint_and_core_width_certificates']=3

for h in range(2,11):
 for mode in range(4):
  X=[[F(((i+2)*(j+1)+mode)%5-2,5) for j in range(h)] for i in range(h)]
  P=mm(X,tr(X))
  for i in range(h):P[i][i]+=1
  n=max(1,h//3);ii=list(range(n));oo=list(range(n,h))
  # Congruence makes outer block small, while the inner block may be large.
  scales=[F(2**(h+mode)) if i<n else F(1,2**(h+mode+3)) for i in range(h)]
  P=[[P[i][j]*scales[i]*scales[j] for j in range(h)] for i in range(h)]
  A,C,W=block(P,ii,ii),block(P,oo,oo),block(P,ii,oo)
  delta=sum(C[i][i] for i in range(len(C))) # safe norm upper bound
  eta=F(1) if mode%2 else F(-1)
  assert delta<abs(eta)/2
  S=[(-1)**(i+mode) for i in range(h)]
  outer=[[C[i][j]-(eta*S[oo[i]] if i==j else 0) for j in range(len(oo))] for i in range(len(oo))]
  correction=mm(mm(W,inv(outer)),tr(W))
  effective=sub(A,correction)
  eps=delta/(abs(eta)-delta)
  assert positive(effective)
  assert positive(sub(effective,sc(A,1-eps)))
  assert positive(sub(sc(A,1+eps),effective))
  counts['positive_actual_schur_cores']+=1
  counts['two_sided_relative_gram_comparisons']+=2
  EO=[[C[i][j]+(abs(eta) if i==j else 0) for j in range(len(oo))] for i in range(len(oo))]
  Ecore=sub([[A[i][j]+(abs(eta) if i==j else 0) for j in range(n)] for i in range(n)],mm(mm(W,inv(EO)),tr(W)))
  Etilde=[[effective[i][j]+(abs(eta) if i==j else 0) for j in range(n)] for i in range(n)]
  assert positive(sub(Etilde,sc(Ecore,1-eps)))
  assert positive(sub(sc(Ecore,(1+eps)/(1-delta/abs(eta))),Etilde))
  counts['relative_core_envelope_comparisons']+=2
  full_actual=[[P[i][j]-(eta*S[i] if i==j else 0) for j in range(h)] for i in range(h)]
  small_actual=[[effective[i][j]-(eta*S[ii[i]] if i==j else 0) for j in range(n)] for i in range(n)]
  assert det(full_actual)==det(outer)*det(small_actual)
  counts['exact_signed_multiscale_determinants']+=1

for h in range(2,31):
 delta=F(1,2**(2*h));cross=F(1,2**(h+1));q=delta/(4*(1+delta))
 for tiny in [F(0),F(1,2**(h*h))]:
  R=[[1+q+tiny,cross],[cross,delta]]
  assert positive(R)
  actual=[[q+tiny,cross],[cross,1+delta]]
  assert actual[0][0]-actual[0][1]**2/actual[1][1]==tiny
  assert det(actual)==(1+delta)*tiny
  counts['exact_fine_gap_schur_counterexamples']+=1
 # Huge positive relative Gram does not force large signed scattering spectrum.
 L=F(2**h);eta=1/L**2
 R=[[L+eta,L],[L,L+eta]]
 SR=[[R[0][0],R[0][1]],[-R[1][0],-R[1][1]]]
 assert positive(R)
 assert mm(SR,SR)==[[eta*(2*L+eta),0],[0,eta*(2*L+eta)]]
 counts['large_norm_small_signed_spectrum_examples']+=1

print(json.dumps({'status':'passed','counts':dict(counts),
 'scope':['All calculations are exact Fraction identities, not numerical period or eigenvalue scans',
          'The general actual phase exponent uses the separately written Laplace lower and upper proofs',
          'Positive Schur cores do not justify discarding their corrections',
          'Matrix counterexamples demonstrate only insufficiency of those abstract conditions; they are not original cyclotomic q counterexamples']},ensure_ascii=False,indent=2))
