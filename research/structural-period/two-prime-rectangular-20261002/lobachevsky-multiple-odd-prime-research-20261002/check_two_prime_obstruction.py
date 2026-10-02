#!/usr/bin/env python3
from pathlib import Path
import sympy as s
import math,json
X=s.symbols('X');checks=0;ranks=[]
for m in [15,21,35,30,42,45,63,75,99,143]:
 E=s.zeros(m)
 for b in range(m):E[b,(b+1)%m]=1
 A=E+2*s.eye(m)-3*E.T;B=-3*E+2*s.eye(m)+E.T
 C=s.Matrix([list(A[b,:]) for b in range(m) if math.gcd(4*b+1,m)==1]+[list(B[b,:]) for b in range(m) if math.gcd(4*b+3,m)==1])
 assert C.to_DM().rank()==m-1
 assert C*s.ones(m,1)==s.zeros(C.rows,1)
 checks+=2;ranks.append({'m':m,'rank':m-1,'rows':C.rows})
N=60;M=30;qa={1:-5,7:-17,11:-1,13:3};bands=[(1,2),(-1,2),(3,-3),(-3,-3),(5,1),(-5,1)]
h=[0]*N;original=[0]*N
for a,q in qa.items():
 assert math.gcd(a,M)==1 and 0<a<M/2
 for j,c in bands:
  h[(2*a+j)%N]+=q*c;h[(-2*a+j)%N]-=q*c
  for r in range(1,M):
   original[((2*a+j)*r)%N]+=q*c;original[((-2*a+j)*r)%N]-=q*c
G=[0]*N
for j,c in {3:45,5:15,9:-5,15:-34,21:-13,25:48,27:10}.items():G[j]=c;G[N-j]=-c
assert all(v==0 or math.gcd(j,N)>1 for j,v in enumerate(G));checks+=1
def e(L,a,j):return int(j%L==a)-int(j%L==L-a)
F3=[14*e(20,1,j)-50*e(20,3,j)-5*e(20,7,j)-12*e(20,9,j) for j in range(N)]
F5=[-39*e(12,1,j) for j in range(N)]
assert h==[G[j]+F3[j]+F5[j] for j in range(N)];checks+=1
rows=list(range(1,30,2));idx={a:i for i,a in enumerate(rows)};R=s.eye(len(rows))
for p in [3,5]:
 P=s.zeros(len(rows))
 for i,a in enumerate(rows):
  b=p*a%N;sgn=1
  if b>N//2:b=N-b;sgn=-1
  P[i,idx[b]]=sgn
 R=R*(s.eye(len(rows))-P/p).inv()
RH=R*s.Matrix([h[a] for a in rows]);assert RH[0]==-s.Rational(1081,40);checks+=1
rem=s.Poly(s.rem(sum(c*X**j for j,c in enumerate(original)),s.cyclotomic_poly(N,X),X),X)
expected=136*X**15+452*X**14-56*X**12-488*X**11-912*X**10-488*X**9+508*X**6-452*X**4+488*X+428
assert rem.as_expr()==expected;checks+=1
out={'checks_passed':checks,'rectangular_ranks':ranks,'q':qa,'corrected_RH_at_1':str(RH[0]),'actual_remainder':str(rem.as_expr()),'verdict':'Two-prime rectangular lemma supported by exact regressions; weaker decomposition does not imply actual coefficient vanishing.'}
Path(__file__).with_name('exact-check-results.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
