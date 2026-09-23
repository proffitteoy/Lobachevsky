"""Exact symbolic checks for the connection-derived global monodromy matrices."""
import sympy as s
import json, platform
from pathlib import Path
q,Z=s.symbols('q Z',nonzero=True)
h=2*s.sqrt(3)*s.I*q
C=s.Matrix([[q*q/2,-q,1,0],[-q*q/2,0,1,0],[q*q/2,q,1,0],[-10*Z,-3*q*q/2,0,1]])
P=s.Matrix(4,4,lambda j,k:h**(j-k)/s.factorial(j-k) if j>=k else 0)
T=s.simplify(C*P*C.inv())
v=s.sqrt(3)*s.I
D=s.diag((-1+v)/2,-1,(-1-v)/2,1)
e=s.Matrix([[0,0,0,1]])
V=s.Matrix.vstack(*[s.simplify(e*T**j) for j in range(4)])
U=s.simplify(V*T*V.inv())
A=s.simplify(V*D*V.inv())
B=(U*A).inv()
expected_U=s.Matrix([[0,1,0,0],[0,0,1,0],[0,0,0,1],[-1,4,-6,4]])
expected_A=s.Matrix([[1,0,0,0],[4,-6,4,-1],[18,-35,24,-6],[60,-120,81,-20]])
assert U==expected_U and A==expected_A
I=s.eye(4)
assert A*B*U==I and A**6==I and B**2==I
assert (B-I).rank()==1
assert (U-I)**4==s.zeros(4) and (U-I)**3!=s.zeros(4)
assert all(x.is_Integer for M in (A,B,U) for x in M)
L=s.Matrix([[-6,1,0,0],[-20,0,1,0],[-49,0,0,1],[-3,6,-4,1]])
assert L*B*L.inv()==s.diag(1,1,1,-1)
assert s.simplify(V.det())==864*q**3
assert s.simplify(C.det())==-2*q**3
# Homogeneous irreducibility: distinct diagonal eigenvalues at x=0, and
# no nonempty proper coordinate subspace is invariant at infinity.
T3=T[:3,:3]
nonzero=[s.simplify(T3[i,j])!=0 for i in range(3) for j in range(3) if i!=j]
assert all(nonzero)
rows={'python':platform.python_version(),'sympy':s.__version__,'status':'all exact assertions passed','matrices':{'M0':A.tolist(),'M108':B.tolist(),'Minfinity':U.tolist(),'local_108_chart':L.tolist()},'jordan_ranks_at_infinity':[((U-I)**k).rank() for k in range(1,5)],'connection_determinant':str(s.factor(C.det())),'orbit_basis_determinant':str(s.simplify(V.det())),'relation':'M0*M108*Minfinity=I','homogeneous_off_diagonal_entries_nonzero':all(nonzero)}
Path(__file__).resolve().parent.parent.joinpath('results/monodromy_checks.json').write_text(json.dumps(rows,default=str,indent=2))
print(json.dumps(rows,default=str,indent=2))
