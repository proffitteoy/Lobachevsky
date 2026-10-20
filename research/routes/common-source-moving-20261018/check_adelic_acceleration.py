#!/usr/bin/env python3
"""Exact finite regressions for the route-7 adelic continuation.

The all-prime and infinite-order assertions are proved in the companion report.
This script checks distinct prime-index pivots, actual Hankel certificates, and
non-dyadic dilation sets using Python Fraction and finite-field elimination.
"""

from fractions import Fraction as Q
from math import gcd, lcm, prod
from pathlib import Path
import json

from check_universal_source import (
    lambert, dilate, theta, determinant, modular_series, reverse_series,
    power, mul, compose,
)


def valuation(a, p):
    if not a:
        return 10**9
    def iv(n):
        result = 0
        while n % p == 0:
            result += 1
            n //= p
        return result
    return iv(a.numerator) - iv(a.denominator)


def reduce_integral(a, p):
    assert a.denominator % p
    return (a.numerator % p) * pow(a.denominator, -1, p) % p


def determinant_mod(matrix, p):
    a = [list(row) for row in matrix]
    result = 1
    n = len(a)
    for j in range(n):
        pivot = next((k for k in range(j, n) if a[k][j]), None)
        if pivot is None:
            return 0
        if pivot != j:
            a[j], a[pivot] = a[pivot], a[j]
            result = -result
        value = a[j][j]
        result = result * value % p
        reciprocal = pow(value, -1, p)
        for k in range(j + 1, n):
            if not a[k][j]:
                continue
            factor = a[k][j] * reciprocal % p
            for i in range(j + 1, n):
                a[k][i] = (a[k][i] - factor * a[j][i]) % p
            a[k][j] = 0
    return result % p


def lcm_upto(n):
    result = 1
    for k in range(1, n + 1):
        result = lcm(result, k)
    return result


def prime_divisors(n):
    result = []
    p = 2
    while p*p <= n:
        if n % p == 0:
            result.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        result.append(n)
    return result


def bad_constant(N, first):
    result = 1
    for p in prime_divisors(N):
        exponent, value = 0, 1
        while value < first:
            exponent += 1
            value *= p
        result *= p**(3*exponent)
    return result


def wronskian_q(U, ds, degree):
    g = lambert(U, degree)
    rows = [[dilate(g, d, degree) for d in ds]]
    for _ in range(1, len(ds)):
        rows.append([theta(a) for a in rows[-1]])
    return determinant(rows, degree)


def one_case(name, U, ds, p, use_x=False):
    N = len(U)
    first = next(m for m in range(1, N) if U[m])
    ts = [first*d for d in ds]
    A, T = sum(ts), ts[0] + ts[1]
    first2 = A + (p-1)*ts[0]
    pivot = A + (p-1)*T
    degree = 2*pivot
    assert degree < p*p*ts[0]
    coefficients = wronskian_q(U, ds, degree)
    coordinate = 'q-Wronskian'
    if use_x:
        F, xq = modular_series(degree)
        qx = reverse_series(xq, degree)
        coefficients = compose(
            mul(power(F, -len(ds)*(len(ds)-2), degree), coefficients, degree),
            qx, degree,
        )
        coordinate = 'actual B_r in x'

    vals = [valuation(a, p) for a in coefficients]
    assert min(vals) == -3
    assert next(i for i, v in enumerate(vals) if v <= -2) == first2
    assert next(i for i, v in enumerate(vals) if v <= -3) == pivot

    u0 = Q(U[first], first*first)
    up = Q(U[(p*first) % N], first*first)
    alpha2 = up * u0**(len(ds)-1)
    alpha2 *= prod(ts[1:])
    alpha2 *= prod(ts[j]-ts[i] for i in range(1, len(ds))
                   for j in range(i+1, len(ds)))
    alpha3 = up*up * u0**(len(ds)-2) * (ts[1]-ts[0])
    alpha3 *= prod(t*t for t in ts[2:])
    alpha3 *= prod(ts[j]-ts[i] for i in range(2, len(ds))
                   for j in range(i+1, len(ds)))
    assert reduce_integral(p*p*coefficients[first2], p) == reduce_integral(alpha2, p)
    assert reduce_integral(p**3*coefficients[pivot], p) == reduce_integral(alpha3, p)

    residue = [reduce_integral(p**3*a, p) for a in coefficients]
    size = pivot + 1
    hankel = [[residue[i+j] for j in range(size)] for i in range(size)]
    det = determinant_mod(hankel, p)
    expected = (-1)**(size*(size-1)//2) * pow(residue[pivot], size, p) % p
    assert det == expected and det

    cleaner = bad_constant(N, first) * lcm_upto(degree//ts[0])**2 * lcm_upto(degree//T)
    denominator = 1
    for a in coefficients:
        denominator = lcm(denominator, a.denominator)
    assert cleaner % denominator == 0

    return {
        'name': name, 'period': N, 'first_nonzero': first,
        'dilations': ds, 'prime': p, 'coordinate': coordinate,
        'degree': degree, 'first_p_minus_2': first2,
        'first_p_minus_3': pivot, 'hankel_size': size,
        'scaled_hankel_determinant_mod_p': det,
        'hankel_p_valuation': -3*size,
        'three_lcm_cleaner_verified': True, 'status': 'PASS',
    }


def main():
    # These rational sequences are normalized scalar multiples of actual
    # cyclotomic source directions. The fixed scalar is harmless at the good
    # primes used here; no numerical cyclotomic recognition is performed.
    U3 = [0, 1, -1]
    U8 = [0, 0, 1, 0, 0, 0, -1, 0]
    U9 = [0, 0, 0, 1, 0, 0, -1, 0, 0]
    U12 = [0, 0, 1, 0, 1, 0, 0, 0, -1, 0, -1, 0]
    checks = [
        one_case('actual_x_hankel', U3, [1, 2], 7, use_x=True),
        one_case('dense_dilations', U3, [1, 2, 3], 11),
        one_case('same_level_divisors', U3, [1, 2, 3, 6], 13),
        one_case('large_divisors', U3, [2, 3, 6], 11),
        one_case('first_index_two_level_8', U8, [1, 2], 7),
        one_case('first_index_three_level_9', U9, [1, 2], 7),
        one_case('first_index_two_level_12', U12, [1, 2, 3], 11),
    ]
    result = {
        'status': 'PASS', 'arithmetic': 'exact rational and prime-field arithmetic',
        'checks': checks,
        'limitations': [
            'Finite regressions do not prove Milnor B or any infinite-prime assertion.',
            'The field-valued theorem and all-prime exclusions are proved in the report.',
            'Only the first case explicitly reverses the modular coordinate; integral triangular invariance handles the theorem.',
            'A conformal derivative is not treated as a Euclidean coefficient convergence radius.',
            'No relation-specific archimedean Hankel smallness estimate is certified.',
        ],
    }
    path = Path(__file__).with_name('ADELIC_ACCELERATION_CHECKS.json')
    path.write_text(json.dumps(result, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    print(json.dumps({'status': 'PASS', 'groups': len(checks), 'output': str(path)}, ensure_ascii=False))


if __name__ == '__main__':
    main()
