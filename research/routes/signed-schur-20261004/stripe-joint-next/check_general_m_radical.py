"""Exact regression for the proved p=12k+1 formulas; no q/prime scan."""
from fractions import Fraction as F
from math import factorial
import json
from pathlib import Path

def invmat(a,p):
 n=len(a);a=[[x%p for x in row]+[int(i==j) for j in range(n)] for i,row in enumerate(a)]
 for i in range(n):
  j=next(j for j in range(i,n) if a[j][i]%p);a[i],a[j]=a[j],a[i]
  iv=pow(a[i][i],-1,p);a[i]=[x*iv%p for x in a[i]]
  for j in range(n):
   if j!=i and a[j][i]:
    t=a[j][i];a[j]=[(x-t*y)%p for x,y in zip(a[j],a[i])]
 return [row[n:] for row in a]
def mm(a,b,p):
 bt=list(zip(*b));return [[sum(x*y for x,y in zip(row,col))%p for col in bt] for row in a]
def tr(a):return [list(x) for x in zip(*a)]
def sub(a,b,p):return [[(x-y)%p for x,y in zip(r,s)] for r,s in zip(a,b)]
def ratmod(f,p):return f.numerator*pow(f.denominator,-1,p)%p

def case(M,k,p,z):
 assert M>=6 and M%2==0 and p==M*k+1
 h=M//2; A=h+1
 alpha=[0,1]
 for _ in range(M):alpha.append((z*alpha[-1]-alpha[-2])%p)
 assert alpha[h]==0 and alpha[h+1]==p-1 and alpha[M]==0 and alpha[M+1]==1
 L=M*k;V=[(j,r) for j in range(-k,k+1) for r in range(L-M*abs(j)+1)]
 pos=lambda jr:(M*max(jr[0],0)+jr[1],M*max(-jr[0],0)+jr[1])
 xy=[pos(jr) for jr in V]; B=[pos((j,0)) for j in range(-k,k+1)]
 def d(x,y):return sum((F(q,(x+A+u)*(y+A+u)) for u,q in enumerate((1,-z,1))),F(0))
 D=[[d(a+c,b+e) for c,e in xy] for a,b in xy]
 E=[[F(1,(a+c+A)*(b+e+A)) for c,e in B] for a,b in xy]
 A=[[ratmod(p*p*f,p**3) for f in row] for row in D]
 Y=[[ratmod(p*p*f,p**3) for f in row] for row in E]
 U=[i for i,(j,r) in enumerate(V) if j==0 or (abs(j)<k and r<=L-M*abs(j)-h)]
 R=[i for i in range(len(V)) if i not in U]
 a0=[[A[i][j]%p for j in U] for i in U];ai=invmat(a0,p)
 assert all(A[i][j]%p==0 for i in R for j in range(len(V)))
 g=[[A[i][j]//p%p for j in R] for i in R]
 coef=[F((-1)**(k-j)*factorial(j+k-1)*factorial(k)*factorial(k-1), factorial(j)*factorial(j-1)*factorial(k-j)*factorial(2*k-1)) for j in range(1,k+1)]
 c=[ratmod(x,p) for x in coef]
 assert c[-1]==1
 for ell in range(1,k):assert sum(c[j-1]*pow(j+ell,-1,p) for j in range(1,k+1))%p==0
 vec=[]
 for sign in (1,-1):
  vec.append([c[abs(j)-1] if j*sign>0 and r==L-M*abs(j) else 0 for j,r in V])
 vr=[[v[i] for i in R] for v in vec]
 assert mm(vr,g,p)==[[0]*len(R)]*2
 GU=[a for a,i in enumerate(R) if abs(V[i][0])<k]
 invmat([[g[i][j] for j in GU] for i in GU],p)
 # The actual p-layer cross to the complete first unit block.
 f=mm(vec,[[A[i][j]//p%p for j in U] for i in range(len(V))],p) # vec only supported in R
 x=mm(f,ai,p)
 assert all(x[a][j]==0 for a in range(2) for j,i in enumerate(U) if V[i][1]%M)
 assert mm(x,[[Y[i][j]%p for j in range(len(B))] for i in U],p)==[[0]*len(B)]*2
 assert mm(f,tr(x),p)==[[0,0],[0,0]]
 # raw D pairing is p-integral after the explicit combinations (in fact each active entry is).
 raw=[]
 for a in range(2):
  row=[]
  for b in range(2):
   t=0
   for i,ci in enumerate(vec[a]):
    if ci:
     for j,cj in enumerate(vec[b]):
      if cj:t+=ci*cj*ratmod(D[i][j],p)
   row.append(t%p)
  raw.append(row)
 hd=ho=0
 for u,qu in enumerate((1,-z,1)):
  beta=h-1+u
  hd+=qu*pow(beta,-1,p)*sum(c[j-1]*c[l-1]*pow(beta-M*(j+l),-1,p) for j in range(1,k+1) for l in range(1,k+1))
  ho+=qu*sum(c[j-1]*pow(beta-M*j,-1,p) for j in range(1,k+1))**2
 expected=[[hd%p,ho%p],[ho%p,hd%p]]
 assert raw==expected
 return dict(M=M,k=k,p=p,z=z,D=len(V),first_unit=len(U),first_radical=len(R),second_unit=len(GU),second_radical=2,remaining_pairing=raw,pairing_det=(hd*hd-ho*ho)%p,all_assertions_passed=True)

out={'scope':'Two fixed non-N12 regressions of the general M>=6 proof, not a scan.', 'cases':[case(6,1,7,1),case(8,2,17,6)]}
Path(__file__).with_name('GENERAL_M_RADICAL_EXACT_CHECKS.json').write_text(json.dumps(out,indent=2))
print(json.dumps(out,indent=2))
