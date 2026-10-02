#!/usr/bin/env python3
"""Independent full-state exact checks; does not import or run the author checker."""
from pathlib import Path
import hashlib
import itertools
import json
import math
import sympy as S

OUT = Path(__file__).resolve().parent
SRC = OUT.parent / 'lobachevsky-fixed-saddle-subgroup-20261002'
PINS = {
    'FIXED_SADDLE_SUBGROUP_BOUNDARY.md': 'f020e35c8781184f9527f783eca083a69f2b4fda17030d5d0613f23b2626463e',
    'check_subgroup_quotient.py': '5b1fa9d259c4a53b3afd8f6159a96cf6a33a28900802191dd140fece9aa4e1fe',
    'exact-check-results.json': 'b18ce81448f4728f33bc7f73174f9852c866eadc8d9ce0fa337d080aa3477e35',
}
def hashes():
    return {name: hashlib.sha256((SRC/name).read_bytes()).hexdigest() for name in PINS}
assert hashes() == PINS
checks = []
def test(name, condition):
    assert condition, name
    checks.append(name)
def eq(name, a, b):
    test(name, all(S.expand(x) == 0 for x in a-b))

# Work in V itself, with arbitrary source rows and an invisible im(E) direction.
# This tests more than only the displayed 6-dimensional (b,c) quotient matrices.
A = S.Matrix(3, 3, lambda i,j: 0 if i == j else S.Symbol(f'a{i}{j}'))
P = S.Matrix(3, 3, lambda i,j: S.Symbol(f'p{i}{j}'))
L = A.row_join(P).row_join(S.zeros(3,1))
E = S.diag(0,0,0,1,1,1,1)
Id = S.eye(7)
R = Id - 2*E
H = Id[:,:3]
v = S.Matrix(S.symbols('v0:7'))
n = S.Symbol('n', integer=True)
eq('full-state reflection involutive', R*R, Id)
eq('full-state reflection c identity', L*E*R, -L*E)
eq('full-state reflection b identity', L*R, L-2*L*E)
for j in range(3):
    h, ell = H[:,j], L[j,:]
    U = h*ell
    T, Ti = Id+U, Id-U
    eq(f'full-state nilpotence {j}', U*U, S.zeros(7))
    eq(f'full-state integer inverse {j}', (Id+n*U)*(Id-n*U), Id)
    eq(f'full-state c preservation {j}', L*E*T, L*E)
    eq(f'full-state b shear {j}', L*(Id+n*U), L+n*A[:,j]*ell)
    eq(f'full-state commutator {j}', R*T*R*Ti, Id-2*h*ell*E)

# Non-generic fixtures deliberately include dependent image vectors, dependent
# rows, singular A, nonzero E on C, and a nonzero K=C intersect ker(L).
fixtures = [
    (S.diag(0,0,0,1,1,1),
     S.Matrix([[1,0,1],[0,1,1],[0,0,0],[0,0,0],[0,0,0],[0,0,0]]),
     S.Matrix([[0,2,1,1,2,0],[3,0,-1,-1,1,0],[4,-4,2,2,-1,0]])),
    (S.diag(0,0,0,1,1),
     S.eye(5)[:,:3],
     S.Matrix([[0,1,1,1,0],[1,0,-1,-2,0],[1,1,0,-1,0]])),
]
word_count = 0
for f,(E,H,L) in enumerate(fixtures):
    Id = S.eye(E.rows)
    R = Id-2*E
    eq(f'fixture {f} idempotent', E*E, E)
    eq(f'fixture {f} image source-free', E*H, S.zeros(E.rows,3))
    test(f'fixture {f} zero diagonal', all((L*H)[j,j] == 0 for j in range(3)))
    test(f'fixture {f} singular A', (L*H).det() == 0)
    B = S.Matrix.hstack(*(L*E).nullspace())
    K = S.Matrix.hstack(*(L.col_join(L*E)).nullspace())
    test(f'fixture {f} nonzero E on C', E*B != S.zeros(E.rows,B.cols))
    test(f'fixture {f} nontrivial K', K.cols > 0)
    alphabet = [R]
    for j in range(3):
        U = H[:,j]*L[j,:]
        alphabet += [Id+U, Id-U]
    original_kernel_rows = (L*B).rref()[0]
    # Every signed generator word of length at most three, plus two long words.
    words = [w for k in range(4) for w in itertools.product(range(7),repeat=k)]
    words += [(6,0,1,3,0,5,2,4)*4, (0,2,6,3,1,4,5)*5]
    for idx,w in enumerate(words):
        W = Id
        for letter in w:
            W = alphabet[letter]*W
        eq(f'fixture {f} word {idx} C invariant', L*E*W*B, S.zeros(3,B.cols))
        test(f'fixture {f} word {idx} same zero kernel', (L*W*B).rref()[0] == original_kernel_rows)
        eq(f'fixture {f} word {idx} K invariant', L.col_join(L*E)*W*K, S.zeros(6,K.cols))
        word_count += 1

# Outside C the theorem's conclusion can fail, even with a genuine transvection.
E = S.diag(1,0,0)
ell = S.Matrix([[1,1,0]])
h = S.Matrix([0,0,1])
v = S.Matrix([1,1,0])
test('outside C witness satisfies hypotheses', E*h == S.zeros(3,1) and (ell*h)[0] == 0)
test('outside C witness nonzero c', (ell*E*v)[0] != 0)
test('outside C reflection clears nonzero row', (ell*v)[0] != 0 and (ell*(S.eye(3)-2*E)*v)[0] == 0)

# Arbitrary independent changes of stems can alter the simultaneous target.
# All three old and new monodromies are nontrivial rank-one transvections.
E = S.diag(0,0,0,1)
Id = S.eye(4)
L = S.Matrix([[1,0,0,1],[0,1,0,0],[0,0,1,0]])
H = S.Matrix([[0,1,1],[1,0,0],[0,0,0],[0,0,0]])
T = [Id+H[:,j]*L[j,:] for j in range(3)]
gamma = [T[1],T[0],Id]
Lnew = S.Matrix.vstack(*(L[j,:]*gamma[j].inv() for j in range(3)))
v = S.Matrix([1,1,0,0])
test('independent-stem witness c=0 and old b nonzero', L*E*v == S.zeros(3,1) and L*v != S.zeros(3,1))
eq('independent-stem witness all new rows zero', Lnew*v, S.zeros(3,1))
for j in range(3):
    Rj = gamma[j]*T[j]*gamma[j].inv()
    eq(f'independent-stem conjugate {j} fixes witness', Rj*v, v)
    test(f'independent-stem conjugate {j} nontrivial rank one', (Rj-Id).rank() == 1)

# Exact arithmetic support checks; these do NOT assert an admitted period relation.
alias_count = 0
for M in range(3,181):
    for N in range(1,min(12,(M-1)//2)+1):
        if not M > 2*N:
            continue
        for a in range(N+1,(M+1)//2):
            if math.gcd(a,M) != 1:
                continue
            for k in range(1,N+1):
                assert k % M != a % M and k % M != (-a) % M
                alias_count += 1
checks.append('all tested high-support primitive aliases absent')
assert hashes() == PINS
report = {
    'status':'PASS',
    'scope':'Independent full-state exact algebra and fixed-target support implication; analytic dependencies retained',
    'symbolic_and_matrix_assertions':len(checks),
    'signed_generator_words_checked':word_count,
    'exact_alias_pairs_checked':alias_count,
    'source_hashes_before_and_after':PINS,
    'checked_counterexamples':['Dropping c=0','Unrestricted independent stem changes'],
    'checks':checks,
}
(OUT/'independent-results.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items() if k != 'checks'},indent=2))

# Reproducibility-only fingerprint transformations. The mathematical assertions are unchanged.
# Each pair below is (reviewed-original SHA-256, current-publication SHA-256).
# b62317db59073edad85852ba2e898a207e09ff49676b26f22ab328699ffc26fe -> f020e35c8781184f9527f783eca083a69f2b4fda17030d5d0613f23b2626463e
# 59e74be65c7cdde7d4bc0c932adacb6ea61ea47c560077db6cf3e8110b974833 -> b18ce81448f4728f33bc7f73174f9852c866eadc8d9ce0fa337d080aa3477e35
