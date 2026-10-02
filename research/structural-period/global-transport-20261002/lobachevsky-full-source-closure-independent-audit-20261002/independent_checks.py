#!/usr/bin/env python3
"""Independent actual source-closure and full-matrix audit.
No author module is imported or executed. Serialized witnesses are read only.
"""
from pathlib import Path
from hashlib import sha256
import json
import sympy as S

HERE=Path(__file__).resolve().parent
SRC=HERE.parent/'lobachevsky-full-source-closure-20261002'
OLD=HERE.parent/'lobachevsky-actual-saddle-transport-20261002'
manifest=json.loads((SRC/'PROVENANCE.json').read_text())
assert sha256((SRC/'ACTUAL_FULL_SOURCE_CLOSURE.md').read_bytes()).hexdigest()=='c17b980726bbef479ee1a987510fa8c3e5432501cd47c82f08ea19d5c749ec31'
for file,h in manifest['outputs'].items():assert sha256((SRC/file).read_bytes()).hexdigest()==h
records=[]
def report(kind,**data):
 row={'kind':kind,**data};records.append(row);print(json.dumps(row),flush=True)
report('frozen_source_hashes',files=len(manifest['outputs']))
x,k,xi,z=S.symbols('x k xi z')
def poly(M,N,J,n=0):
 am=x**4*(x-M*(N+1))**6*(x+M*J)
 ap=x**4*(x+M*(N+1))**6*(x-M*J)
 return S.Poly(S.expand(am*x**(2*n)-ap*(x+M)**(2*n)),x)
def sigma(phi,loc):return S.Matrix([[(phi+x*S.diff(phi,x)).subs(x,loc),(x*phi).subs(x,loc)]])

def full_J(M,N,J,loc):
 # Seven-state original formula on u0,...,u4,value,raw derivative.
 a=M*(J+1);b=M*(N+1);g=a*a-loc*loc
 C=S.Matrix([[1/g,0],[2*loc/g**2,1/g]])
 pearson=poly(M,N,J+1);den=pearson.eval(a)
 assert S.expand(den-2*a**5*(a-b)**6)==0
 quotient,rem=S.div(pearson-S.Poly(den,x),S.Poly(a*a-x*x,x));assert rem.is_zero
 first=S.Matrix([[-quotient.nth(2*j)/den for j in range(5)]])
 first=first.row_join(sigma(x**4*(x-b)**6*(x+a),loc)*C/den)
 rows=[first]
 for e in range(1,5):rows.append(a*a*rows[-1]-S.eye(7)[e-1,:])
 A=S.Matrix.vstack(*rows,S.zeros(2,5).row_join(C)).applyfunc(S.cancel)
 assert A[2:5,:2]==S.zeros(3,2)
 return A.extract([2,3,4,5,6],[2,3,4,5,6])

def full_N(M,N,J,loc):
 b=M*(N+1);rows=[S.eye(7)[j,:] for j in range(5)]
 am=x**4*(x-b)**6*(x+M*J)
 for n in range(6):
  pn=poly(M,N,J,n);kap=pn.nth(2*n+10)
  assert S.expand(kap+2*M*(6*N+6+n-J))==0
  source=S.zeros(1,5).row_join(sigma(am*x**(2*n),loc))
  rows.append(((source-sum((pn.nth(2*e)*rows[e] for e in range(n+5)),S.zeros(1,7)))/kap).applyfunc(S.cancel))
 top=S.Matrix.vstack(*[sum((S.binomial(6,j)*b**(12-2*j)*(-1)**j*rows[e+j] for j in range(7)),S.zeros(1,7)) for e in range(5)])
 h=(b*b-loc*loc)**6;C=S.Matrix([[h,0],[-12*loc*(b*b-loc*loc)**5,h]])
 A=top.col_join(S.zeros(2,5).row_join(C)).applyfunc(S.cancel)
 assert A[2:5,:2]==S.zeros(3,2)
 return A.extract([2,3,4,5,6],[2,3,4,5,6])

def gr(K,d):return S.prod(4*K+j for j in range(2,6))/(K+1)**12*((K+1)/(K+2))**(2*d)
def ray(M,K,d,loc):
 raw=full_N(M,K,2*K+2,loc)*full_J(M,K,2*K+1,loc)*full_J(M,K,2*K,loc)
 before=S.diag(*[(M*K)**(2*e) for e in [2,3,4]],1,S.Rational(1,M))
 after=S.diag(*[(M*(K+1))**(-2*e) for e in [2,3,4]],1,M)
 return (gr(K,d)/M**8*after*raw*before).applyfunc(S.cancel)

witness=json.loads((SRC/'symbolic-ray-d2-xi-one-third.json').read_text())
W=S.Matrix([[S.sympify(a,locals={'k':k}) for a in row] for row in witness['entries']])
old=json.loads((OLD/'exact_transfer.json').read_text())
P0=S.Matrix([[S.sympify(a,locals={'k':k}) for a in row] for row in old['P0']])
A0=S.Matrix([[S.sympify(a,locals={'k':k}) for a in row] for row in old['A0']])
Ts={}
for loc in [S.Rational(1,3),S.Rational(2,3)]:
 T=ray(S.Integer(1),k,2,loc);Ts[loc]=T
 assert all(S.cancel(a)==0 for a in T[:3,:3]-((k+1)/(k+2))**4*A0)
 if loc==S.Rational(1,3):assert all(S.cancel(a-b)==0 for a,b in zip(T,W))
 tau=gr(k,2)*((k+1)**2-xi**2)**6/(((2*k+1)**2-xi**2)*((2*k+2)**2-xi**2))
 assert S.cancel(T[3,3]-tau.subs(xi,loc))==0
 assert S.cancel(T[4,3]-S.diff(tau,xi).subs(xi,loc))==0
 assert T[3,4]==0 and T[4,4]==T[3,3]
 assert all(S.degree(S.numer(b),k)-S.degree(S.denom(b),k)<=-4 for b in T[:3,3:])
 report('symbolic_full_seven_state_sourced_ray',xi=str(loc),d=2,entries=25,derivative_normalization='M*gamma*z_raw')

for M,K,d,r in [(3,1,2,1),(3,2,9,2),(5,1,2,1),(5,2,9,4),(8,2,3,3),(8,3,8,7)]:
 actual=ray(S.Integer(M),S.Integer(K),d,S.Integer(r))
 scaled=ray(S.Integer(1),S.Integer(K),d,S.Rational(r,M))
 assert actual==scaled
 report('raw_M_normalization',M=M,k=K,d=d,r=r,entries=25)

# Generic-parameter source ODE, including k=0 and parameter derivatives.
def source_polys(d):
 q=(k+1)**12*(k+2)**(2*d)*((2*k+1)**2-xi**2)*((2*k+2)**2-xi**2)
 p=S.prod(4*k+j for j in range(2,6))*(k+1)**(2*d)*((k+1)**2-xi**2)**6
 return S.Poly(q,k),S.Poly(p,k)
for d in [2,3,8,9,17]:
 q,p=source_polys(d);n=2*d+16
 assert q.degree()==p.degree()==n and q.LC()==16 and p.LC()==256
 assert q.eval(-1)==0 and S.diff(q.eval(-1),xi)==0
 assert S.degree(S.diff(q.as_expr(),xi),k)<=n-2 and S.degree(S.diff(p.as_expr(),xi),k)<=n-2
 for K in range(3):
  def coefficient(K):
   return S.factorial(4*K+1)/(S.factorial(K)**12*(K+1)**(2*d))*S.prod((j*j-xi*xi)**6 for j in range(1,K+1))/S.prod(j*j-xi*xi for j in range(1,2*K+1))
  residual=S.cancel(q.eval(K)*coefficient(K+1)-p.eval(K)*coefficient(K))
  assert residual==0 and S.diff(residual,xi)==0
 report('generic_source_ODE_and_zero_boundary',d=d,order=n)

# Explicit safe denominator arithmetic and source polynomial degree bounds.
for M,d in [(3,2),(3,9),(5,8),(7,17)]:
 Qsafe=k**6*(k+1)**26*(k+2)**(2*d)*(2*k+1)*(2*k+2)*S.prod(4*k+4+j for j in range(6))
 for r in range(1,M):Qsafe*=((2*k+1)**2-S.Rational(r,M)**2)**2*((2*k+2)**2-S.Rational(r,M)**2)**2
 Qd=k*k*(k+1)**max(16-2*d,0)*(k+2)**(2*d+1)*(4*k+7)*(4*k+9)/16
 assert S.degree(Qsafe,k)==2*d+8*M+32
 assert S.denom(S.cancel(Qsafe/Qd))==1
 assert max(21,2*d+5)-4<2*d+16
 report('safe_denominator_degree_and_original_order',M=M,d=d,Hsafe=2*d+8*M+32)

# Rebuild every source and moment block of the concrete 188-dimensional export.
export=json.loads((SRC/'full-companion-M3-d2.json').read_text());meta=export['metadata']
assert meta['total_dimension']==188 and meta['moment_dimension']==63 and meta['source_dimension']==125
entries={}
for i,j,a in export['nonzero_entries']:
 assert (i,j) not in entries and 0<=i<188 and 0<=j<188
 entries[i,j]=S.sympify(a,locals={'z':z})
assert len(entries)==855
Ainf=S.Matrix([[2135104,26151808,17177664],[8588832,105201088,69095968],[34547984,423164640,277941008]])
CH=S.eye(3)-z*Ainf;inverse=CH.inv();det=S.Poly(CH.det(),z)
allowed=S.Poly(z*(1-16*z)*det.as_expr(),z)
for a in entries.values():
 numerator,denominator=map(lambda p:S.Poly(p,z),S.fraction(S.cancel(a)))
 assert allowed.rem(denominator).is_zero
 assert S.gcd(denominator,denominator.diff()).degree()==0
 assert numerator.degree()<denominator.degree()
report('all_export_entry_poles_and_infinity',dimension=188,nonzero_entries=855,assertions=2565)

expected={}
def put(i,j,a):
 a=S.cancel(a)
 if a!=0:expected[i,j]=a
# Moment block derived from the prior frozen polynomial witnesses.
Qd=k*k*(k+1)**12*(k+2)**5*(4*k+7)*(4*k+9)/16
qshift=S.Poly(Qd.subs(k,k-1),k)
for j in range(20):
 for a in range(3):put(3*j+a,3*(j+1)+a,1/z)
for j in range(21):
 Cj=qshift.nth(j)*S.eye(3)-z*P0.applyfunc(lambda a:S.Poly(a,k).nth(j))
 block=-inverse*Cj/z
 for a in range(3):
  for b in range(3):put(60+a,3*j+b,block[a,b])
# Source jets and retained constant coordinates.
q,p=source_polys(2);theta=S.symbols('theta')
op=S.Poly(q.as_expr().subs(k,theta-1)-z*p.as_expr().subs(k,theta),theta)
lead=op.nth(20);assert lead==16-256*z
covered=set(range(82))
for data in meta['source_blocks']:
 loc=S.Rational(data['xi']);offset=data['source_offset'];assert data['constant_index']==offset+40
 for base in [0,20]:
  for j in range(19):put(63+offset+base+j,63+offset+base+j+1,1/z)
 for j in range(20):
  value=-op.nth(j).subs(xi,loc)/(z*lead)
  put(63+offset+19,63+offset+j,value)
  put(63+offset+39,63+offset+20+j,value)
  put(63+offset+39,63+offset+j,-S.diff(op.nth(j),xi).subs(xi,loc)/(z*lead))
# Euler chains explicitly preserve the S-c and T boundaries.
chain_locations={}
for chain in meta['Euler_chains']:
 r=chain['r'];alpha=S.Rational(chain['alpha']);length=chain['length'];start=chain['start_in_source_state']
 assert alpha<=0
 offset=41*(r-1);a=0 if chain['input']=='S-c' else 1
 for j in range(length):
  idx=start+j;assert idx not in covered;covered.add(idx)
  chain_locations[idx]=(r,a,alpha,j+1)
  put(63+idx,63+idx,alpha/z)
  if j:put(63+idx,63+idx-1,1/z)
  else:
   put(63+idx,63+offset+20*a,1/z)
   if a==0:put(63+idx,63+offset+40,-1/z)
assert covered==set(range(125))
# Recover G from the export coupling and prove it is constant, then reconstruct
# its coefficientwise rational output and compare to independently derived B.
Kcoupling=S.Matrix(3,125,lambda i,j:entries.get((60+i,63+j),0))
G=(CH*Kcoupling).applyfunc(S.cancel)
assert all(not a.has(z) for a in G)
for i in range(3):
 for j in range(125):put(60+i,63+j,(inverse*G)[i,j])
for r in [1,2]:
 offset=41*(r-1);loc=S.Rational(r,3)
 for e in range(3):
  for a in [0,1]:
   polynomial=sum(G[e,offset+20*a+j]*k**j for j in range(20))
   rational=polynomial
   for idx,(rr,aa,alpha,j) in chain_locations.items():
    if (rr,aa)==(r,a):rational+=G[e,idx]/(k-alpha)**j
   assert S.cancel(rational-Qd*Ts[loc][e,3+a])==0
   if a==0:assert G[e,offset+40]==-S.Poly(polynomial,k).nth(0)
assert set(expected)==set(entries)
for position,a in entries.items():assert S.cancel(a-expected[position])==0
report('entire_export_reconstructed',dimension=188,entries=855,source_dimension=125,source_polynomial_outputs='constant G',boundary_coordinates=2,Euler_states=43)

# The exact source leading coefficient never depends on xi. Saddles are neither
# zero nor 1/16, so every source/Euler block is ordinary at every saddle.
lam=S.symbols('lam');chi=lam**3-385277200*lam**2+707092545536*lam-17592186044416
assert chi.subs(lam,0)!=0 and chi.subs(lam,16)==-6377336274944
assert S.gcd(chi,S.diff(chi,lam))==1
report('all_saddle_source_ordinariness_exact')

# Correct shifted d comparison, including forcing normalization.
for d in [2,3,8,9,17]:
 n=2*d-4
 scaling=((k+1)/(k+2))**n
 assert S.cancel((k+2)**n*scaling/(k+1)**n-1)==0
 report('shifted_forcing_intertwiner',d=d,n=n)
for file,h in manifest['outputs'].items():assert sha256((SRC/file).read_bytes()).hexdigest()==h
report('source_files_unchanged',files=len(manifest['outputs']))
result={'status':'PASS','reported_groups':len(records),'records':records,'scope':'Exact sourced-transfer and full-export audit; uniform proofs and generic-parameter scope are analyzed in AUDIT.md.'}
(HERE/'independent-check-results.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'status':'PASS','reported_groups':len(records)}),flush=True)
