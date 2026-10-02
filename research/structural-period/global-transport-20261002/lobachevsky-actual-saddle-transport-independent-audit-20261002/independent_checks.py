#!/usr/bin/env python3
"""Independent transfer, companion, resonance and jet verification.
No author modules are imported or executed; only their serialized witnesses are read.
"""
from pathlib import Path
from hashlib import sha256
from math import factorial
import json
import sympy as S

HERE=Path(__file__).resolve().parent
SRC=HERE.parent/'lobachevsky-actual-saddle-transport-20261002'
manifest=json.loads((SRC/'PROVENANCE.json').read_text())
expected='318dd0996348df3bbe5f12bd04cb13ca1d60f6df47f54d76ad6ef54ccb889700'
assert sha256((SRC/'ACTUAL_HOMOGENEOUS_SADDLE_TRANSPORT.md').read_bytes()).hexdigest()==expected
hashes={v['file']:v['sha256'] for v in manifest['outputs']}
for file,h in hashes.items():assert sha256((SRC/file).read_bytes()).hexdigest()==h
records=[];assertions=0

def check(kind,test=True,**data):
 global assertions
 assert test,kind
 assertions+=1
 if data or kind not in ('field_identity','field_vector_identity'):
  row={'kind':kind,**data};records.append(row);print(json.dumps(row),flush=True)

check('all_source_witness_hashes',files=len(hashes))
x,k,L=S.symbols('x k L')

# Derive a FULL five-moment transfer first, rather than the author's reduced
# high-three formula. Prove its lower-left block is zero, then take the quotient.
def pearson_polynomial(N,J,n):
 return S.Poly(S.expand(x**4*((x-(N+1))**6*(x+J)*x**(2*n)
                       -(x+(N+1))**6*(x-J)*(x+1)**(2*n))),x)

def full_J(N,J):
 a=J+1;b=N+1
 poly=pearson_polynomial(N,J+1,0)
 value=poly.eval(a)
 assert S.expand(value-2*a**5*(a-b)**6)==0
 quotient,remainder=S.div(poly-S.Poly(value,x),S.Poly(a*a-x*x,x))
 assert remainder.is_zero
 first=S.Matrix([[-quotient.nth(2*j)/value for j in range(5)]])
 rows=[first]
 for j in range(1,5):rows.append(a*a*rows[-1]-S.eye(5)[j-1,:])
 answer=S.Matrix.vstack(*rows).applyfunc(S.cancel)
 assert answer[2:5,0:2]==S.zeros(3,2)
 return answer[2:5,2:5]

def full_N(N,J):
 rows=[S.eye(5)[j,:] for j in range(5)]
 for n in range(6):
  poly=pearson_polynomial(N,J,n);top=poly.nth(2*n+10)
  assert S.expand(top+2*(6*N+6+n-J))==0
  rows.append((-sum((poly.nth(2*j)*rows[j] for j in range(n+5)),S.zeros(1,5))/top).applyfunc(S.cancel))
 out=S.Matrix.vstack(*[sum((S.binomial(6,h)*(N+1)**(12-2*h)*(-1)**h*rows[e+h] for h in range(7)),S.zeros(1,5)) for e in range(5)]).applyfunc(S.cancel)
 assert out[2:5,0:2]==S.zeros(3,2)
 return out[2:5,2:5]

J0=full_J(k,2*k);J1=full_J(k,2*k+1);NN=full_N(k,2*k+2)
gauge_new=S.diag(*[(k+1)**(-2*e) for e in (2,3,4)])
gauge_old=S.diag(*[k**(2*e) for e in (2,3,4)])
factor=S.prod(4*k+j for j in range(2,6))/(k+1)**12
A0=(factor*gauge_new*NN*J1*J0*gauge_old).applyfunc(S.cancel)
serialized=json.loads((SRC/'exact_transfer.json').read_text())
claimed=S.Matrix([[S.sympify(a,locals={'k':k}) for a in row] for row in serialized['A0']])
check('rational_transfer_from_full_five_moment_identity',all(S.cancel(a-b)==0 for a,b in zip(A0,claimed)))
Q0=S.Poly(S.lcm([S.denom(a) for a in A0]),k).monic().as_expr()
check('least_common_denominator',S.factor(Q0)==k**2*(k+1)**16*(k+2)*(4*k+7)*(4*k+9)/16)
P0=(Q0*A0).applyfunc(S.cancel)
check('serialized_P0',all(S.expand(a-S.sympify(b,locals={'k':k}))==0 for a,b in zip(P0,[v for row in serialized['P0'] for v in row])))
A=S.zeros(3);A1=S.zeros(3)
for i in range(3):
 for j in range(3):
  numerator,denominator=map(lambda a:S.Poly(a,k),S.fraction(A0[i,j]))
  assert numerator.degree()==denominator.degree()
  degree=denominator.degree();c=numerator.LC()/denominator.LC()
  A[i,j]=c
  A1[i,j]=(numerator.nth(degree-1)-c*denominator.nth(degree-1))/denominator.LC()
check('Ainfinity_and_first_correction',A==S.Matrix([[2135104,26151808,17177664],[8588832,105201088,69095968],[34547984,423164640,277941008]]) and A1==S.Matrix([[1544048,-36063968,-60998544],[5902104,-148866608,-247840360],[22304208,-616399968,-1008509040]]))
chi=S.Poly((L*S.eye(3)-A).det(),L)
check('simple_irreducible_cubic',chi.is_irreducible and S.gcd(chi,chi.diff()).degree()==0,cubic=str(chi.as_expr()))
intervals=[(25,26),(1810,1811),(385275364,385275365)]
check('three_real_positive_root_isolators',all(chi.eval(a)*chi.eval(b)<0 for a,b in intervals),intervals=intervals)
check('trace_certificate',all(S.trace(A**j*(A1+3*A))==0 for j in range(3)))
check('ordinary_at_source_point',(S.eye(3)-A/16).det()==-1556966864)
check('restoration_limit_cubic',S.expand(x**4*((x-1)**6*(x+2)-(x+1)**6*(x-2))+4*x**4*(2*x**6-5*x**4-12*x**2-1))==0)

# Uniform denominator formula: the only cancellable changing factor is k+1.
# Check no entry has common numerator factor with all denominators at k+2,
# and determine the exact maximum k+1 pole, rather than relying on test d.
assert S.Poly(S.fraction(A0[2,2])[0],k).eval(-1)!=0
assert S.Poly(S.fraction(A0[2,2])[0],k).eval(-2)!=0
# Denominator witnesses for the other factors remain present after d scaling.
for point in [0,S.Rational(-7,4),S.Rational(-9,4)]:
 assert any(S.denom(a).subs(k,point)==0 and S.numer(a).subs(k,point)!=0 for a in A0)
check('uniform_denominator_factor_witnesses')

def qp(d):
 Q=k**2*(k+1)**max(16-2*d,0)*(k+2)**(2*d+1)*(4*k+7)*(4*k+9)/16
 P=P0*(k+1)**max(2*d-16,0)
 H=max(21,2*d+5)
 return S.Poly(Q,k),P.applyfunc(S.expand),H
Q2,P2,H2=qp(2)
for d in [2,3,4,8,9,12,27]:
 Q,P,H=qp(d);n=2*d-4;eta=min(n,12)
 assert Q.degree()==H and Q.eval(0)==0
 assert S.expand(Q2.as_expr().subs(k,k-1)*(k+1)**n-k**eta*Q.as_expr().subs(k,k-1))==0
 assert all(S.expand(v)==0 for v in P2*(k+1)**n-(k+1)**eta*P)
 check('Ore_identity_regression',d=d,H=H,dimension=3*H,eta=eta)
for d in [2,9]:
 out=json.loads((SRC/f'companion_d{d}.json').read_text());Q,P,H=qp(d)
 qshift=S.Poly(Q.as_expr().subs(k,k-1),k)
 assert out['dimension']==3*H and out['order']==H
 assert [S.Rational(a) for a in out['q_coefficients']]==[qshift.nth(j) for j in range(H+1)]
 assert [S.Matrix(v) for v in out['P_coefficients']]==[P.applyfunc(lambda a:S.Poly(a,k).nth(j)) for j in range(H+1)]
 check('serialized_companion_coefficients',d=d,dimension=3*H)

# Exact cubic field, independent regular Laurent expansion via the group
# inverse of I-A/lambda rather than the author's adjugate-series expansion.
K=S.QQ.algebraic_field((chi,L));zero=K.zero;one=K.one;la=K.unit
c=lambda a:K.convert(a)
I=[[one if i==j else zero for j in range(3)] for i in range(3)]
Z=lambda:[[zero for j in range(3)] for i in range(3)]
def add(A,B):return [[a+b for a,b in zip(ar,br)] for ar,br in zip(A,B)]
def scale(a,A):return [[a*b for b in row] for row in A]
def mat(A,B):return [[sum((a*b for a,b in zip(row,column)),zero) for column in zip(*B)] for row in A]
def mv(A,v):return [sum((a*b for a,b in zip(row,v)),zero) for row in A]
def vm(v,A):return [sum((a*b for a,b in zip(v,column)),zero) for column in zip(*A)]
def dot(a,b):return sum((u*v for u,v in zip(a,b)),zero)
def vsum(vectors,D):
 result=[zero]*D
 for vector in vectors:result=[a+b for a,b in zip(result,vector)]
 return result
def inverse(A):
 work=[row[:]+eye[:] for row,eye in zip(A,I)]
 for j in range(3):
  pivot=next(i for i in range(j,3) if work[i][j]!=zero)
  work[j],work[pivot]=work[pivot],work[j]
  denom=work[j][j];work[j]=[a/denom for a in work[j]]
  for i in range(3):
   if i!=j:
    factor=work[i][j];work[i]=[a-factor*b for a,b in zip(work[i],work[j])]
 return [row[3:] for row in work]
def decode(poly):
 value=zero
 for a in poly:value=value*la+c(S.Rational(a))
 return value
Af=[[c(A[i,j]) for j in range(3)] for i in range(3)]
chi1=3*la**2-c(770554400)*la+c(707092545536)
Pi=scale(one/chi1,add(add(mat(Af,Af),scale(la-c(385277200),Af)),scale(la**2-c(385277200)*la+c(707092545536),I)))
assert mat(Pi,Pi)==Pi and mat(Af,Pi)==scale(la,Pi)
v=[Pi[i][0]/Pi[0][0] for i in range(3)];w=Pi[0]
assert dot(w,v)==one and v[2]==v[1]**2
assert 2*v[1]**3-5*v[1]**2-12*v[1]-one==zero and v[1]!=zero
B=add(I,scale(-one/la,Af));C=scale(one/la,Af)
G0=add(inverse(add(B,Pi)),scale(-one,Pi))
assert mat(B,G0)==add(I,scale(-one,Pi)) and mat(G0,Pi)==Z()
check('cubic_projector_and_group_inverse')

for d in [2,8,9]:
 Q,P,H=qp(d);D=3*H;rho=2*d+3-H;m=-rho;s=2*d+2
 jet=json.loads((SRC/f'saddle_jets_d{d}.json').read_text())
 assert (jet['H'],jet['dimension'],jet['rho'],jet['m'])==(H,D,rho,m)
 assert [decode(a) for a in jet['v']]==v and [decode(a) for a in jet['w']]==w
 qshift=S.Poly(Q.as_expr().subs(k,k-1),k)
 qs=[c(qshift.nth(j)) for j in range(H+1)]
 Ps=[[[c(S.Poly(P[i,h],k).nth(j)) for h in range(3)]for i in range(3)] for j in range(H+1)]
 Ds=[add(scale(qs[j],I),scale(-one/la,Ps[j])) for j in range(H)]
 Es=[scale(one/la,Ps[j]) for j in range(H)]
 R=[mat(Pi,Dj) for Dj in Ds]
 b=sum((vm(w,Dj) for Dj in Ds),[])
 e=[zero]*(D-3)+v
 assert dot(b,e)==c(rho)
 def Rv(u):return [zero]*(D-3)+[sum((mv(R[j],u[3*j:3*j+3])[i] for j in range(H)),zero) for i in range(3)]
 def rowR(u):return sum((vm(u[-3:],Rj) for Rj in R),[])
 G=[G0]
 for n in range(1,max(m,3)):
  G.append(scale(-one,mat(mat(G0,C),G[-1])))
 for n in range(len(G)):
  assert add(mat(B,G[n]),mat(C,Pi if n==0 else G[n-1]))==(I if n==0 else Z())
 Areg=[];previous=[Rj for Rj in R]
 for n in range(max(m,3)):
  current=[add(add(previous[j],mat(G[n],Ds[j])),mat(Pi if n==0 else G[n-1],Es[j])) for j in range(H)]
  Areg.append(current);previous=current
 def Av(n,u):
  bottom=[zero]*3
  for j in range(H):bottom=[a+b for a,b in zip(bottom,mv(Areg[n][j],u[3*j:3*j+3]))]
  return [-a for a in u[3:]]+bottom
 def rowA(n,u):
  result=sum((vm(u[-3:],Aj) for Aj in Areg[n]),[])
  for j in range(D-3):result[j+3]-=u[j]
  return result
 # Pre-resonance solve using an ordinary 3x3 elimination in the bottom block;
 # not the author's rank-one inverse formula.
 exceptional=[e]
 for n in range(1,m):
  rhs=vsum((Av(j,exceptional[n-1-j]) for j in range(n)),D)
  alpha=c(rho+n);answer=[a/alpha for a in rhs[:-3]]
  bottom=rhs[-3:]
  for j in range(H-1):bottom=[a+b for a,b in zip(bottom,mv(R[j],answer[3*j:3*j+3]))]
  answer+=mv(inverse(add(scale(alpha,I),scale(-one,R[-1]))),bottom)
  assert [alpha*a-b for a,b in zip(answer,Rv(answer))]==rhs
  exceptional.append(answer)
  assert answer[:3*(H-1-n)]==[zero]*(3*(H-1-n))
  assert answer[3*(H-1-n):3*(H-n)]==[c(S.Rational(factorial(m-1-n),factorial(m-1)))*a for a in v]
 obstruction=vsum((Av(j,exceptional[m-1-j]) for j in range(m)),D)
 h0=[a-b/c(rho) for a,b in zip(obstruction,Rv(obstruction))]
 assert Rv(h0)==[zero]*D
 assert h0[:3*s]==[zero]*(3*s) and h0[3*s:3*s+3]==[-a/c(factorial(m-1)) for a in v]
 ah=[[decode(a) for a in row] for row in jet['lambda_coefficients']]
 hh=[[decode(a) for a in row] for row in jet['hhat_coefficients']]
 assert ah[0]==[a/c(rho) for a in b]
 assert hh[0]==[-c(factorial(m-1))*a for a in h0]
 assert dot(ah[0],e)==one
 for n in [1,2]:
  rhs=vsum((Av(j,hh[n-1-j]) for j in range(n)),D)
  assert [c(n)*a-b for a,b in zip(hh[n],Rv(hh[n]))]==rhs
  rhsrow=[-a for a in vsum((rowA(n-1-j,ah[j]) for j in range(n)),D)]
  assert [c(m+n)*a+b for a,b in zip(ah[n],rowR(ah[n]))]==rhsrow
 for n in range(3):assert sum((dot(ah[j],hh[n-j]) for j in range(n+1)),zero)==zero
 check('independent_resonance_and_all_supplied_jets',d=d,order=H,dimension=D,m=m,first_image_derivative=s,exact_vectors_checked=6)

# Check every directly represented derivative in the supplied intertwining
# witnesses, independently decoding the cubic polynomial field entries.
base=json.loads((SRC/'saddle_jets_d2.json').read_text());total=0
for d in [8,9]:
 other=json.loads((SRC/f'saddle_jets_d{d}.json').read_text());n=2*d-4
 for order in range(3):
  lhs=[decode(a) for a in other['hhat_coefficients'][order]]
  rhs=[decode(a) for a in base['hhat_coefficients'][order]]
  for j in range(min(base['H'],other['H']-n)):
   for coordinate in range(3):
    assert sum((c(S.binomial(n,h))*lhs[3*(j+h)+coordinate] for h in range(n+1)),zero)==rhs[3*j+coordinate]
    total+=1
check('canonical_jet_intertwining',exact_coordinates=total)
for file,h in hashes.items():assert sha256((SRC/file).read_bytes()).hexdigest()==h
check('source_witnesses_unchanged',files=len(hashes))
result={'status':'PASS','reported_groups':len(records),'records':records,'scope':'Exact transfer/residue/jet checks; infinite and conditional analytic claims are audited in AUDIT.md, not inferred from finite tests.'}
(HERE/'independent-check-results.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'status':'PASS','reported_groups':len(records)}),flush=True)

# Reproducibility-only fingerprint transformations. The mathematical assertions are unchanged.
# Each pair below is (reviewed-original SHA-256, current-publication SHA-256).
# eadbd668c5b3952e78640ce36bb29e6ccf627d60e7846be88fe66afe01ebac3a -> 318dd0996348df3bbe5f12bd04cb13ca1d60f6df47f54d76ad6ef54ccb889700
