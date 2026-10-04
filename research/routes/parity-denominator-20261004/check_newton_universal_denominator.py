#!/usr/bin/env python3
"""One exact N=12,k=1 q-free parity certificate; no direction search.

The 28 Newton nodes are a proof-mandated interpolation simplex, not a scan
for favorable q. Frozen source files are imported read-only, with no pycache.
"""
from __future__ import annotations
from fractions import Fraction
from functools import reduce
from hashlib import sha256
from itertools import product
import importlib.util
import json
from math import ceil, comb, factorial, gcd, lcm
from pathlib import Path
import sys
import time
sys.dont_write_bytecode = True
import sympy as sp
from sympy.polys.rings import ring
from sympy.matrices.normalforms import hermite_normal_form

START=time.monotonic()
HERE=Path(__file__).resolve().parent
SOURCE=Path(__file__).resolve().parents[1]/'signed-schur-20261004/foundations/actual-parity/actual_parity.py'
spec=importlib.util.spec_from_file_location('readonly_actual_parity',SOURCE)
mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
f=mod.load_field_class()(12)
assert f.r==2 and f.I==[1,5] and f.psi.as_expr()==sp.Symbol('x')**2-3
K=f.K
R,q1,q5=ring('q1,q5',K)
z=R.zero; one=R.one
qs=[one,q1,q5]
P=[[f.U(tuple(int(j==i) for j in range(2)),v) for v in range(1,f.h)] for i in range(2)]
C=1+ceil(sum((f.polybound(p) for p in P),Fraction()))
assert C==17
conj=lambda x:mod.conjugate_quadratic(f,x)
assert [conj(c) for c in P[0]]==P[1]
_, boundary, internal, _, _=mod.parity_basis(1)
assert boundary==[(0,0),(2,0),(0,2)] and internal==[(0,0),(1,1)]
inds=[(i,j,c) for i,j in internal for c in range(3)]
# Matrix polynomial V=(1+t^h)rho; W=(1+t^h)V.
V=[[[f.z]*(f.h+1) for _ in range(3)] for _ in range(3)]
for c in range(3): V[c][c][0]=V[c][c][f.h]=f.rat(C)
for c in range(1,3):
    for a,v in enumerate(P[c-1]): V[0][c][a]=V[c][0][a]=v
W=[[[f.z]*(2*f.h+1) for _ in range(3)] for _ in range(3)]
for c,d in product(range(3),repeat=2):
    for a,v in enumerate(V[c][d]): W[c][d][a]+=v; W[c][d][a+f.h]+=v

def moment(coeffs,i,j):
    return sum((v/f.rat((f.h*i+a+1)*(f.h*j+a+1)) for a,v in enumerate(coeffs)),f.z)
D=[[moment(W[c][d],i+u,j+v) for u,v,d in inds] for i,j,c in inds]
X=[[sum((R(moment(V[c][d],i+u,j+v))*qs[d] for d in range(3)),z) for u,v in boundary] for i,j,c in inds]

def finite_source(src,u,v):
    # Same exact Mellin finite part as the frozen source, written independently.
    assert u%f.h==v%f.h==0 and (u//f.h-v//f.h)%2==0
    e=(-1)**(u//f.h)
    direction=tuple(int(i==src) for i in range(2))
    if u==v:
        return -f.rat(e)*sum((f.U(direction,j)/f.rat(j*j) for j in range(1,u+1)),f.z)
    p=lambda n:sum((f.U(direction,j)/f.rat(j) for j in range(1,n+1)),f.z)
    return f.rat(e)*(p(v)-p(u))/f.rat(v-u)
B=[]
for i,j in boundary:
    row=[]
    for u,v in boundary:
        xx,yy=f.h*(i+u),f.h*(j+v)
        row.append(R(f.rat(Fraction(C,(xx+1)*(yy+1))))*(one+q1*q1+q5*q5)
                   +2*q1*R(finite_source(0,xx,yy))+2*q5*R(finite_source(1,xx,yy)))
    B.append(row)

# Solve the fixed 6x6 internal system once, retaining q as indeterminates.
aug=[[R(v) for v in row]+X[i][:] for i,row in enumerate(D)]
for j in range(6):
    piv=next(i for i in range(j,6) if aug[i][j])
    aug[j],aug[piv]=aug[piv],aug[j]
    pivot=aug[j][j][(0,0)]; assert aug[j][j]==R(pivot)
    aug[j]=[v/pivot for v in aug[j]]
    for i in range(6):
        if i==j: continue
        factor=aug[i][j]
        if factor: aug[i]=[a-factor*b for a,b in zip(aug[i],aug[j])]
Y=[row[6:] for row in aug]
S=[[B[i][j]-sum((X[l][i]*Y[l][j] for l in range(6)),z) for j in range(3)] for i in range(3)]
b=S[0][0]*(S[1][1]*S[2][2]-S[1][2]*S[2][1])-S[0][1]*(S[1][0]*S[2][2]-S[1][2]*S[2][0])+S[0][2]*(S[1][0]*S[2][1]-S[1][1]*S[2][0])
delta=f.det(D)
a=lcm(*range(1,26))**2
U=delta*f.rat(a**6)
assert f.cs(U)[1]==0 and f.cs(U)[0].denominator==1
U=int(f.cs(U)[0]); assert U>0
D0=a**3*U
Z=b*D0
for row in B+X:
    for p in row:
        for c in (p*a).values(): assert all(v.denominator==1 for v in f.cs(c))
for row in D:
    for c in row: assert all(v.denominator==1 for v in f.cs(c*f.rat(a)))
assert all(v.denominator==1 for c in Z.values() for v in f.cs(c))
assert max(sum(e) for e in Z)==6
# Independent fraction-free 9x9 determinant, on the exact polynomial ring.
A=[B[i]+[X[j][i] for j in range(6)] for i in range(3)]+[X[i]+[R(v) for v in D[i]] for i in range(6)]
Ai=[[p*a for p in row] for row in A]
# Pivot the fixed internal block first, limiting intermediate q degrees.
perm=list(range(3,9))+list(range(3))
F=[[Ai[i][j] for j in perm] for i in perm]
previous=one
for k in range(8):
    if not F[k][k]:
        raise AssertionError('Unexpected vanishing fixed-order Bareiss pivot')
    pivot=F[k][k]
    for i in range(k+1,9):
        for j in range(k+1,9):
            num=pivot*F[i][j]-F[i][k]*F[k][j]
            quotient,remainder=divmod(num,previous)
            assert not remainder
            F[i][j]=quotient
        F[i][k]=z
    previous=pivot
assert F[8][8]==Z

def at(p,x,y):return sum((c*f.rat(x**i*y**j) for (i,j),c in p.items()),f.z)
def translate(p,dx,dy):return sum((R(c)*(q1+dx)**i*(q5+dy)**j for (i,j),c in p.items()),z)
def delta_poly(p,axis):return translate(p,int(axis==0),int(axis==1))-p
alphas=[(i,j) for i in range(7) for j in range(7-i)]
values={(1+i,j):at(Z,1+i,j) for i,j in alphas}
coefficients=[]
newton=z
for aa,bb in alphas:
    difference=Z
    for _ in range(aa):difference=delta_poly(difference,0)
    for _ in range(bb):difference=delta_poly(difference,1)
    cc=at(difference,1,0)
    direct=sum((f.rat((-1)**(aa+bb-i-j)*comb(aa,i)*comb(bb,j))*values[(1+i,j)] for i in range(aa+1) for j in range(bb+1)),f.z)
    assert cc==direct
    coefficients.append(cc)
    binom1=one
    for j in range(aa):binom1*=q1-1-j
    binom5=one
    for j in range(bb):binom5*=q5-j
    newton+=R(cc)*binom1*binom5/f.rat(factorial(aa)*factorial(bb))
assert newton==Z
# All higher total differences vanish, certifying the finite truncation.
for aa in range(8):
    difference=Z
    for _ in range(aa):difference=delta_poly(difference,0)
    for _ in range(7-aa):difference=delta_poly(difference,1)
    assert not difference
# Ideal content, by the actual integral basis {1,sqrt(3)}, without factoring.
def ideal_hnf(elements):
    mat=f.mulmat(elements[0])
    for c in elements[1:]:mat=mat.row_join(f.mulmat(c))
    assert all(x.q==1 for x in mat)
    return hermite_normal_form(mat.applyfunc(int))
HJ=ideal_hnf([f.rat(D0)]+coefficients)
HV=ideal_hnf([f.rat(D0)]+list(values.values()))
assert HJ==HV
normJ=int(HJ.det()); assert D0**2%normJ==0
content=reduce(gcd,[D0]+[abs(int(c)) for v in coefficients for c in f.cs(v)])
integer_clearer=D0//content
exact_lcm=lcm(*[c.denominator for v in coefficients for c in f.cs(v/f.rat(D0))])
assert integer_clearer==exact_lcm
# Conjugacy and leaf-swap covariance, at the matrix and polynomial levels.
swap=lambda c:0 if c==0 else 3-c
ipos={v:i for i,v in enumerate(inds)}
pi=[ipos[(i,j,swap(c))] for i,j,c in inds]
assert all(conj(D[i][j])==D[pi[i]][pi[j]] for i,j in product(range(6),repeat=2))
Zconj=R.from_dict({e:conj(c) for e,c in Z.items()})
Zswap=R.from_dict({(j,i):c for (i,j),c in Z.items()})
assert Zconj==Zswap
Jconj=ideal_hnf([f.rat(D0)]+[conj(c) for c in coefficients])
assert Jconj==HJ
# Recover denominator lattice and verify the ideal quotient identity.
# In a quadratic field J^{-1}=conjugate(J)/Norm(J).
cols=[f.rat(HJ[0,j])+f.rat(HJ[1,j])*f.t for j in range(2)]
den_cols=[f.rat(Fraction(D0,normJ))*conj(c) for c in cols]
HD=ideal_hnf(den_cols)
assert int(HD.det())==D0**2//normJ
assert all(v.denominator==1 for u in den_cols for c in coefficients for v in f.cs(u*c/f.rat(D0)))
assert HD[0,0]==integer_clearer
# q=0 is forced by the polynomial identity despite being absent from the nodes.
# This is the unconditional positive benchmark, not a scan over directions.
b0=at(b,0,0)
assert f.sign(b0)==f.sign(conj(b0))==1
assert all(v.denominator==1 for c in den_cols for v in f.cs(c*b0))
b0_den=f.denominator(b0)
out={
 'status':'PASS','scope':'One N12 k1 symbolic q-free parity instance; no direction scan, no continuous n19 matrix, no asymptotic success claim',
 'source':{'path':str(SOURCE),'sha256':sha256(SOURCE.read_bytes()).hexdigest(),'core':mod.source_provenance()},
 'M':12,'k':1,'integral_basis':['1','sqrt(3)'],'source_indices':f.I,'C':C,
 'dimensions':{'boundary':3,'internal':6,'full':9},'a':str(a),'U':str(U),'D0':str(D0),
 'q_total_degree':6,'nonzero_monomial_count':len(Z),'newton_base':[1,0],'newton_multiindices':len(alphas),'zero_direction_excluded_from_nodes':True,
 'polynomial_integrality':True,'full_bareiss_determinant_equals_Z':True,'newton_reconstruction':True,'higher_differences_vanish':True,
 'newton_and_grid_ideal_hnf_equal':True,'joint_ideal_HNF':[[str(x) for x in row] for row in HJ.tolist()],
 'universal_denominator_ideal_HNF':[[str(x) for x in row] for row in HD.tolist()],
 'joint_ideal_norm':str(normJ),'universal_denominator_ideal_norm':str(D0**2//normJ),
 'integral_basis_gcd':str(content),'minimal_universal_rational_integer_clearer':str(integer_clearer),
 'source_conjugacy':True,'internal_leaf_swap_conjugacy':True,'Z_conjugate_equals_swapped_q':True,'joint_ideal_galois_stable':True,
 'q_zero_not_a_node_but_cleared':True,'b_zero_coefficients':f.serial(b0),'b_zero_positive_in_both_embeddings':True,'b_zero_denominator':b0_den,
 'newton_coefficients':[{'alpha':list(alpha),'coefficients':f.serial(cc)} for alpha,cc in zip(alphas,coefficients)],
 'Z_monomials':[{'q_powers':list(alpha),'coefficients':f.serial(cc)} for alpha,cc in sorted(Z.items())],
 'elapsed_seconds':round(time.monotonic()-START,3)}
path=HERE/'newton_universal_denominator_checks.json';path.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k not in ('newton_coefficients','Z_monomials')},indent=2))
