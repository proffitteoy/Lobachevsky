#!/usr/bin/env python3
"""Original stdlib exact finite QA; no numerical real-period evaluations."""
from fractions import Fraction as F
from math import comb
import json


def vp(x, p):
    x = F(x)
    if not x:
        return 10 ** 9
    n, d, value = abs(x.numerator), x.denominator, 0
    while n % p == 0:
        value += 1
        n //= p
    while d % p == 0:
        value -= 1
        d //= p
    return value


def trim(a):
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def multiply(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return trim(out)


def power(a, n):
    out = [1]
    for _ in range(n):
        out = multiply(out, a)
    return out


def evaluate(a, x):
    out = 0
    for value in reversed(a):
        out = out * x + value
    return out


def quotient(a, b):
    a = list(a)
    out = [0] * max(1, len(a) - len(b) + 1)
    assert b[-1] == 1
    while len(a) >= len(b) and a != [0]:
        degree, c = len(a) - len(b), a[-1]
        out[degree] = c
        for j, value in enumerate(b):
            a[degree + j] -= c * value
        trim(a)
    return trim(out)


def grid(M, J):
    out = [1]
    for j in range(1, J + 1):
        out = multiply(out, [(M * j) ** 2, 1])
    return out


B = [F(1)]
for n in range(1, 40):
    B.append(-sum(F(comb(n + 1, k)) * B[k] for k in range(n)) / (n + 1))


def bernoulli(n, x):
    return sum(F(comb(n, k)) * B[k] * x ** (n - k) for k in range(n + 1))


cases = [(3, 3, 1, (0, 1, -1)), (4, 2, 2, (0, 1, 0, -1))]
translations = 0
Xp_bounds = 0
harmonic_bounds = 0
entry_bounds = 0
fixed_clear_entries = 0
examples = []
for M, p, a, c in cases:
    def H(j):
        return sum((F(c[k % M], k * k) for k in range(1, j + 1)), F(0))

    def f(x, j):
        return F(c[x % M], x - j) if x % M else F(0)

    for j in range(1, 81):
        assert vp(H(j), p) >= -2 * (a - 1)
        harmonic_bounds += 1
    for R in range(a, a + 5):
        n = p ** R
        Xn = sum((f(x, 0) for x in range(n)), F(0)) / n
        assert vp(Xn, p) >= -2 * a + 1
        Xp_bounds += 1
        for multiple in (1, 2, 3):
            j = M * multiple
            for signed_j in (j, -j):
                val = sum((f(x, signed_j) for x in range(n)), F(0)) / n
                residual = val - Xn + H(j)
                assert vp(residual, p) >= R - 3 * (a - 1)
                translations += 1
        if R == a + 4:
            examples.append({'M': M, 'p': p, 'a': a, 'R': R,
                             'finite_Riemann_Xp': str(Xn), 'valuation': vp(Xn, p)})

    moments = []
    for e in range(18):
        moments.append((-1) ** (e + 1) * M ** (2 * e) * sum(
            F(c[b]) * bernoulli(2 * e + 1, F(b, M)) for b in range(M)))
    for N in range(3):
        DN = grid(M, N)
        DN6 = power(DN, 6)
        for h in range(1, 5):
            J = N + h
            DJ = grid(M, J)
            for d in range(4):
                for i in range(h):
                    for j in range(h):
                        exponent = d + i + j
                        numerator = [0] * exponent + DN6
                        q = quotient(numerator, DJ)
                        A = sum((F(value) * moments[e] for e, value in enumerate(q)), F(0))
                        period_coefficient = F(0)
                        for k in range(1, J + 1):
                            node = -(M * k) ** 2
                            derivative = 1
                            for l in range(1, J + 1):
                                if l != k:
                                    derivative *= node + (M * l) ** 2
                            residue = F(evaluate(numerator, node), derivative)
                            A -= residue * H(M * k)
                            period_coefficient += residue
                        assert period_coefficient.denominator == 1
                        r = d + i + j + 5 * N - h
                        expected = min(-a + (a - 1) * min(0, 2 * r + 1), -2 * a + 1)
                        assert vp(A, p) >= expected
                        entry_bounds += 1
                        if d + 5 * N - h >= -1 or a == 1:
                            assert vp(A, p) >= -2 * a + 1
                            fixed_clear_entries += 1

print(json.dumps({
    'status': 'passed', 'rational_direction_cases': [3, 4],
    'removable_translation_congruences': translations,
    'finite_Riemann_Xp_bounds': Xp_bounds,
    'finite_harmonic_uniform_bounds': harmonic_bounds,
    'actual_constant_entry_bounds': entry_bounds,
    'fixed_conductor_clearing_entries': fixed_clear_entries,
    'examples': examples,
    'scope': 'Finite exact implementation QA. The all-M pure-conductor statements rely on the report proof.',
    'not_claimed': ['X_p equals the real period', 'real zero implies p-adic zero',
                    'optimal local valuation', 'bounds at other primes', 'net budget'],
}, ensure_ascii=False, indent=2))
