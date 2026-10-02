#!/usr/bin/env python3
"""Independent finite-sum QA, preserved from the reviewer's inline check.

No imports from the author implementation. This checks the two exact B
identities, not the conditional density theorem or the diagonal transfer.
The only additions to the original inline calculation are this description
and a reproducible JSON receipt.
"""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import json


def add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def scale(a, x):
    return (a * x[0], a * x[1])


def sub(x, y):
    return add(x, scale(-1, y))


def mul_sqrt3(x):
    return (3 * x[1], x[0])


# Rebuild the complete sequence through the needed range; no periodic table.
U = [(F(0), F(0)), (F(1), F(0))]
for k in range(1, 500):
    U.append(sub(mul_sqrt3(U[-1]), U[-2]))


def sq(j, q):
    z = (F(0), F(0))
    for k in range(1, 6 * j + 3):
        z = add(z, scale(F(1, k * k),
                        add(scale(q[0], U[k]), scale(q[1], U[5 * k]))))
    return z


def B(n, L, q):
    z = (F(0), F(0))
    for j in range(n + 1):
        z = add(z, scale(comb(n, j) * comb(n + L + j, n), sq(L + j, q)))
    return z


def vp(n, L, s):
    # Differentiate numerator and denominator separately. No logarithmic
    # derivative is used, so zero numerators cause no singularity.
    p, dp = F(1), F(0)
    for j in range(1, n + 1):
        p, dp = p * (j - s), dp * (j - s) - p
    den, dden = F(1), F(0)
    for j in range(n + 1):
        den, dden = den * (L + s + j), dden * (L + s + j) + den
    return (dp * den - p * dden) / (den * den)


directions = [(1, 0), (0, 1), (1, -2), (2, -1), (-3, 4)]
count = 0
for q in directions:
    for L in range(6):
        for n in range(1, 7):
            a = 2 * (n + 1) * (n + L + 1) * (2 * n + L)
            b = (2 * n + L + 1) * (2 * n + L) * (2 * n + L + 2)
            c = (2 * n + L + 1) * L * L
            d = 2 * n * (n + L) * (2 * n + L + 2)
            forcing = (F(0), F(0))
            for v in range(1, 7):
                w = add(scale(q[0], U[2 + v]), scale(q[1], U[5 * (2 + v)]))
                forcing = add(forcing, scale(vp(n, L, F(2 + v, 6)), w))
            rhs = sub(sub(scale(3 * b + c, B(n, L, q)),
                          scale(d, B(n - 1, L, q))),
                      scale(F((-1) ** L * 2 * b, 36), forcing))
            assert scale(a, B(n + 1, L, q)) == rhs, (n, L, q)
            assert scale(2 * n + L + 2, B(n, L + 1, q)) == sub(
                scale(n + 1, B(n + 1, L, q)),
                scale(n + L + 1, B(n, L, q))), (n, L, q)
            count += 1

out = {
    "status": "pass",
    "arithmetic": "Python Fraction pairs in Q(sqrt(3))",
    "fixed_L_B_recurrence_checks": count,
    "contiguous_B_identity_checks": count,
    "directions": [list(q) for q in directions],
    "n_range_inclusive": [1, 6],
    "L_range_inclusive": [0, 5],
    "independence": "Direct original finite sums and a separate quotient derivative; no author-code imports",
    "scope": "Finite exact identity checks only; no independent diagonal implementation or density computation",
}
Path(__file__).with_name("independent-exact-checks.json").write_text(
    json.dumps(out, ensure_ascii=False, indent=2) + "\n")
print(json.dumps(out, ensure_ascii=False, indent=2))
