#!/usr/bin/env python3
"""Independent exact audit. Does not import or run the author's checker.
Only this audit directory is written. Rational computations never use floats.
"""
from pathlib import Path
from collections import defaultdict
from functools import lru_cache
from math import gcd, prod
import hashlib
import json
import sympy as S

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / 'lobachevsky-odd-pq-coupling-20261002'
FROZEN = {
    'EVEN_ORDER_SQUAREFREE_THEOREM.md': '816a2262fc5952587b492c9f90b07253b7a621b6ea94f05f775bb86e75ad228c',
    'check_modular_face_determinant.py': 'c3791b649e00cf04fab3a5692fbfff83dd1f2a91ebcd07dd1b3b00576c33ccad',
    'modular-face-check-results.json': 'cbf921e72ed5ed0f663219feb5abf8ad9d86e52426453aaf8257614d426a43f7',
}
BASE = {-5:1, -3:-3, -1:2, 1:2, 3:-3, 5:1}


def verify_hashes():
    got = {name:hashlib.sha256((SOURCE/name).read_bytes()).hexdigest() for name in FROZEN}
    assert got == FROZEN
    return got


@lru_cache(None)
def quotient_stencil(s):
    """Monic integer polynomial division of numerator w(X^s) by w(X).
    This intentionally does not use the author's S_s-product construction.
    """
    denominator = {k+5:v for k,v in BASE.items()}
    remainder = {s*(k+5):v for k,v in BASE.items()}
    quotient = defaultdict(int)
    while remainder and max(remainder) >= 10:
        highest = max(remainder)
        coefficient = remainder[highest]
        shift = highest - 10
        quotient[shift] += coefficient
        for power, val in denominator.items():
            exponent = shift + power
            new = remainder.get(exponent, 0) - coefficient*val
            if new:
                remainder[exponent] = new
            elif exponent in remainder:
                del remainder[exponent]
    assert not remainder
    result = {k-5*(s-1):v for k,v in quotient.items() if v}
    assert sum(result.values()) == s**4
    assert min(result) == -5*(s-1) and max(result) == 5*(s-1)
    assert all(v > 0 and k % 2 == 0 and result.get(-k)==v for k,v in result.items())
    masses = [sum(v for k,v in result.items() if k%s==a) for a in range(s)]
    assert masses == [s**3]*s
    # Direct Laurent-polynomial multiplication, including boundary coefficients.
    product = defaultdict(int)
    for k,v in result.items():
        for b,c in BASE.items():
            product[k+b] += v*c
    assert {k:v for k,v in product.items() if v} == {s*k:v for k,v in BASE.items()}
    return result


def cyclic_coefficients(stencil, n):
    out = [0]*n
    for power, coefficient in stencil.items():
        out[power % n] += coefficient
    return out


def odd_value(n, at, basis):
    return int(at % n == basis) - int(at % n == (-basis)%n)


def blocks_by_cyclic_embeddings(p, r):
    n = p*r
    # A cyclic kernel is formed BEFORE restricting either face or input.
    stencils = {a:cyclic_coefficients(quotient_stencil(a), n) for a in (p,r)}
    coordinate_labels = [(p,k) for k in range(1,(r+1)//2)] + [(r,k) for k in range(1,(p+1)//2)]
    result = []
    for a,k in coordinate_labels:
        row = []
        for b,l in coordinate_labels:
            kernel = stencils[b]
            value = a * (kernel[(a*k-b*l)%n] - kernel[(a*k+b*l)%n])
            if a == b:
                value -= odd_value(n//a, a*k, l)
            row.append(value)
        result.append(row)
    return result


def determinant_mod(matrix, prime):
    a = [[int(v)%prime for v in row] for row in matrix]
    determinant = 1
    for k in range(len(a)):
        nonzero = next((i for i in range(k,len(a)) if a[i][k]), None)
        if nonzero is None:
            return 0
        if nonzero != k:
            a[nonzero],a[k] = a[k],a[nonzero]
            determinant = -determinant
        diagonal = a[k][k]
        determinant = determinant*diagonal % prime
        # These are the only characteristic-p scalar divisions in elimination.
        inverse = pow(diagonal, -1, prime)
        for i in range(k+1,len(a)):
            factor = a[i][k]*inverse % prime
            if factor:
                a[i][k:] = [(x-factor*y)%prime for x,y in zip(a[i][k:],a[k][k:])]
    return determinant % prime


def order(a, prime):
    value = 1
    for exponent in range(1, prime):
        value = value*a % prime
        if value == 1:
            return exponent
    raise AssertionError('Distinct primes required')


@lru_cache(None)
def polynomial_basis(prime):
    d = (prime-1)//2
    degrees = list(range(1,prime-1,2))
    evaluations = S.Matrix([[pow(x,j,prime) for j in degrees] for x in range(1,d+1)])
    assert determinant_mod(evaluations.tolist(),prime) != 0
    inverse = evaluations.inv_mod(prime)
    return evaluations, inverse


def audit_modular_pair(p,r):
    matrix = blocks_by_cyclic_embeddings(p,r)
    split = (r-1)//2
    top = [row[:split] for row in matrix[:split]]
    lower = [row[split:] for row in matrix[split:]]
    assert all(matrix[i][j]%p==0 for i in range(split) for j in range(split,len(matrix)))
    minus_sigma = [[-odd_value(r,p*x,b)%p for b in range(1,split+1)] for x in range(1,split+1)]
    assert [[v%p for v in row] for row in top] == minus_sigma
    sigma_determinant = determinant_mod(minus_sigma,p)
    assert sigma_determinant in (1,p-1)
    degrees = list(range(1,p-1,2))
    expected_diagonal = [(pow(r,4,p)-pow(r,j,p))%p for j in degrees]
    expected = prod(expected_diagonal)%p
    assert determinant_mod(lower,p) == expected
    actual = determinant_mod(matrix,p)
    assert actual == sigma_determinant*expected%p
    basis,inverse = polynomial_basis(p)
    polynomial_matrix = inverse*S.Matrix(lower)*basis
    polynomial_matrix = [[int(v)%p for v in row] for row in polynomial_matrix.tolist()]
    assert all(polynomial_matrix[i][j]==0 for i in range(len(degrees)) for j in range(i))
    assert [polynomial_matrix[i][i] for i in range(len(degrees))] == expected_diagonal
    ord_value = order(r,p)
    assert bool(actual) == (ord_value%2==0)
    closed_form = pow(2,(p-1)//ord_value,p) if ord_value%2==0 else 0
    assert expected == closed_form
    return {'p':p, 'r':r, 'order_r_mod_p':ord_value, 'matrix_dimension':len(matrix),
            'determinant_mod_p':actual, 'lower_determinant_mod_p':expected, 'closed_form_lower_determinant':closed_form,
            'polynomial_diagonal':expected_diagonal}


def odd_convolution(n, stencil):
    kernel = cyclic_coefficients(stencil,n)
    return S.Matrix([[kernel[(x-y)%n]-kernel[(x+y)%n]
                      for y in range(1,(n+1)//2)] for x in range(1,(n+1)//2)])


def odd_pullback(n, multiplier):
    return S.Matrix([[odd_value(n,multiplier*x,y) for y in range(1,(n+1)//2)]
                     for x in range(1,(n+1)//2)])


def insertion(n, multiplier):
    small = n//multiplier
    return S.Matrix([[odd_value(small,x//multiplier,y) if x%multiplier==0 else 0
                      for y in range(1,(small+1)//2)] for x in range(1,(n+1)//2)])


def lift(n, small):
    return S.Matrix([[odd_value(small,x,y) for y in range(1,(small+1)//2)]
                     for x in range(1,(n+1)//2)])


def audit_exact_face_identity(p,r):
    n = p*r
    d = (n-1)//2
    B = odd_convolution(n,BASE)
    Bp,Br = odd_convolution(p,BASE),odd_convolution(r,BASE)
    Ip,Ir = insertion(n,p),insertion(n,r)
    Lr,Lp = lift(n,r),lift(n,p)
    Pp,Pr = odd_pullback(n,p),odd_pullback(n,r)
    assert Pp*Ir == S.zeros(d,(p-1)//2)
    assert Pr*Ip == S.zeros(d,(r-1)//2)
    assert Pp*Ip == Lr and Pr*Ir == Lp
    inverse_resolvent = (S.eye(d)-Pp/p)*(S.eye(d)-Pr/r)
    prescribed_H = inverse_resolvent*S.Matrix.hstack(Ip,Ir)*S.diag(Br,Bp)
    # Evaluate positive integral W directly, before introducing any inverse B.
    Wp,Wr = odd_convolution(n,quotient_stencil(p)),odd_convolution(n,quotient_stencil(r))
    Q_prediction = S.Matrix.hstack(Wp*Ip-Lr/p, Wr*Ir-Lp/r)
    assert B*Q_prediction == prescribed_H
    assert B.det(method='domain-ge') != 0
    # Direct rational matrix inversion independently checks the full resolvent.
    actual_R = (S.eye(d)-Pr/r).inv()*(S.eye(d)-Pp/p).inv()
    assert actual_R*B*Q_prediction == S.Matrix.hstack(Ip,Ir)*S.diag(Br,Bp)
    unit_rows = [u-1 for u in range(1,(n+1)//2) if gcd(u,n)==1]
    unit_embedding = S.eye(d)[:,unit_rows]
    actual_local_matrix = (actual_R*B*unit_embedding)[unit_rows,:]
    rank = actual_local_matrix.to_DM().rank()
    assert rank == len(unit_rows)
    # Restrict Q_prediction and multiply the actual row prime, retaining signs.
    labels = [(p,k) for k in range(1,(r+1)//2)]+[(r,k) for k in range(1,(p+1)//2)]
    extracted = S.zeros(len(labels),len(labels))
    for i,(a,k) in enumerate(labels):
        x = a*k % n
        sign = 1
        if x > n//2:
            x = n-x
            sign = -1
        extracted[i,:] = a*sign*Q_prediction[x-1,:]
    assert extracted == S.Matrix(blocks_by_cyclic_embeddings(p,r))
    return {'p':p,'r':r,'N':n,'full_odd_dimension':d,'primitive_dimension':len(unit_rows),
            'actual_resolvent_rank':rank,'face_matrix_rational_determinant':str(extracted.det(method='domain-ge'))}


def audit_original_coefficient(M):
    """Rank ORIGINAL sine-product polynomial modulo Phi_(2M).
    Uses no cotangent identities, R operator, or face matrix.
    Polynomial value is 64 i T_M(e_a).
    """
    x = S.Symbol('x')
    phi = S.Poly(S.cyclotomic_poly(2*M,x),x,domain=S.ZZ)
    degree = phi.degree()
    phi_coefficients = [int(phi.nth(k)) for k in range(degree+1)]
    admitted = [a for a in range(1,(M+1)//2) if gcd(a,M)==1]
    columns = []
    # Expand (X^r-X^-r)^4(X^r+X^-r) directly via binomials.
    inner = defaultdict(int)
    for k in range(5):
        for sign in (-1,1):
            inner[4-2*k+sign] += int(S.binomial(4,k))*(-1)**k
    for a in admitted:
        coefficients = [0]*(2*M)
        for t in range(1,M):
            for offset,weight in inner.items():
                coefficients[((2*a+offset)*t)%(2*M)] += weight
                coefficients[((-2*a+offset)*t)%(2*M)] -= weight
        for highest in range(2*M-1,degree-1,-1):
            leading = coefficients[highest]
            if leading:
                for k,weight in enumerate(phi_coefficients):
                    coefficients[highest-degree+k] -= leading*weight
        assert all(v==0 for v in coefficients[degree:])
        columns.append(coefficients[:degree])
    matrix = S.Matrix(degree,len(columns),lambda i,j:columns[j][i])
    rank = matrix.to_DM().rank()
    assert rank == len(admitted)
    return {'M':M,'cyclotomic_degree':degree,'primitive_dimension':len(admitted),'original_coefficient_rank':rank}


def main():
    hashes_before = verify_hashes()
    primes = list(S.primerange(3,44))
    pairs = [(int(p),int(r)) for p in primes for r in primes if p != r]
    pairs += [(3,101),(101,3),(5,103),(103,5),(47,53),(53,47),(97,101),(101,97)]
    modular = [audit_modular_pair(p,r) for p,r in pairs]
    print(f'Modular matrices, monomial similarity, and quotient stencils: {len(modular)} oriented pairs passed',flush=True)
    exact_pairs = [(3,5),(5,3),(3,7),(7,3),(3,13),(5,7),(5,11),(7,11)]
    exact = []
    for p,r in exact_pairs:
        exact.append(audit_exact_face_identity(p,r))
        print(f'Exact complete resolvent and coupled face identities: {(p,r)} passed',flush=True)
    original_moduli = [15,21,33,35,39,55,65,77,30,42,66,70,78,110,130,154]
    original = []
    for M in original_moduli:
        original.append(audit_original_coefficient(M))
        print(f'Original coefficient polynomial: M={M} rank {original[-1]["original_coefficient_rank"]} passed',flush=True)
    hashes_after = verify_hashes()
    result = {'verdict':'PASS','source_hashes_before':hashes_before,'source_hashes_after':hashes_after,
              'counts':{'oriented_modular_pairs':len(modular),'exact_resolvent_and_face_pairs':len(exact),
                        'original_coefficient_moduli':len(original)},
              'modular_cases':modular,'exact_face_cases':exact,'original_coefficient_cases':original,
              'scope':'Independent exact regressions corroborate the uniform proof. No extrapolation from finite ranks; no original Milnor or global connection claim.'}
    (HERE/'independent-results.json').write_text(json.dumps(result,indent=2)+'\n')
    print('All independent checks passed; source hashes unchanged.',flush=True)


if __name__ == '__main__':
    main()

# Reproducibility-only fingerprint transformations. The mathematical assertions are unchanged.
# Each pair below is (reviewed-original SHA-256, current-publication SHA-256).
# 7d2240dca9819bce9bef903636b567c77e65c544b1cfeac1aa4d931968ac3c13 -> 816a2262fc5952587b492c9f90b07253b7a621b6ea94f05f775bb86e75ad228c
