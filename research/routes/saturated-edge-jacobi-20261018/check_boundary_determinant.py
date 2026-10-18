#!/usr/bin/env python3
"""Exact tests of the two-axis boundary Gram determinant; no CAS needed."""
from fractions import Fraction as Q
from math import factorial, log, sqrt
from pathlib import Path
import json
import platform


def determinant(matrix):
    a = [row[:] for row in matrix]
    out = Q(1)
    for k in range(len(a)):
        pivot = next((i for i in range(k, len(a)) if a[i][k]), None)
        if pivot is None:
            return Q(0)
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            out = -out
        z = a[k][k]
        out *= z
        for i in range(k + 1, len(a)):
            f = a[i][k] / z
            for j in range(k + 1, len(a)):
                a[i][j] -= f * a[k][j]
    return out


def check():
    count = 0
    for h in (3, 4, 6, 12):
        for a in (0, 1, 12, 120):
            for n in range(7):
                exponents = [(0, 0)] + [(h*j, 0) for j in range(1, n+1)]
                exponents += [(0, h*j) for j in range(1, n+1)]
                gram = [[Q(1, (a+i+k+1)*(a+j+l+1))
                         for k, l in exponents] for i, j in exponents]
                cauchy = [[Q(1, a+h*(i+j)+1) for j in range(n+1)]
                          for i in range(n+1)]
                det_g = determinant(gram)
                det_c = determinant(cauchy)
                product = Q(1, h**(n+1))
                for j in range(1, n+1):
                    product *= factorial(j)**2
                z = Q(a+1, h)
                for i in range(n+1):
                    for j in range(n+1):
                        product /= z+i+j
                assert det_c == product, (h, a, n, "Cauchy")
                assert det_g == Q(1, a+1)**(2*n)*det_c**2, (h, a, n, "axes")
                assert det_g > 0
                count += 1
    result = {
        "status": "passed",
        "python": platform.python_version(),
        "arithmetic": "fractions.Fraction, exact unbounded Python integers",
        "cases": count,
        "exact_identities_per_case": 2,
        "positive_determinants": count,
        "h": [3, 4, 6, 12],
        "a": [0, 1, 12, 120],
        "n": [0, 6],
        "illustrative_double_precision_rates": {
            "boundary_shape_gain": 4*log(2),
            "coordinate_sup_rate": 8*log(2)-2*log(2+sqrt(3)),
            "coordinate_with_boundary_shape_rate": 12*log(2)-2*log(2+sqrt(3))
        },
        "scope": "Exact finite checks support identities; asymptotics and all-order conclusions use the written proofs."
    }
    path = Path(__file__).with_name("boundary_determinant_checks.json")
    path.write_text(json.dumps(result, ensure_ascii=False, indent=2)+"\n")
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    check()
