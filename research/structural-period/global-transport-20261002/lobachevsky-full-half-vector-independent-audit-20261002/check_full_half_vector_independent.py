#!/usr/bin/env python3
"""Fresh exact regression checks; the accompanying proof covers all M and d."""
import hashlib
import json
import math
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent


def trim(p):
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def divrem_monic(a, b):
    a = trim(list(a))
    assert b[-1] == 1
    q = [0] * max(1, len(a) - len(b) + 1)
    while len(a) >= len(b) and a != [0]:
        shift = len(a) - len(b)
        coefficient = a[-1]
        q[shift] += coefficient
        for j, value in enumerate(b):
            a[shift + j] -= coefficient * value
        trim(a)
    return trim(q), a


cyclotomics = {}
for m in range(1, 81):
    p = [-1] + [0] * (m - 1) + [1]
    for divisor in range(1, m):
        if m % divisor == 0:
            p, remainder = divrem_monic(p, cyclotomics[divisor])
            assert remainder == [0]
    cyclotomics[m] = p

gram_checks = 0
boundary_checks = 0
for m in range(3, 81):
    upper = range(1, (m + 1) // 2)
    for a in upper:
        for b in range(a, (m + 1) // 2):
            # 4 sin(ar) sin(br) = ζ^((a-b)r)+ζ^((b-a)r)
            #                           -ζ^((a+b)r)-ζ^(-(a+b)r).
            p = [0] * m
            for r in range(1, m):
                p[((a - b) * r) % m] += 1
                p[((b - a) * r) % m] += 1
                p[((a + b) * r) % m] -= 1
                p[((-a - b) * r) % m] -= 1
            p[0] -= 2 * m * (a == b)
            assert divrem_monic(p, cyclotomics[m])[1] == [0], (m, a, b)
            gram_checks += 1
    if m % 2 == 0:
        # The excluded Nyquist sine column is exactly zero.
        a = m // 2
        for r in range(1, m):
            assert a * r % m == -a * r % m
        boundary_checks += 1
    # exp(2πi/M) and its inverse are distinct for M>=3.
    assert 1 % m != -1 % m
    boundary_checks += 1

gamma_checks = 0
exponent_checks = 0
for d in range(2, 101):
    beta = Fraction(4 * d - 3, 2)
    # Gamma(1/2-(2d-1))/sqrt(pi), by recurrence alone.
    g = Fraction(1)
    for j in range(1, 2 * d):
        g /= Fraction(1, 2) - j
    # 4 Gamma(-beta)/sqrt(2pi) = (2g)*sqrt(2).
    normalized = 2 * g
    target = Fraction(-(2 ** (4 * d - 1)) * math.factorial(2 * d - 1),
                      math.factorial(4 * d - 2))
    assert normalized == target and normalized < 0
    gamma_checks += 1
    assert beta + 4 - 2 * d == Fraction(5, 2)
    assert beta - (2 * d - 4) == Fraction(5, 2)
    assert beta.denominator == 2
    if d >= 3:
        assert beta > Fraction(7, 2)
    exponent_checks += 1

result = {
    "status": "pass",
    "arithmetic": "exact integers, polynomial division, and fractions only",
    "gram_moduli": {"min": 3, "max": 80},
    "gram_pair_checks": gram_checks,
    "boundary_checks": boundary_checks,
    "gamma_d_range": {"min": 2, "max": 100},
    "gamma_checks": gamma_checks,
    "exponent_checks": exponent_checks,
    "total_asserted_cases": gram_checks + boundary_checks + gamma_checks + exponent_checks,
    "helper_imports": "none from author or previous auditors",
    "scope": "Finite regression checks; arbitrary-parameter theorem is proved in the audit report",
    "checker_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
}
(HERE / "independent-check-results.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
