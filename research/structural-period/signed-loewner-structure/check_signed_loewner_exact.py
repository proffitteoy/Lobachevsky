#!/usr/bin/env python3
"""Original stdlib exact QA: actual Loewner reduction and signed minors."""
from fractions import Fraction as F
from math import factorial,comb
from itertools import permutations,combinations
from collections import Counter
import json


def trim(a):
 a=list(a)
 while len(a)>1 and a[-1]==0:a.pop()
 return a

def mul(a,b):
 out=[F(0)]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):out[i+j]+=x*y
 return trim(out)

def add(a,b):
 out=[F(0)]*max(len(a),len(b))
 for i,x in enumerate(a):out[i]+=x
 for i,x in enumerate(b):out[i]+=x
 return trim(out)

def div(a,b):
 a=list(map(F,trim(a)));q=[F(0)]*max(1,len(a)-len(b)+1)
 while a!=[0] and len(a)>=len(b):
  k,z=len(a)-len(b),a[-1]/b[-1];q[k]+=z
  for i,x in enumerate(b):a[k+i]-=z*x
  a=trim(a)
 return trim(q),a

def ev(a,x):
 r=F(0)
 for c in reversed(a):r=r*x+c
 return r

def deriv(a):return [i*a[i] for i in range(1,len(a))] or [F(0)]
def grid(M,n):
 out=[F(1)]
 for k in range(1,n+1):out=mul(out,[(M*k)**2,1])
 return out

def det(a):
 if not a:return F(1)
 a=[[F(x) for x in row] for row in a];r=F(1)
 for i in range(len(a)):
  k=next((k for k in range(i,len(a)) if a[k][i]),None)
  if k is None:return F(0)
  if k!=i:a[k],a[i]=a[i],a[k];r=-r
  p=a[i][i];r*=p
  for k in range(i+1,len(a)):
   z=a[k][i]/p
   for j in range(i+1,len(a)):a[k][j]-=z*a[i][j]
 return r

def inverse(a):
 n=len(a);a=[[F(x) for x in row]+[F(i==j) for j in range(n)] for i,row in enumerate(a)]
 for i in range(n):
  k=next(k for k in range(i,n) if a[k][i]);a[k],a[i]=a[i],a[k]
  p=a[i][i];a[i]=[x/p for x in a[i]]
  for k in range(n):
   if k!=i:
    p=a[k][i];a[k]=[x-p*y for x,y in zip(a[k],a[i])]
 return [r[n:] for r in a]

def matmul(a,b):return [[sum(a[i][k]*b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]
def trans(a):return list(map(list,zip(*a)))
def sum_matrix(a,b,x=1):return [[a[i][j]+x*b[i][j] for j in range(len(a))] for i in range(len(a))]
def outer(v,w):return [[x*y for y in w] for x in v]
def zeros(h):return [[F(0)]*h for _ in range(h)]
def detpoly(a,b):
 h=len(a);out=[F(0)]
 for p in permutations(range(h)):
  r=[F((-1)**sum(p[i]>p[j] for i in range(h) for j in range(i+1,h)))]
  for i in range(h):r=mul(r,[a[i][p[i]],b[i][p[i]]])
  out=add(out,r)
 return trim(out)

def vand(nodes):
 r=F(1)
 for i in range(len(nodes)):
  for j in range(i+1,len(nodes)):r*=nodes[j]-nodes[i]
 return r

counts=Counter()
Bern=[F(1)]
for n in range(1,61):Bern.append(-sum(comb(n+1,j)*Bern[j] for j in range(n))/(n+1))
def BP(n,x):return sum(comb(n,j)*Bern[j]*x**(n-j) for j in range(n+1))

for M,c in [(3,[0,1,-1]),(4,[0,1,0,-1]),(6,[0,1,1,0,-1,-1])]:
 moments=[(-1)**(e+1)*M**(2*e)*sum(c[b]*BP(2*e+1,F(b,M)) for b in range(M)) for e in range(24)]
 HH=[F(0)];acc=F(0)
 for k in range(1,7*M):
  acc+=F(c[k%M],k*k)
  if k%M==0:HH.append(acc)
 for N in range(3):
  for h in range(1,5):
   J=N+h;nodes=[F(-(M*k)**2) for k in range(N+1,J+1)]
   E=[F(1)]
   for s in nodes:E=mul(E,[-s,1])
   DN=grid(M,N)
   for d in range(3):
    P=[F(1)]
    for _ in range(5):P=mul(P,DN)
    P=[F(0)]*d+P;L=mul(P,E)
    Q=[F(0)]*(len(L)-1)
    for n,l in enumerate(L):
     for e in range(n):Q[n-1-e]+=l*moments[e]
    harmonic=[HH[k] for k in range(N+1,J+1)]
    H=[[ev(deriv(Q),s)-ev(deriv(L),s)*harmonic[k] if k==l else
        (ev(Q,s)-ev(Q,t))/(s-t) for l,t in enumerate(nodes)] for k,s in enumerate(nodes)]
    A=zeros(h);B=zeros(h)
    for i in range(h):
     for j in range(h):
      num=[F(0)]*(i+j)+P;quo,_=div(num,E)
      A[i][j]=sum(x*moments[e] for e,x in enumerate(quo))
      for k,s in enumerate(nodes):
       residue=ev(num,s)/ev(deriv(E),s)
       A[i][j]-=residue*harmonic[k];B[i][j]+=residue
    C=[div(E,[-s,1])[0] for s in nodes]
    assert H==matmul(matmul(C,A),trans(C))
    counts['actual_algebraic_loewner_congruences']+=1
    assert det(H)==vand(nodes)**2*det(A)
    counts['actual_determinant_vandermonde_costs']+=1
    for k,s in enumerate(nodes):
     for l,t in enumerate(nodes):assert (s-t)*H[k][l]==ev(Q,s)-ev(Q,t)
    counts['actual_rank_two_displacement_identities']+=1
    transformedB=matmul(matmul(C,B),trans(C))
    assert transformedB==[[ev(deriv(L),s) if k==l else 0 for l in range(h)] for k,s in enumerate(nodes)]
    counts['actual_period_diagonalization']+=1
    Mscale=F(M*h)**(-2*(d+5*N+h-1))
    normH=[[x*Mscale for x in row] for row in H]
    normA=[[A[i][j]*F(M*h)**(-2*(d+5*N-h+i+j+1)) for j in range(h)] for i in range(h)]
    normnodes=[s/F(M*h)**2 for s in nodes]
    assert det(normH)==vand(normnodes)**2*det(normA)
    counts['actual_normalized_loewner_scales']+=1

# Exact signed mixed-node identity for a general finite positive base measure;
# all polynomial coefficients are compared, not just determinant evaluations.
for M in [3,4]:
 for N in range(3):
  for h in range(1,5):
   for d in range(3):
    J=N+h;nodes=[F(-(M*k)**2) for k in range(N+1,J+1)]
    E=[F(1)]
    for s in nodes:E=mul(E,[-s,1])
    P=[F(1)]
    for _ in range(5):P=mul(P,grid(M,N))
    P=[F(0)]*d+P
    betas=[ev(P,s)/ev(deriv(E),s) for s in nodes]
    for k,b in enumerate(betas,N+1):
     assert (1 if b>0 else -1)==(-1)**(d+k+1)
     counts['alternating_node_inertia_signs']+=1
    xs=list(map(F,range(1,h+3)));rho=[F(j+1,j+2) for j in range(len(xs))]
    weights=[w*ev(P,x)/ev(E,x) for x,w in zip(xs,rho)]
    G=[[sum(w*x**(i+j) for x,w in zip(xs,weights)) for j in range(h)] for i in range(h)]
    assert all(det([row[:k] for row in G[:k]])>0 for k in range(1,h+1))
    B=zeros(h);Bplus=zeros(h);Bminus=zeros(h)
    for s,b in zip(nodes,betas):
     vv=outer([s**i for i in range(h)],[s**i for i in range(h)])
     B=sum_matrix(B,vv,b)
     if b>0:Bplus=sum_matrix(Bplus,vv,b)
     else:Bminus=sum_matrix(Bminus,vv,-b)
    actual_poly=detpoly(G,[[-x for x in row] for row in B])
    expanded=[F(0)]*(h+1)
    for m in range(h+1):
     for subset in combinations(range(h),m):
      V2=vand([nodes[k] for k in subset])**2
      bprod=F(1)
      for k in subset:bprod*=betas[k]
      w2=[]
      for x,w in zip(xs,weights):
       for k in subset:w*= (x-nodes[k])**2
       w2.append(w)
      r=h-m;christoffel=[[sum(w*x**(i+j) for x,w in zip(xs,w2)) for j in range(r)] for i in range(r)]
      dd=det(christoffel)
      assert dd>0
      expanded[m]+=(-1)**m*bprod*V2*dd
      counts['positive_christoffel_subset_minors']+=1
    assert actual_poly==trim(expanded)
    counts['complete_signed_mixed_node_polynomials']+=1
    for xi in [F(-2,3),F(0),F(3,7)]:
     A=sum_matrix(G,B,-xi)
     if xi==0:
      assert det(A)==det(G);continue
     bad=Bplus if xi>0 else Bminus;good=Bminus if xi>0 else Bplus
     base=sum_matrix(G,good,abs(xi));env=sum_matrix(base,bad,abs(xi))
     ids=[i for i,b in enumerate(betas) if (b>0)==(xi>0)]
     assert len(ids)<= (h+1)//2
     if ids:
      V=[[nodes[k]**i for k in ids] for i in range(h)]
      small=matmul(matmul(trans(V),inverse(base)),V)
      small=[[abs(xi)*abs(betas[ids[i]])*small[i][j] for j in range(len(ids))] for i in range(len(ids))]
      minus=[[F(i==j)-small[i][j] for j in range(len(ids))] for i in range(len(ids))]
      plus=[[F(i==j)+small[i][j] for j in range(len(ids))] for i in range(len(ids))]
      assert det(A)==det(base)*det(minus)
      assert det(env)==det(base)*det(plus)
      assert abs(det(A))/det(env)==abs(det(minus))/det(plus)
     else:assert A==env==base
     counts['exact_half_rank_cancellation_factorizations']+=1

print(json.dumps({'status':'passed','counts':dict(counts),
 'methods':['Fraction arithmetic; original M=3,4,6 Bernoulli moments and finite harmonic constants for the actual Loewner identities',
            'Complete formal determinant polynomials for signed mixed-node expansions on finite positive measures',
            'Exact reduced matrix determinants for cancellation ratios, without approximate eigenvalues'],
 'limits':['Finite QA does not replace all-parameter proofs',
           'Synthetic positive-measure tests validate algebraic identities, not claims about the original periods',
           'No exponential spectral resonance is proved, and no negative global budget is established']},ensure_ascii=False,indent=2))
