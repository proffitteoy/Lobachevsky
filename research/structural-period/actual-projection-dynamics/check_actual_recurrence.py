#!/usr/bin/env python3
"""Exact QA for the actual Rodrigues family; standard library, no period numerics.
Finite checks audit identities/implementation only, not the conditional density theorem.
"""
from fractions import Fraction as F
from math import comb, gcd
from functools import lru_cache
from pathlib import Path
import json

ZERO=(F(0),F(0)); ONE=(F(1),F(0)); EPS=(F(2),F(1))
def add(x,y): return tuple(a+b for a,b in zip(x,y))
def scale(x,t): return tuple(a*t for a in x)
def sub(x,y): return add(x,scale(y,-1))
def mul(x,y): return (x[0]*y[0]+3*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def conj(x): return (x[0],-x[1])
def norm(x): return x[0]*x[0]-3*x[1]*x[1]
def positive(x):
 a,b=x
 if a>=0 and b>=0: return bool(a or b)
 if a<=0 and b<=0: return False
 return a*a>3*b*b if a>=0 else 3*b*b>a*a

def le(x,y): return x==y or positive(sub(y,x))
def nearest(t):
 t+=F(1,2); return t.numerator//t.denominator

def unit_floor(t):
 j=0; p=ONE
 while not le(p,(t,F(0))): p=mul(p,conj(EPS)); j-=1
 while le(mul(p,EPS),(t,F(0))): p=mul(p,EPS); j+=1
 assert le(p,(t,F(0))) and not le(mul(p,EPS),(t,F(0)))
 return j,p

@lru_cache(None)
def sine(k):
 # Exact recurrence, not a copied periodic table.
 k%=12
 prev,cur=ZERO,ONE
 if k==0:return prev
 for _ in range(1,k):prev,cur=cur,sub(mul((F(0),F(1)),cur),prev)
 return cur

def U(k,q): return add(scale(sine(k),q[0]),scale(sine(5*k),q[1]))
def coeff(n,L):
 return (2*(n+1)*(n+L+1)*(2*n+L),
 (2*n+L+1)*(2*n+L)*(2*n+L+2),
 (2*n+L+1)*L*L,2*n*(n+L)*(2*n+L+2))

def kernel(n,L):return {L+j:(-1)**j*comb(n,j)*comb(n+L+j,n) for j in range(n+1)}
def accumulate(p,q,c=1):
 for j,x in q.items():p[j]=p.get(j,0)+c*x

def mellin_product(n,L,s):
 # Dual-number product: valid even if the numerator vanishes.
 v,d=F(1),F(0)
 for j in range(1,n+1): v,d=v*(j-s),d*(j-s)-v
 for j in range(n+1):
  den=L+s+j; v,d=v/den,d/den-v/(den*den)
 return v,d

def mellin_expansion(n,L,s):
 v=d=F(0)
 for j,c in kernel(n,L).items():v+=F(c)/(s+j);d-=F(c)/(s+j)**2
 return v,d

@lru_cache(None)
def actual(n,L,q):
 h=6;r=2
 partial=[ZERO]
 for k in range(1,h*(L+n)+r+1):partial.append(add(partial[-1],scale(U(k,q),F(1,k*k))))
 A=0;B=ZERO
 for j in range(n+1):
  w=comb(n,j)*comb(n+L+j,n);A+=w;B=add(B,scale(partial[h*(L+j)+r],w))
 return F(A),B

S=tuple(F(k,6) for k in range(3,9))
def initial(n,L,q):
 A,B=actual(n,L,q);Ap,Bp=actual(n-1,L,q)
 W=tuple(tuple((-1)**L*x for x in mellin_product(n,L,s)) for s in S)
 return (A,Ap,B,Bp,W)

def n_step(n,L,q,state):
 A,Ap,B,Bp,W=state; a,b,c,d=coeff(n,L)
 force=ZERO
 for k,(_,vp) in zip(range(3,9),W):force=add(force,scale(U(k,q),-F(2*b,36)*vp))
 An=((3*b+c)*A-d*Ap)/a
 Bn=scale(add(sub(scale(B,3*b+c),scale(Bp,d)),force),F(1,a))
 new=[]
 for s,(v,vp) in zip(S,W):
  den=n+L+s+1;rat=(n+1-s)/den;dr=-F(2*n+L+2)/(den*den)
  new.append((rat*v,rat*vp+dr*v))
 return (An,A,Bn,B,tuple(new))

def l_step(n,L,q,state):
 A,Ap,B,Bp,W=state
 An,_,Bn,_,_=n_step(n,L,q,state)
 newA=((n+1)*An-(n+L+1)*A)/(2*n+L+2)
 newAp=(n*A-(n+L)*Ap)/(2*n+L)
 newB=scale(sub(scale(Bn,n+1),scale(B,n+L+1)),F(1,2*n+L+2))
 newBp=scale(sub(scale(B,n),scale(Bp,n+L)),F(1,2*n+L))
 new=[]
 for s,(v,vp) in zip(S,W):
  den=n+L+s+1;rat=(L+s)/den;dr=F(n+1)/(den*den)
  new.append((-rat*v,-rat*vp-dr*v))
 return (newA,newAp,newB,newBp,tuple(new))

def smith_g(D,z):
 a,b=map(int,z);s1=gcd(abs(a),abs(b))
 if not s1:return D*D
 return gcd(D,s1)*gcd(D,abs(a*a-3*b*b)//s1)

counts={"kernel_three_term":0,"kernel_contiguous":0,"mellin_product_and_derivative":0,
        "actual_n_transfer":0,"actual_l_transfer":0,"actual_diagonal_transfer":0,
        "unit_open_cells":0,"actual_projection":0}
for n in range(1,11):
 for L in range(7):
  a,b,c,d=coeff(n,L);p={}
  accumulate(p,kernel(n+1,L),a);accumulate(p,kernel(n,L),-b-c)
  accumulate(p,{j+1:x for j,x in kernel(n,L).items()},2*b);accumulate(p,kernel(n-1,L),d)
  assert not any(p.values());counts['kernel_three_term']+=1
  p={};accumulate(p,kernel(n,L+1),2*n+L+2)
  accumulate(p,kernel(n,L),-(n+L+1));accumulate(p,kernel(n+1,L),n+1)
  assert not any(p.values());counts['kernel_contiguous']+=1
  for s in S:
   assert mellin_product(n,L,s)==mellin_expansion(n,L,s)
   counts['mellin_product_and_derivative']+=1

for q in ((1,0),(0,1),(1,-2),(2,-1)):
 for n in range(1,8):
  for L in range(5):
   state=initial(n,L,q)
   assert n_step(n,L,q,state)==initial(n+1,L,q);counts['actual_n_transfer']+=1
   assert l_step(n,L,q,state)==initial(n,L+1,q);counts['actual_l_transfer']+=1
 state=initial(3,1,q)
 for m in range(1,9):
  n,L=3*m,m
  for _ in range(3):state=n_step(n,L,q,state);n+=1
  state=l_step(n,L,q,state);L+=1
  assert state==initial(3*(m+1),m+1,q);counts['actual_diagonal_transfer']+=1

pell=ONE
for k in range(1,101):
 pell=mul(pell,EPS);a,b=pell
 assert norm(pell)==1
 # The whole interval |t-2a|<1 lies in the cell of a-b sqrt(3).
 # Compare epsilon^(-k)+1/2 < sqrt(3)/2 exactly.
 assert positive(sub((F(0),F(1,2)),add(conj(pell),(F(1,2),F(0)))))
 nxt=mul(pell,EPS)
 # 2*a_(k+1) < epsilon*2*a_k, which supplies an interior center.
 assert positive(sub(scale(EPS,2*a),(2*nxt[0],F(0))))
 # Exact sample on the central line point t=2a: coordinate b-distance <1/2.
 assert positive(sub((F(0),F(1,2)),conj(pell)))
 counts['unit_open_cells']+=1

rows=[]
for q in ((1,0),(0,1),(1,-2),(2,-1)):
 eta=F(sum(map(abs,q)),65536)
 for m in range(1,13):
  A,B=actual(3*m,m,q);b=scale(B,1/A);D=8**m
  j,p=unit_floor(D*eta);x=scale(mul(p,b),D);z=tuple(map(nearest,x));unit=conj(p);beta=mul(unit,z)
  assert all(v.denominator==1 for v in beta)
  assert all(abs(t-w)<=F(1,2) for t,w in zip(x,z))
  g=smith_g(D,z);assert g==smith_g(D,beta)
  net=F(abs(norm(z)),g)
  assert net.denominator==1
  if z!=(0,0):assert net>=1
  rows.append(dict(q=list(q),m=m,j=j,z=[str(v) for v in z],g=g,net=str(net)))
  counts['actual_projection']+=1

out={"status":"pass","arithmetic":"Python Fraction and exact Q(sqrt(3)) signs",
     "counts":counts,"actual_projection_rows":rows,
     "warning":"Finite QA checks identities and implementation; no period values were approximated, no zero relation was assumed in test inputs, and the conditional positive-density theorem rests only on its written proof."}
path=Path(__file__).with_name('exact-checks.json');path.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k!='actual_projection_rows'},ensure_ascii=False,indent=2))
