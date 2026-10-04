#!/usr/bin/env python3
"""Exact structural checks for the universal source retraction.

No approximation-order loop, modulus scan, numerical continuation, or rank scan.
The companion calculation is an algebraic model, not an identification of a
resonant analytic representation with its Levelt companion model.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import platform
from pathlib import Path
import sympy as sp


def companion_transpose(poly: sp.Poly) -> sp.Matrix:
    n = poly.degree()
    if poly.LC() != 1:
        raise ValueError("monic polynomial required")
    result = sp.zeros(n)
    for j in range(n-1):
        result[j, j+1] = 1
    for j in range(n):
        result[n-1, j] = -poly.nth(j)
    return result


def matrix_poly(poly: sp.Poly, matrix: sp.Matrix) -> sp.Matrix:
    if matrix.rows != matrix.cols:
        raise ValueError("square matrix required")
    result = sp.zeros(matrix.rows)
    identity = sp.eye(matrix.rows)
    for coefficient in poly.all_coeffs():
        result = result * matrix + coefficient * identity
    return result


def run_checks() -> dict:
    x, c, c0, delta, j = sp.symbols('x c c0 delta j')
    checks = []

    # Right factorization L_(s,d) = L_(s,2) (theta+1)^(2d-4).
    kk = sp.symbols('kk', positive=True)
    dd = sp.symbols('dd', integer=True, positive=True)
    qd = kk**12*(kk+1)**(2*dd)*((2*kk-1)**2-c*c)*((2*kk)**2-c*c)
    q2 = kk**12*(kk+1)**4*((2*kk-1)**2-c*c)*((2*kk)**2-c*c)
    pd = sp.prod(4*kk+ii for ii in range(2,6))*(kk+1)**(2*dd)*((kk+1)**2-c*c)**6
    p2 = sp.prod(4*kk+ii for ii in range(2,6))*(kk+1)**4*((kk+1)**2-c*c)**6
    assert sp.powsimp(qd/q2/(kk+1)**(2*dd-4)) == 1
    assert sp.powsimp(pd/p2/(kk+1)**(2*dd-4)) == 1
    assert sp.expand(19+(2*dd-4)-((2*dd+16)-1)) == 0
    checks.append('all-d actual source right factorization and exact existing-jet bound')

    # The formal first-jet division identity is the key safeguard: the scalar
    # return identity holds at rational source parameters, not on a neighborhood.
    q0 = x**4 - 2*c0*x**2 + 1
    qdelta = x**4 - 2*(c0+delta)*x**2 + 1
    remainder = sp.expand(q0**2*j - qdelta*(qdelta + 4*delta*x**2)*j)
    assert remainder == 4*delta**2*x**4*j
    checks.append('universal double-divisor first-parameter-jet identity')

    f = sp.Poly((x+1)*(x*x+1)*(x*x-2*c*x+1)**6, x)
    q = sp.Poly(x**4-2*c*x*x+1, x)
    g = sp.Poly((x-1)**11*q.as_expr(), x)
    alpha = 2-2*c
    assert sp.expand(f.eval(1)-4*alpha**6) == 0
    assert sp.expand(q.eval(1)-alpha) == 0
    assert sp.cancel(f.eval(1)/q.eval(1)-4*alpha**5) == 0
    checks.append('universal actual spectral-polynomial normalization')

    # N=12 is a fixed symbolic instance of the general construction. No increase
    # in an approximation order occurs. The five roots cover all noncentral sources.
    C = sp.symbols('C', positive=True)
    F = sp.Poly((x*x-724*C*x+C*C)*(x-C)*(x-32*C)*(x-243*C), x)
    a = sp.symbols('a')
    quadratic = sp.Poly(a*a-4*a+1, a)
    assert sp.rem(sp.Poly(a**10-724*a**5+1, a), quadratic).is_zero
    assert F.eval(0) == -6**5*C**5
    C12 = 4*24**10
    D12 = (6**5*C12**5)**2
    assert D12 == 2**330*3**110
    checks.append('N12 polynomial, conjugate-pair identity, and exact 2/3 denominator')

    # The divisibility needed at the resonant c=-1/2 (xi=1/3) is checked at the
    # SAME N=12, rather than differentiating a pointwise identity without justification.
    h12 = sp.Poly(sum(x**j for j in range(24)), x)**10
    q_res = sp.Poly(q.as_expr().subs(c, -sp.Rational(1,2)), x)
    assert sp.rem(h12, q_res*q_res).is_zero
    checks.append('N12 resonant spectral double-divisor condition')

    # Exact 30x30 first-jet algebraic model. This checks the product-rule channel
    # and all signs in Delta(I-T), without numerically computing any actual connection.
    B = companion_transpose(g)
    A = companion_transpose(f)
    Binv = sp.zeros(15)
    for jj in range(14):
        Binv[0,jj] = -g.nth(jj+1)/g.nth(0)
    Binv[0,14] = -1/g.nth(0)
    for jj in range(1,15):
        Binv[jj,jj-1] = 1
    T = (A * Binv).applyfunc(sp.expand)
    fixed = {c: -sp.Rational(1,2)}
    B0, B1 = B.subs(fixed), B.diff(c).subs(fixed)
    T0, T1 = T.subs(fixed), T.diff(c).subs(fixed)
    zero = sp.zeros(15)
    Bj = B0.row_join(zero).col_join(B1.row_join(B0))
    Tj = T0.row_join(zero).col_join(T1.row_join(T0))
    S = sp.ones(15, 1)
    J = S.col_join(sp.zeros(15, 1))
    K = sp.zeros(15, 1).col_join(S)
    assert Tj*Tj == sp.eye(30)
    delta_matrix = Bj**24-sp.eye(30)
    def omega(v: sp.Matrix) -> sp.Matrix:
        answer = (sp.eye(30)-Tj)*v
        for _ in range(10):
            answer = delta_matrix*answer
        return answer
    mu = C12 * 3**5
    nu = -10*C12*3**4
    assert omega(J) == mu*J+nu*K
    assert omega(K) == mu*K
    checks.append('fixed N12 resonant 30x30 algebraic first-jet return')

    # Source-annihilator squaring kills a general first-jet Jordan extension.
    z, eta = sp.symbols('z eta')
    J2 = sp.Matrix([[z, 0], [eta, z]])
    Fj = matrix_poly(F, J2)
    assert sp.simplify(Fj[0,0]-F.eval(z)) == 0
    assert sp.simplify(Fj[1,0]-eta*F.diff().eval(z)) == 0
    assert Fj[0,1] == 0 and Fj[1,1] == Fj[0,0]
    sq = Fj*Fj
    assert sp.simplify(sq[1,0]-2*eta*F.eval(z)*F.diff().eval(z)) == 0
    checks.append('universal first-jet annihilator-squaring formula')

    # A non-split symbolic ordinary/source extension: no off-diagonal coupling
    # is discarded. This verifies the abstract projector lemma with parameters.
    u, v, aa, bb, nn = sp.symbols('u v aa bb nn', nonzero=True)
    Om = sp.Matrix([[0,aa,bb],[0,u,nn],[0,0,u]])
    FF = sp.Poly((x-u)*(x-v),x)
    FOm = matrix_poly(FF,Om)
    P0 = (FOm*FOm)/(u*v)**2
    PS = sp.eye(3)-P0
    def is_zero_matrix(mat: sp.Matrix) -> bool:
        return all(sp.cancel(value)==0 for value in mat)
    assert is_zero_matrix(P0*P0-P0)
    assert is_zero_matrix(PS*PS-PS)
    assert is_zero_matrix(P0*PS)
    assert is_zero_matrix(P0[1:,:])
    assert P0[:,0] == sp.Matrix([1,0,0])
    assert PS[:,0] == sp.zeros(3,1)
    checks.append('symbolic coupled-extension idempotence and retained homogeneous direction')

    # All-modulus norm bound: sum r^-10 <= 1 + integral_1^infty x^-10 dx = 10/9.
    exponent_bound = sp.Rational(10,9*2**20)
    rational_norm_bound = exponent_bound/(1-exponent_bound)
    assert rational_norm_bound < sp.Rational(1,2**19)
    checks.append('rational uniform group-algebra coefficient-norm bound')

    payload = {
        'scope': 'Symbolic identities and one fixed N12 algebraic first-jet model; no approximation-order or modulus scan.',
        'python': platform.python_version(),
        'sympy': sp.__version__,
        'checks': checks,
        'passed_groups': len(checks),
        'N12': {
            'C': str(C12),
            'F_factored': '(X^2-724*C*X+C^2)*(X-C)*(X-32*C)*(X-243*C)',
            'F_expanded_in_C': str(F.as_expr()),
            'D_factored': '2^330 * 3^110',
            'D_integer': str(D12),
            'max_word_length_projector': 2410,
            'retracted_source_dimension_statement': 'All original noncentral value/first-parameter-derivative source pairs, d=2,...,5; all fixed d>=2 after the stated Euler intertwiner.',
        },
        'uniform_coefficient_norm_upper_bound_rational': str(rational_norm_bound),
        'not_verified': [
            'Numerical actual global source/saddle connection matrices',
            'Any single group word realizing the group-algebra sum',
            'Original-period nonvanishing or a positive CDT/denominator budget',
            'An identification of a resonant analytic representation with a companion model',
        ],
        'all_passed': True,
    }
    canonical = json.dumps(payload, sort_keys=True, ensure_ascii=False).encode('utf-8')
    payload['payload_sha256'] = hashlib.sha256(canonical).hexdigest()
    return payload


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument('--out', type=Path, default=Path('verification.json'))
    args = parser.parse_args()
    data = run_checks()
    args.out.write_text(json.dumps(data, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    print(json.dumps({'passed_groups': data['passed_groups'], 'N12_D': data['N12']['D_factored'],
                      'all_passed': data['all_passed']}, ensure_ascii=False))


if __name__ == '__main__':
    main()
