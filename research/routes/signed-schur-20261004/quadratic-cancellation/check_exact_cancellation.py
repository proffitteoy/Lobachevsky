#!/usr/bin/env python3
"""Fixed small exact identities, no q search and no asymptotic experiment."""
from pathlib import Path
import sympy as s
import itertools,json,math
x=s.symbols('x')
checks=[]
for A,n in ((1,3),(7,2)):
    H=s.Matrix(n,n,lambda i,j:s.Rational(1,A+i+j))
    P=H.inv()*s.Matrix(n,n+2,lambda i,j:s.Rational(1,A+i+j))
    p=s.Poly(s.jacobi(n,0,A-1,2*x-1),x)
    pp=s.Poly(s.jacobi(n+1,0,A-1,2*x-1),x)
    cn=int(p.LC()); cp=int(pp.LC())
    g=math.gcd(*[int(t) for t in (pp-p).all_coeffs()])
    delta=cn*cp//g
    actual=1
    for I in itertools.combinations(range(n+2),n):
        actual=s.ilcm(actual,P[:,list(I)].det().q)
    assert actual==delta
    Lam=cn*(2*n+A)*(2*n+A+1)
    ratio=g*(n+1)*(n+A)*(2*n+A)*(2*n+A+1)
    assert Lam**2==delta*ratio
    checks.append({'A':A,'n':n,'projection_image_index':delta,'Jacobi_minor_content':g,'old_to_new_clearer_base':ratio})
# One rational half-period case: h=6,a=3,z=0, Q=1+t^2 divides 1+t^6.
# n=4,b=1 is solely an exact matrix-identity check, not an analytic-family test.
n=4;a=3;z=s.Integer(0)
H=s.Matrix(n,n,lambda i,j:s.Rational(1,1+i+j)); HI=H.inv()
J1=HI*s.Matrix(n,n,lambda i,j:s.Rational(1,2+i+j))
S2=HI*s.Matrix(n,n,lambda i,j:s.Rational(1,3+i+j))
J=s.kronecker_product(J1,J1); G=s.kronecker_product(H,H)
A=s.eye(n*n)-z*J+s.kronecker_product(S2,S2)
R=A-(s.eye(n*n)-z*J+J*J); Z=J**a
F=s.eye(n*n)-J**2+J**4
assert (s.eye(n*n)+Z*Z-(s.eye(n*n)+J*J)*F).is_zero_matrix
AI=A.inv()
assert (F-AI-Z*AI*Z-AI*(R*F+(Z*R-R*Z)*AI*Z)).is_zero_matrix
B=s.zeros(n*n,1);B[0]=1
Ba=s.zeros(n*n,1);Ba[a*n+a]=1
assert Z*B==Ba
finite_sum=s.Rational(1,1)-s.Rational(1,9)+s.Rational(1,25)
assert (B.T*G*F*B)[0]==finite_sum
assert R.rank()==2*n-1
# The same fixed matrix: exact unimodular bulk elimination and sparse border.
I=[p*n+q for p in range(n-2) for q in range(n-2)]
EE=[j for j in range(n*n) if j not in I]
AII=A.extract(I,I); assert AII.det()==1
Red=A.extract(EE,EE)-A.extract(EE,I)*AII.inv()*A.extract(I,EE)
Bred=B.extract(EE,[0])-A.extract(EE,I)*AII.inv()*B.extract(I,[0])
Bared=Ba.extract(EE,[0])-A.extract(EE,I)*AII.inv()*Ba.extract(I,[0])
assert Red.det()==A.det()
assert len(EE)==4*n-4
assert [(EE[j],Bred[j]) for j in range(len(EE)) if Bred[j]]==[(2*n+2,-1)]
assert [(EE[j],Bared[j]) for j in range(len(EE)) if Bared[j]]==[(3*n+3,1)]
u=(B.T*G*(F-AI-Z*AI*Z)*B)[0]
assert u>0
out={'status':'PASS','projection_lattice_checks':checks,'half_period_defect_identity':{'n':n,'h':6,'z':0,'edge_rank':int(R.rank()),'paired_schur_sum_positive':True,'paired_schur_sum':str(u)},'bulk_elimination':{'full_size':n*n,'reduced_size':len(EE),'bulk_determinant':1,'same_determinant':True,'sparse_two_channel_border':True},'scope':'Exact lattice and resolvent identities only; no q search; no budget claim'}
Path(__file__).with_name('exact_checks.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(out,ensure_ascii=False))
