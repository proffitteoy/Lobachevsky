from fractions import Fraction as Q
from pathlib import Path
import json,sympy as s
cases=[]
for name,A,B,l in [('C',10,9,3),('E',12,32,4)]:
 U=[1,l];V=[Q(0),Q(1)]
 for n in range(1,43):
  q=(A*n*(n+1)+l)*U[-1]-B*n*n*U[-2]
  assert q%((n+1)**2)==0
  U.append(q//((n+1)**2))
  V.append(((A*n*(n+1)+l)*V[-1]-B*n*n*V[-2])/((n+1)**2))
 for p in list(s.primerange(3,44)):
  if B%p==0: continue
  for n in range(p): assert (pow(B,n,p)*U[p-1-n]-U[p-1]*U[n])%p==0
  q=p*p*V[p]
  assert q.denominator%p!=0
  val=(q.numerator*pow(q.denominator,-1,p))%p
  assert (val*U[p-1]-pow(B,p-1,p))%p==0
  assert val!=0
  cases.append({'family':name,'p':int(p),'u_p_minus_1_mod_p':U[p-1]%p,'p_squared_v_p_mod_p':val})
# The leading homogeneous cubic x^3-u gives trace x^(3p)=3u^p.
# Check Newton sums in Z[[u]] independently at the small primes only.
u=s.symbols('u');N=13
coef=[1,-u*(5-12*u)/(1-3*u),-u*(8*u-1)/(1-3*u),-u*(4*u-1)/(1-3*u)]
# Store low-order truncations in plain fraction lists, avoiding expansion of long rational functions.
def mul(a,b):
 c=[Q(0)]*(N+1)
 for i,aa in enumerate(a):
  for j,bb in enumerate(b[:N+1-i]):c[i+j]+=aa*bb
 return c
C=[]
for expr in coef[1:]:
 C.append([Q(s.expand(s.series(expr,u,0,N+1).removeO()).coeff(u,i)) for i in range(N+1)])
P=[[Q(3)]+[Q(0)]*N]
for k in range(1,3*N+1):
 q=[Q(0)]*(N+1)
 for j in range(1,min(k,3)+1):
  if k==j: z=[k*a for a in C[j-1]]
  else:z=mul(C[j-1],P[k-j])
  q=[a+b for a,b in zip(q,z)]
 P.append(q)
for p in [5,7,11,13]:
 assert P[3*p][p]==3
 assert all(P[3*p][j]==0 for j in range(p))
out={'status':'PASS','recurrence_checks':cases,'newton_leading_checks':[5,7,11,13],'scope':'Exact regressions only; all-prime proof is in SHARP_TRACE_DENOMINATOR_ZH.md'}
Path(__file__).with_name('trace-denominator-results.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS:',len(cases),'recurrence prime cases and four Newton leading terms')
