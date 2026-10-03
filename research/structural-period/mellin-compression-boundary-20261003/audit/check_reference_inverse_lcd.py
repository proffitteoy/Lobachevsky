#!/usr/bin/env python3
"""Six fixed exact tests. Generic Fraction Gauss-Jordan; no Cauchy inverse used."""
from fractions import Fraction
from functools import reduce
from hashlib import sha256
from math import factorial, gcd, lcm
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
REPORT_SHA256 = 'd2ee21deac97c8eb83c6fd9032072ba4aab51fcd516149cb0e0e0ce904899b5c'
CASES = [(4, 0), (4, 3), (6, 4), (8, 5), (10, 5), (12, 6)]


def inverse(a):
    """Gauss-Jordan elimination over Q, independent of any structured formula."""
    size = len(a)
    b = [list(row) + [Fraction(i == j) for j in range(size)]
         for i, row in enumerate(a)]
    for col in range(size):
        pivot = next(i for i in range(col, size) if b[i][col])
        b[col], b[pivot] = b[pivot], b[col]
        pivot_value = b[col][col]
        b[col] = [x / pivot_value for x in b[col]]
        for row in range(size):
            if row != col:
                scale = b[row][col]
                b[row] = [x - scale * y for x, y in zip(b[row], b[col])]
    return [row[size:] for row in b]


def prime_divisors(m):
    answer, p = [], 2
    while p * p <= m:
        if m % p == 0:
            answer.append(p)
            while m % p == 0:
                m //= p
        p += 1
    if m > 1:
        answer.append(m)
    return answer


def valuation_integer(k, p):
    assert k != 0
    k, value = abs(k), 0
    while k % p == 0:
        k //= p
        value += 1
    return value


def valuation_fraction(x, p):
    return valuation_integer(x.numerator, p) - valuation_integer(x.denominator, p)


def binomial(x, k):
    answer = Fraction(1)
    for j in range(k):
        answer *= (x - j) / (j + 1)
    return answer


def formula(m, n, i, j):
    alpha = Fraction(1, m)
    return ((-1) ** (i + j) * (1 + m * (i + j))
            * binomial(n + i + alpha, n - j)
            * binomial(n + j + alpha, n - i)
            * binomial(i + j + alpha - 1, i)
            * binomial(i + j + alpha - 1, j))


def one_case(m, n):
    size = n + 1
    c = [[Fraction(1, 1 + m * (i + j)) for j in range(size)]
         for i in range(size)]
    ci = inverse(c)
    assert all(sum(c[i][k] * ci[k][j] for k in range(size)) == (i == j)
               for i in range(size) for j in range(size))
    assert all(ci[i][j] == formula(m, n, i, j)
               for i in range(size) for j in range(size))
    ps = prime_divisors(m)
    factorial_part = reduce(lambda a, p: a * p ** valuation_integer(factorial(n), p), ps, 1)
    expected = m ** (2 * n) * factorial_part ** 2
    flat = [x for row in ci for x in row]
    actual = lcm(*(x.denominator for x in flat))
    assert actual == expected
    assert ci[0][0].denominator == expected
    for x in flat:
        remainder = x.denominator
        for p in ps:
            while remainder % p == 0:
                remainder //= p
        assert remainder == 1
    valuation_checks = 0
    for p in ps:
        for i in range(size):
            for j in range(size):
                predicted = -2 * n * valuation_integer(m, p) - sum(
                    valuation_integer(factorial(k), p) for k in [i, j, n - i, n - j])
                assert valuation_fraction(ci[i][j], p) == predicted
                valuation_checks += 1
    tensor_lcd = lcm(*((x * y).denominator for x in flat for y in flat))
    assert tensor_lcd == expected ** 2
    return {
        'M': m, 'n': n, 'matrix_order': size,
        'actual_inverse_lcd': str(actual), 'predicted_inverse_lcd': str(expected),
        'inverse_00_denominator': str(ci[0][0].denominator),
        'actual_tensor_inverse_lcd': str(tensor_lcd),
        'predicted_tensor_inverse_lcd': str(expected ** 2),
        'generic_inverse_identity_checked': True,
        'four_binomial_identity_checked_entries': size ** 2,
        'exact_local_valuation_checked_entries': valuation_checks,
        'denominator_primes_subset_of_M': True,
        'status': 'PASS'
    }


def main():
    report = HERE.parent / 'ACTUAL_MSTEP_FULL_RANK_COMPRESSION_DEFECT_ZH.md'
    assert sha256(report.read_bytes()).hexdigest() == REPORT_SHA256
    results = [one_case(m, n) for m, n in CASES]
    output = {
        'reviewed_report_sha256': REPORT_SHA256,
        'test_script_sha256': sha256(Path(__file__).read_bytes()).hexdigest(),
        'method': 'Generic exact Fraction Gauss-Jordan inversion of six prespecified rational C_n matrices; no scan.',
        'scope': 'Finite regression check only; all-order and all-prime assertions rely on the mathematical proof.',
        'cases': results,
        'status': 'PASS'
    }
    (HERE / 'reference_inverse_lcd_results.json').write_text(json.dumps(output, indent=2) + '\n')
    print(json.dumps(output, indent=2))


if __name__ == '__main__':
    main()
