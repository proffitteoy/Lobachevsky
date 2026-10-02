#!/usr/bin/env python3
"""Independent exact regression evidence for the even-one-odd-prime theorem.

Does not import or execute the author's checker. Cyclotomic cotangents are
computed by polynomial inversion, and the distribution map is constructed by
rational matrix inversion, rather than finite differentiated geometric sums
or multiplication-orbit weights. Infinite-parameter validity is in AUDIT.md.
"""
from pathlib import Path
from hashlib import sha256
import json
from math import gcd
import sympy as S
from sympy.polys.matrices import DomainMatrix

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / 'lobachevsky-even-primepower-part-20261002'
HASHES = {
    'EVEN_SINGLE_ODD_PRIME_THEOREM.md': '989716a798b4d8ccf2018dc4eb9dd119c913f4a59037e62de662689e3c075c7c',
    'check_even_single_prime.py': '41b436bf5d222bc6c3595215217e106591e3412e0cf92019acfc26187f43d8a1',
}
records = []
checks = 0

def record(kind, **data):
    global checks
    checks += 1
    row = {'kind': kind, **data}
    records.append(row)
    print(json.dumps(row), flush=True)

def exact_rank(a):
    return DomainMatrix.from_Matrix(a).rank()

for name, expected in HASHES.items():
    assert sha256((SOURCE / name).read_bytes()).hexdigest() == expected
record('source_hashes_verified', hashes=HASHES)

x, z, lam = S.symbols('x z lam', nonzero=True)
w = x**-5 * (x*x-1)**4 * (x*x+1)
bands = {int(exponent[0])-5: int(coefficient)
         for exponent, coefficient in S.Poly(S.expand(w*x**5), x).terms()}
assert bands == {-5: 1, -3: -3, -1: 2, 1: 2, 3: -3, 5: 1}
record('weight_factorization_exact', bands=bands)

# Independently differentiate q in real space, including wrap-around.
for m in [3, 5, 6, 9, 10, 12, 15, 20, 27, 28, 33]:
    N = 4*m
    C = S.zeros(2*m, m)
    for b in range(m):
        for shift, coefficient in bands.items():
            j = (4*b+2+shift) % N
            C[(j-1)//2, b] += coefficient
    E = S.zeros(m)
    for b in range(m):
        E[b,(b+1)%m] = 1
    D = S.eye(m)-E.T
    A, B = (E+3*S.eye(m))*D, -(3*E+S.eye(m))*D
    assert C[0::2,:] == A and C[1::2,:] == B
    assert (3*E+S.eye(m))*A + (E+3*S.eye(m))*B == S.zeros(m)
record('stencil_and_range_identity', tested_m=[3,5,6,9,10,12,15,20,27,28,33])

# p=3: explicitly apply the twisted shift to (A,0,C), then enforce the
# appropriate two unit-value ratios. This also checks the wrap coefficient.
a, c = S.symbols('a c')
v = S.Matrix([a, 0, c])
E = S.Matrix([[0,1,0],[0,0,1],[lam,0,0]])
h1 = (E+2*S.eye(3)-3*E.inv())*v
h3 = (-3*E+2*S.eye(3)+E.inv())*v
conditions = S.Matrix([h1[1]-z*h1[0], h3[2]-z*h3[1]])
C = conditions.jacobian([a,c])
assert C == S.Matrix([[-(3+2*z), 1+3*z/lam],[-(3*lam+z),2+3*z]])
determinant = S.factor(C.det().subs(lam,z**3))
assert S.expand(z*determinant/3) == z**4-2*z**3-z**2-2*z+1
assert S.cancel(determinant - 3*(z*z+z+1)*(z*z-3*z+1)/z) == 0
# Cyclotomic gcd check complements, but does not replace, the root argument.
for exponent in range(11):
    assert S.gcd(S.Poly(z*determinant/3,z), S.Poly(z**(2**exponent)-1,z)).degree() == 0
record('exceptional_bloch_determinant', determinant=str(determinant), dyadic_orders_through=1024)

# Rectangular uniqueness is checked on all complex input coordinates, with no
# oddness or primitive input support assumption.
for p, m in [(3,3),(3,6),(3,9),(3,15),(3,24),(3,81),
             (5,5),(5,10),(5,25),(5,40),(7,7),(7,21),(7,56),(11,22),(13,39)]:
    E = S.zeros(m)
    for b in range(m): E[b,(b+1)%m] = 1
    A, B = E+2*S.eye(m)-3*E.T, -3*E+2*S.eye(m)+E.T
    R = S.Matrix([list(A[b,:]) for b in range(m) if (4*b+1)%p]
                 + [list(B[b,:]) for b in range(m) if (4*b+3)%p])
    rank = exact_rank(R)
    assert rank == m-1 and R*S.ones(m,1) == S.zeros(R.rows,1)
    record('rectangular_rank', p=p, m=m, rank=rank)

# A full rational inversion on the odd-index function space. Unlike the
# author's orbit implementation, P is a direct matrix for f(j) -> f(p*j).
for e,p,k in [(1,3,1),(2,3,1),(3,3,1),(4,3,1),(1,3,2),(2,3,2),
             (1,3,3),(1,5,1),(2,5,1),(3,5,1),(1,5,2),(2,5,2),
             (1,7,1),(2,7,1),(1,7,2),(1,11,1),(2,13,1)]:
    M = 2**e*p**k
    N, m = 2*M, M//2
    odd = list(range(1,N,2))
    pos = {j:i for i,j in enumerate(odd)}
    P = S.zeros(M)
    for i,j in enumerate(odd): P[i,pos[(p*j)%N]] = 1
    R = (S.eye(M)-P/p).inv()
    columns = [b for b in range(m) if (2*b+1)%p]
    W = S.zeros(M,len(columns))
    for t,b in enumerate(columns):
        for shift,coefficient in bands.items():
            W[pos[(4*b+2+shift)%N],t] += coefficient
    J = [i for i,j in enumerate(odd) if j%p]
    K = (R*W).extract(J,list(range(len(columns))))
    rank = exact_rank(K)
    assert rank == len(columns)
    # Check the canonical distribution decomposition H=F+G symbolically on
    # every primitive-supported input column whenever the constraints vanish:
    # F=-(R-I)W is L-periodic without needing a zero relation.
    F = -(R-S.eye(M))*W
    L = N//p
    for i,j in enumerate(odd): assert F[i,:] == F[pos[(j+L)%N],:]
    record('full_input_corrected_rectangular_map', M=M,e=e,p=p,k=k,
           rows=K.rows,columns=K.cols,rank=rank,tail_period=L)

# Exact original trigonometric-product columns. No cotangent reduction is
# needed for these ranks: expand (s^2ar-s^-2ar)(s^r-s^-r)^4(s^r+s^-r)
# and reduce in Q[x]/Phi_(2M). This polynomial is 64*i*T_(M,a).
ORIGINAL_CASES = [6,10,12,18,20,24,28,36,40,48,54,56,72,100,108,192]
for M in ORIGINAL_CASES:
    N = 2*M
    phi = S.Poly(S.cyclotomic_poly(N,x),x,domain=S.QQ)
    degree = phi.degree()
    powers = []
    power = S.Poly(1,x,domain=S.QQ)
    for j in range(N):
        powers.append(S.Matrix([power.nth(r) for r in range(degree)]))
        power = (power*S.Poly(x,x,domain=S.QQ)).rem(phi)
    allowed = [a for a in range(1,M//2) if gcd(a,M)==1]
    columns = []
    for a in allowed:
        counts = [0]*N
        for r in range(1,M):
            for shift,coefficient in bands.items():
                counts[((2*a+shift)*r)%N] += coefficient
                counts[((-2*a+shift)*r)%N] -= coefficient
        column = S.zeros(degree,1)
        for j,coefficient in enumerate(counts):
            if coefficient: column += coefficient*powers[j]
        columns.append(column)
    A = S.Matrix.hstack(*columns)
    rank = exact_rank(A)
    assert rank == len(allowed)
    row = dict(M=M, field_degree=degree, dimension=len(allowed), rank=rank,
               covered_by_theorem=len(S.factorint(M//(M & -M)))==1)
    # Check the cotangent normalization independently by modular inversion.
    if M <= 56:
        cot = {}
        for j in range(1,N,2):
            numerator = -S.Poly(x**j+1,x,domain=S.QQ)
            denominator = S.Poly(x**j-1,x,domain=S.QQ)
            value = (numerator*S.invert(denominator,phi)).rem(phi)
            cot[j] = S.Matrix([value.nth(r) for r in range(degree)])
        for t,a in enumerate(allowed):
            column = S.zeros(degree,1)
            for shift,coefficient in bands.items():
                column += coefficient*cot[(2*a+shift)%N]
                column -= coefficient*cot[(-2*a+shift)%N]
            assert column == columns[t]
        row['cotangent_identity_via_polynomial_inverse'] = True
    record('original_product_full_rank',**row)

# Uniform p>=5 modular geometry is elementary; finite tests guard transcription.
for p in list(S.primerange(5,150)):
    alpha, beta = (-pow(4,-1,p))%p,(-3*pow(4,-1,p))%p
    assert len({alpha,(alpha-1)%p,beta,(beta-1)%p}) == 4
record('defect_residue_regressions', primes=list(S.primerange(5,150)))

# Confirm sources were not changed at any point during the audit.
for name, expected in HASHES.items():
    assert sha256((SOURCE / name).read_bytes()).hexdigest() == expected
record('source_hashes_unchanged')
result = {'status':'PASS','checks':checks,'records':records,
          'warning':'Finite exact regressions; the all-parameter proof audit is in AUDIT.md.'}
(HERE/'independent-check-results.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'status':'PASS','checks':checks}),flush=True)
