"""One exact monic-quotient/full-border identity, not a parameter scan."""
from fractions import Fraction
from math import lcm,prod
from pathlib import Path
import json
import sympy as s
from sympy.matrices.normalforms import hermite_normal_form
from sympy.polys.matrices import DomainMatrix
from sympy.polys.matrices.normalforms import smith_normal_decomp
M,k,A=4,1,1
L=M*k
V=[(p,q) for p in range(L+1) for q in range(L+1) if (p-q)%M==0]
X=sorted({(p+j,q+j) for p,q in V for j in (0,1,2)}-set(V));W=V+X
D,e=len(V),len(X)
H=s.Matrix([[s.Rational(1,(p+r+A)*(q+t+A)) for r,t in V] for p,q in V])
T=s.Matrix([[s.Rational(1,(p+r+A)*(q+t+A)) for r,t in X] for p,q in V])
P=s.eye(D).row_join(H.inv()*T)
d=lcm(*range(1,2*L+A+3))**2
J=(d*H).row_join(d*T).applyfunc(s.Integer)
Hb=hermite_normal_form(J);delta=(Hb.inv()*(d*H)).det()
sm,u,v=smith_normal_decomp(DomainMatrix.from_Matrix(J).convert_to(s.ZZ))
N=v.to_Matrix()[:,D:]
assert J*N==s.zeros(D,e)
z,t=s.symbols('z t'); Q=t*t-z*t+1
chains=sorted({p-q for p,q in W})
R=s.zeros(e,e);Nq=s.zeros(D,e);MQ=s.zeros(D+e,D);Rem=s.zeros(D+e,e)
for a,(p,q) in enumerate(V):
 for shift,c in [(0,1),(1,-z),(2,1)]:MQ[W.index((p+shift,q+shift)),a]+=c
for ci,dd in enumerate(chains):
 chain=sorted([(a,min(p,q)) for a,(p,q) in enumerate(W) if p-q==dd],key=lambda x:x[1])
 for j in range(2):Rem[W.index((max(dd,0)+j,max(-dd,0)+j)),2*ci+j]=1
 for col in range(e):
  f=sum(N[a,col]*t**r for a,r in chain)
  quot,rem=s.div(f,Q,t)
  for j in range(2):R[2*ci+j,col]=s.expand(rem).coeff(t,j)
  for a,(p,q) in enumerate(V):
   if p-q==dd:Nq[a,col]=s.expand(quot).coeff(t,min(p,q))
assert (Rem*R+MQ*Nq-N).applyfunc(s.expand)==s.zeros(D+e,e)
K=P*MQ
assert (P*N).applyfunc(s.cancel)==s.zeros(D,e)
R0=R.subs(z,0);Nq0=Nq.subs(z,0);K0=K.subs(z,0)
# Fix the irrelevant determinant orientation using a single saturated basis sign.
if R0.det()==-delta*K0.det():
 N[:,0]=-N[:,0];R[:,0]=-R[:,0];Nq[:,0]=-Nq[:,0]
 R0=R.subs(z,0);Nq0=Nq.subs(z,0)
assert R0.det()==delta*K0.det()
Bmons=[(0,0),(M,0),(0,M)];sB=len(Bmons)
B=s.zeros(D,sB);Br=s.zeros(e,sB)
for j,m in enumerate(Bmons):
 B[V.index(m),j]=1;Br[2*chains.index(m[0]-m[1]),j]=1
assert Rem*Br==B.col_join(s.zeros(e,sB))
assert K0.inv()*B == -Nq0*R0.inv()*Br
E=H*B
alpha=lambda j:[0,1,0,-1][j%4]
def Fmoment(u,v):
 if u==v:return -sum((s.Rational(alpha(j),j*j) for j in range(1,u+1)),s.Rational(0))
 H1=lambda m:sum((s.Rational(alpha(j),j) for j in range(1,m+1)),s.Rational(0))
 return (H1(v)-H1(u))/(v-u)
B0=s.Matrix([[Fmoment(p+r,q+t) for r,t in Bmons] for p,q in Bmons])
fullS=B0-E.T*(H*K0).inv()*E
smallS=B0+E.T*Nq0*R0.inv()*Br
assert fullS==smallS
n=L+1;h=M//2;e_top=lcm(lcm(*range(1,n+h+1)),M*lcm(*range(1,2*k+1)))
cs=[e_top*lcm(*range(1,n+max(p,q)+h+1)) for p,q in Bmons]
Crow=s.diag(*cs);Cscalar=prod(cs);U=R0.det()
small=(Crow*B0).row_join(-Crow*E.T*Nq0).col_join(Br.row_join(R0))
assert all(v.q==1 for v in small)
Z=small.det();b=fullS.det()
assert Z==Cscalar*U*b
result={'pass':True,'M':M,'k':k,'A':A,'D':D,'old_all_prime_order':8*k+2,'new_all_prime_order':e,'boundary_dimension':sB,'monic_lift_symbolic_verified':True,'common_boundary_01_verified':True,'integer_small_full_border_verified':True,'inverse_border_identity_verified':True,'same_actual_scalar_verified':True,'delta':str(delta),'U':str(U),'boundary_clearer':str(Cscalar),'small_full_numerator':str(Z),'scope':'one actual stripe source; all-order identities proved by monic division and saturated-kernel exactness'}
Path(__file__).with_name('MONIC_REMAINDER_EXACT_CHECK.json').write_text(json.dumps(result,indent=2))
print(json.dumps(result,indent=2))
