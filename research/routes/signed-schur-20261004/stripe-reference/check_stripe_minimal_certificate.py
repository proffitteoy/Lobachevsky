"""One exact diagnostic, M=4,k=1,A=1. No asymptotic inference."""
import json
from pathlib import Path
import sympy as s
from sympy.matrices.normalforms import hermite_normal_form
from sympy.polys.matrices import DomainMatrix
from sympy.polys.matrices.normalforms import smith_normal_decomp
M,k,A=4,1,1
L=M*k
V=[(p,q) for p in range(L+1) for q in range(L+1) if (p-q)%M==0]
X=sorted({(p+j,q+j) for p,q in V for j in (0,1,2)}-set(V))
W=V+X;D=len(V);e=len(X)
H=s.Matrix([[s.Rational(1,(p+r+A)*(q+t+A)) for r,t in V] for p,q in V])
T=s.Matrix([[s.Rational(1,(p+r+A)*(q+t+A)) for r,t in X] for p,q in V])
H1=s.Matrix([[s.Rational(1,(p+r+A+1)*(q+t+A+1)) for r,t in V] for p,q in V])
H2=s.Matrix([[s.Rational(1,(p+r+A+2)*(q+t+A+2)) for r,t in V] for p,q in V])
P=H.inv()*T;S1=H.inv()*H1;S2=H.inv()*H2
cut=2*L+A+2
d=int(s.ilcm(*range(1,cut+1)))**2
G=(d*H).applyfunc(s.Integer);F=(d*T).applyfunc(s.Integer)
J=G.row_join(F)
Hb=hermite_normal_form(J)
C=Hb.inv()*G
assert all(a.q==1 for a in C)
assert all(a.q==1 for a in C*P)
delta=C.det()
# A primitive Z-basis of the exact projection kernel.
sm,u,v=smith_normal_decomp(DomainMatrix.from_Matrix(J).convert_to(s.ZZ))
Vsmith=v.to_Matrix(); R=Vsmith[:,D:]
assert J*R==s.zeros(D,e)
assert abs(Vsmith.det())==1
z=s.symbols('z')
MQ=s.zeros(D+e,D)
for j,(p,q) in enumerate(V):
 for a,c in [(0,1),(1,-z),(2,1)]:MQ[W.index((p+a,q+a)),j]+=c
assert C*(s.eye(D).row_join(P))*MQ==C*(s.eye(D)-z*S1+S2)
I=[j for j,(p,q) in enumerate(V) if (p+2,q+2) in set(V)]
E=[j for j in range(D) if j not in I]
assert len(E)==4*k and e==4*k+2
whole=MQ[:,I].row_join(R).row_join(MQ[:,E])
rows=I+E+list(range(D,D+e)); whole=whole[rows,:]
b=len(I); A0=whole[:b,:b]
assert A0.det()==1
small=whole[b:,b:]-whole[b:,:b]*A0.inv()*whole[:b,b:]
assert small.shape==(8*k+2,8*k+2)
assert all(s.Poly(v,z).domain==s.ZZ for v in small)
# Check determinant identity at the actual M=4 source z=0; the all-order proof
# is in the accompanying note and does not rely on this specialization.
U0=delta*(s.eye(D)+S2).det()
small0=small.subs(z,0).det(method='domain-ge')
assert abs(small0)==U0
new_primes=list(s.factorint(H.det().p))
assert all(S1[0,1].q%p==0 for p in new_primes)
record={'parameters':{'M':M,'k':k,'A':A},'basis_V':V,'dimension':D,'external_count':e,'pencil_edge_columns':len(E),'all_prime_presentation_order':small.rows,'det_H':str(H.det()),'det_H_numerator_factors':{str(p):int(a) for p,a in s.factorint(H.det().p).items()},'compressed_t_entry_row_constant_column_y4':str(S1[0,1]),'reference_moment_cutoff':cut,'projection_index':str(delta),'projection_index_factors':{str(p):int(a) for p,a in s.factorint(delta).items()},'projection_index_new_part':str(s.prod(p**a for p,a in s.factorint(delta).items() if p>cut)),'primitive_kernel_verified':True,'whole_polynomial_pencil_lift_verified':True,'integer_small_presentation_verified':True,'small_determinant_z0':str(small0),'U_z0':str(U0),'all_assertions_passed':True}
Path(__file__).with_name('minimal_certificate.json').write_text(json.dumps(record,indent=2))
print(json.dumps(record,indent=2))
