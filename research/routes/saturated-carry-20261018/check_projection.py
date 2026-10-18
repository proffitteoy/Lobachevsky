#!/usr/bin/env python3
"""Exact finite audit of the projection identity; proof remains in ANALYTIC_RESIZING_ZH.md."""
from fractions import Fraction as F
from math import comb
import json
from pathlib import Path


def projection(d, m):
    if m < d:
        return [F(int(i == m)) for i in range(d)]
    den = comb(m + d, d)
    return [F((-1) ** (d - 1 - i) * comb(d + i, i) * comb(m, i)
              * comb(m - i - 1, d - i - 1), den) for i in range(d)]


orthogonality_checks = 0
coefficient_checks = 0
for d in range(1, 9):
    for m in range(41):
        cs = projection(d, m)
        for j in range(d):
            assert sum((cs[i] / (i + j + 1) for i in range(d)), F(0)) == F(1, m + j + 1)
            orthogonality_checks += 1
        for ci in cs:
            assert (comb(m + d, d) * ci).denominator == 1
            coefficient_checks += 1

source_coefficient_checks = 0
for d in range(1, 11):
    for z in range(min(5, d - 1) + 1):
        for m in range(31):
            if m + z < d:
                e = 1
            else:
                e = comb(m + d, d)
                for a in range(1, z + 1):
                    e *= m + d + a
            for a in range(z + 1):
                for ci in projection(d, m + a):
                    assert (e * ci).denominator == 1
                    source_coefficient_checks += 1

log2_lower = 2 * sum((F(1, (2*k + 1) * 3**(2*k + 1)) for k in range(4)), F(0))
assert log2_lower > F(693, 1000)
sqrt2_lower = F(707, 500)
assert sqrt2_lower**2 < 2
sin_sq_upper = (2 - sqrt2_lower) / 4
assert sin_sq_upper < F(383, 1000)**2
assert 2 * F(693, 1000) - 1 > F(383, 1000)
assert 8 * log2_lower > 4 * (1 + F(383, 1000))

result = {
    "status": "PASS",
    "arithmetic": "Python standard-library fractions.Fraction; no floating-point claims",
    "scope": {
        "projection_d": [1, 8], "projection_m": [0, 40],
        "source_d": [1, 10], "source_m": [0, 30],
        "source_z": "0 <= z <= min(5, d-1)",
    },
    "orthogonality_checks": orthogonality_checks,
    "projection_coefficient_integrality_checks": coefficient_checks,
    "source_coefficient_integrality_checks": source_coefficient_checks,
    "constants": {
        "log2_strict_lower": str(log2_lower),
        "sqrt2_strict_lower": str(sqrt2_lower),
        "sin_pi_over_8_squared_strict_upper": str(sin_sq_upper),
    },
    "limitation": "These finite checks audit formulas and exact constants; general-n statements use the written proofs.",
}
out = Path(__file__).with_name("projection_checks.json")
out.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(json.dumps(result, indent=2, ensure_ascii=False))
