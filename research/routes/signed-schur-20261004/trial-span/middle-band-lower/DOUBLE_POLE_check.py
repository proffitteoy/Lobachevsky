"""One fixed k=3,n=7,p=47 proof fixture, plus exact matrix identities; run on core3."""
import sympy as s, pathlib, json, time
start=time.time();X,Y,a,b,u,z=s.symbols('X Y a b u z');t=X*Y
k=3;N=6;n=7;p=47
C=[s.Integer(1),s.expand(2*(X-Y)**2-(1-t)**2)]
for j in range(2,k+1):C.append(s.expand(2*(2*(X-Y)**2-(1-t)**2)*C[-1]-(1-t)**4*C[-2]))
def rem(P):
 return s.expand(sum(c*(-1)**min(i,j)*X**(i-min(i,j))*Y**(j-min(i,j)) for (i,j),c in s.Poly(P,X,Y).terms()))
def coefficient(P,m):return s.Poly(P,X,Y).coeff_monomial(X**m*Y**m)
def quotient(P):
 f,r=s.div(rem(P)-P,1+t,X,Y);assert r==0;return s.expand(f)
def residue_moment(poly):
 # Actual physical moment, preserving all five u-residues and both source signs.
 A=13+t;B=z*(13-t)
 residues=[(1+t)*Q for Q in [A,B,2*A,B,A]]
 val=0
 for q,Q in enumerate(residues):
  for (i,j),c in s.Poly(s.expand(poly*Q),X,Y).terms():
   val+=c/s.Integer(6*i+q+1)/s.Integer(6*j+q+1)
 return s.expand(val)
def ratmod(q):
 q=s.cancel(q);return int(q.p)%p*pow(int(q.q)%p,-1,p)%p
sectors=[];Pplus=None
for eps,K in [(0,k),(1,k-1)]:
 Ps=[s.expand(C[j]*s.jacobi(2*(K-j),4*j,0,2*t-1)*(X**2-Y**2)**eps) for j in range(K+1)]
 fs=[quotient(P) for P in Ps]
 H=s.Matrix(len(fs),len(fs),lambda i,j:coefficient(s.expand((1+t)*(a+b*t)*fs[i]*fs[j]),n))
 def bare_entry(i,j):
  F=s.expand(Ps[i]*Ps[j]);cs=[coefficient(F,m) for m in range(n,2*N+1)]
  return s.expand(b*cs[0]+(a-b)*sum((-1)**(d-1)*cs[d] for d in range(1,len(cs))))
 Hbare=s.Matrix(len(fs),len(fs),bare_entry);assert H==Hbare
 M=H.subs({a:13,b:1}).applyfunc(ratmod)
 # Direct original dxdy moments are checked entrywise, not against an altered measure.
 for i in range(len(fs)):
  for j in range(i,len(fs)):
   physical=s.expand(p*p*residue_moment(fs[i]*fs[j]))
   assert ratmod(physical.coeff(z,0))==M[i,j]
   assert ratmod(physical.coeff(z,1))==0
 if eps:
  expected=627200*(249860*a**3+498232*a*a*b+1192995*a*b*b-3625362*b**3)
  assert s.expand(H.det()-expected)==0
  assert M==s.Matrix([[14,28,35],[28,20,0],[35,0,1]])
  v=s.Matrix([5,-7,13]);assert all(int(q)%p==0 for q in M*v)
  assert int(M[:2,:2].det())%p==13
  assert s.Poly(expected-21*(a-13*b)*(a*a+17*a*b-3*b*b),a,b, modulus=p).is_zero
 else:
  Pplus=Ps
  assert ratmod(H.subs({a:13,b:1}).det())==28
 sectors.append({'sector':'minus' if eps else 'plus','dimension':len(fs),'det_at_13_1_mod47':ratmod(H.subs({a:13,b:1}).det()),'physical_double_residue_checked':True,'bare_pencil_checked':True})
# Exact all-order spectral-presentation formulas at the same small N fixture.
lam=N*(N+1)
J=s.zeros(N+1)
for j in range(N+1):
 if j:J[j-1,j]=j*j
 if j<N:J[j+1,j]=lam-j*(j+1)
W=s.diag(*[s.binomial(N,i)*s.binomial(N+i,i) for i in range(N+1)])
S=s.diag(*[(-1)**i for i in range(N+1)])
assert J*W==W*J.T
assert J*S==-S*J
I=s.diag(*range(N+1))
for m in [n,n+1]:
 def TT(mm):return W*S*s.Matrix(N+1,N+1,lambda i,j:int(i+j==mm))
 assert J*TT(m)+TT(m)*J == (m+1)*((m+1)*s.eye(N+1)-2*I)*TT(m+1)+m*(2*I-(m-1)*s.eye(N+1))*TT(m-1)
R=[]
for h in range(k+1):
 P=J**(2*h)*W*S
 assert P==P.T and J*P+P*J.T==s.zeros(N+1)
 poly=s.expand(sum(P[i,j]*X**i*Y**j for i in range(N+1) for j in range(N+1)))
 assert poly.subs(X,0).coeff(Y,2*h)==s.factorial(N+2*h)/s.factorial(N-2*h)
 R.append((P,poly))
for i in range(k+1):
 for j in range(i,k+1):
  for m in [n,n+1]:
   Q=s.Matrix(N+1,N+1,lambda x,y:int(x+y==m))
   assert coefficient(s.expand(R[i][1]*R[j][1]),m)==s.trace(R[i][0]*Q*R[j][0]*Q)
out={'all_assertions_passed':True,'fixture':{'k':k,'n':n,'p':p,'weights':[13,1],'source_q':[13,-1]},'sectors':sectors,'minus_leading_matrix_mod47':[[14,28,35],[28,20,0],[35,0,1]],'minus_kernel_vector':[5,-7,13],'minus_nonzero_two_minor':13,'full_leading_nullity':1,'tridiagonal_commutant_and_trace_identities_checked':True,'cpu_affinity':'core3','scope':'One fixed fixture. Symbolic determinants have sizes 3 and 4. No prime or weight sweep.','seconds':time.time()-start}
path=pathlib.Path(__file__).with_name('DOUBLE_POLE_CHECKS.json');path.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
