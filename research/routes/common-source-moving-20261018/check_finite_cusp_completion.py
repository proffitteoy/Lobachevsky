#!/usr/bin/env python3
"""Small regression checks for FINITE_CUSP_COMPLETION_ZH.md.

Only the formal Taylor-prefix checks use exact rational arithmetic.
The finite trigonometric and boundary-layer checks use floating-point
arithmetic; they check normalizations and do not replace the proofs.
Python standard library only.
"""

from cmath import exp as cexp
from fractions import Fraction
from math import ceil, exp, gcd, log, pi, sin, sqrt, tan
import json


def odd_periodic(period, first=1):
    return lambda m: int(m % period == first) - int(m % period == -first % period)


def g_coeffs(u, limit):
    out = [Fraction(0) for _ in range(limit + 1)]
    for m in range(1, limit + 1):
        if u(m):
            value = Fraction(u(m), m * m)
            for k in range(1, limit // m + 1):
                out[k * m] += value if k % 2 else -value
    return out


def theta_square_coeffs(limit):
    theta = [0] * (limit + 1)
    theta[0] = 1
    for n in range(1, int(sqrt(limit)) + 1):
        theta[n * n] = 2
    return [sum(theta[i] * theta[n - i] for i in range(n + 1))
            for n in range(limit + 1)]


def convolution(a, b):
    return [sum(a[j] * b[n - j] for j in range(n + 1))
            for n in range(min(len(a), len(b)))]


def primitive_root(p):
    for root in range(2, p):
        if len({pow(root, k, p) for k in range(p - 1)}) == p - 1:
            return root
    if p == 3:
        return 2
    raise AssertionError("No primitive root found")


def check_prefixes():
    count = 0
    for period in (3, 4, 5, 7):
        u = odd_periodic(period)
        for d in (5, 7, 13):
            limit = 2 * d
            g = g_coeffs(u, limit)
            repaired = []
            for n in range(limit + 1):
                value = g[n]
                if n % d == 0:
                    value -= (d + 1) * g[n // d]
                if n % (d * d) == 0:
                    value += d * g[n // (d * d)]
                repaired.append(value)
            f = theta_square_coeffs(limit)
            original_h = convolution(f, g)
            repaired_h = convolution(f, repaired)
            assert original_h[:d] == repaired_h[:d]
            assert repaired_h[d] - original_h[d] == -(d + 1) * u(1)
            assert Fraction(1) - Fraction(d + 1, d) + Fraction(d, d * d) == 0
            assert 1 - (d + 1) + d == 0
            count += 1
    return count


def check_character_factor():
    count = 0
    for p in (3, 5, 7, 11, 13, 17, 19, 23, 31):
        root = primitive_root(p)
        discrete_log = {pow(root, k, p): k for k in range(p - 1)}
        for k in range(1, p - 1, 2):
            chi = {a: cexp(2j * pi * k * discrete_log[a] / (p - 1))
                   for a in range(1, p)}
            actual = sum(chi[a] * 0.5j * tan(pi * a / p)
                         for a in range(1, p))
            cot_sum = sum(chi[a] / tan(pi * a / p) for a in range(1, p))
            expected = 0.5j * (1 - 2 / chi[2]) * cot_sum
            assert abs(actual - expected) <= 2e-10 * p
            assert abs(actual) > 1e-8
            count += 1
    return count


def check_finite_tate():
    count = 0
    terms = 30000
    for period in (3, 4, 5, 7):
        u = odd_periodic(period)
        for d in (3, 5, 7, 11):
            ell = period * d // gcd(period, d)
            for a in range(1, (d - 1) // 2 + 1):
                v = [u(r) * tan(pi * ((a * r) % d) / d) for r in range(ell)]
                finite = 0.25j * pi * pi / (ell * ell) * sum(
                    v[r] / sin(pi * r / ell) ** 2 for r in range(1, ell)
                )
                truncated = 0.5j * sum(v[m % ell] / (m * m)
                                       for m in range(1, terms + 1))
                tail_bound = 0.5 * max(map(abs, v)) / terms
                assert abs(finite - truncated) <= tail_bound + 5e-10
                count += 1
    return count


def g_at_positive_q(u, q):
    if q == 0:
        return 0.0
    limit = max(1, ceil(log(1e-17) / log(q)))
    return sum(u(m) * q ** m / (m * m * (1 + q ** m))
               for m in range(1, limit + 1))


def check_boundary_layer():
    u = odd_periodic(5)
    a = 2.0
    target = -pi * g_at_positive_q(u, exp(-a)) / a
    assert target != 0
    rows = []
    for d in (50, 100, 200, 400):
        t = a / d
        limit = ceil(sqrt(45 / t))
        theta = 1 + 2 * sum(exp(-t * n * n) for n in range(1, limit + 1))
        f = theta * theta
        observed = f / d * (-(1 + 1 / d) * g_at_positive_q(u, exp(-a))
                            + g_at_positive_q(u, exp(-a * d)))
        assert abs(observed - target) <= 2 * abs(target) / d + 1e-12
        rows.append({"d": d, "ratio": observed, "limit": target})
    return rows


def main():
    result = {
        "exact_prefix_cases": check_prefixes(),
        "finite_character_factor_cases": check_character_factor(),
        "finite_tate_formula_cases": check_finite_tate(),
        "boundary_layer": check_boundary_layer(),
        "status": "PASS",
        "scope": "Regression of exact prefixes and finite normalizations; not a proof of Milnor B.",
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
