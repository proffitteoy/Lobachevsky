#!/usr/bin/env python3
"""Exact normalization certificates for the additional route 9 notes.

No numerical search for Lobachevsky relations is performed.  The general
statements are proved in the notes; these computations audit their constants.
"""

from fractions import Fraction
from functools import reduce
from math import gcd, lcm
import json


def product_polynomial(factors):
    result = [1]
    for factor in factors:
        value = [0] * (len(result) + len(factor) - 1)
        for i, a in enumerate(result):
            for j, b in enumerate(factor):
                value[i + j] += a * b
        result = value
    return result


def quadrature_weight(n, j):
    # Work with X = x^2, and integrate each X^ell as x^(2ell).
    polynomial = product_polynomial(
        [[-h * h, 1] for h in range(n) if h != j]
    )
    denominator = 1
    for h in range(n):
        if h != j:
            denominator *= j * j - h * h
    return sum(
        (Fraction(c * n ** (2 * ell), (2 * ell + 1) * denominator)
         for ell, c in enumerate(polynomial)),
        Fraction(0),
    )


def valuation2_integer(value):
    if not value:
        raise ValueError("zero has no finite valuation")
    value = abs(value)
    return (value & -value).bit_length() - 1


def valuation2(value):
    value = Fraction(value)
    return valuation2_integer(value.numerator) - valuation2_integer(value.denominator)


def residue4(value):
    value = Fraction(value)
    assert value.denominator % 2 == 1
    return value.numerator * pow(value.denominator, -1, 4) % 4


def audit_dyadic_weights():
    records = []
    for n in (4, 8, 16, 32):
        s = n.bit_length() - 1
        odd_weights = {j: quadrature_weight(n, j) for j in range(1, n, 2)}
        assert all(valuation2(v) == s + 1 for v in odd_weights.values())
        ratio = odd_weights[1] / odd_weights[n - 1]
        difference = odd_weights[1] - odd_weights[n - 1]
        assert residue4(ratio) == 3
        assert valuation2(difference) == s + 2
        records.append({
            "n": n,
            "odd_weights_checked": len(odd_weights),
            "ratio_mod_4": residue4(ratio),
            "difference_valuation_2": valuation2(difference),
        })
    weights = [quadrature_weight(4, 4 - r) for r in range(1, 5)]
    scale = lcm(*(v.denominator for v in weights))
    integers = [int(scale * v) for v in weights]
    common = reduce(gcd, integers)
    primitive = [v // common for v in integers]
    assert primitive == [920, -1908, 4392, -2459]
    return {"records": records, "primitive_n4_weights": primitive}


def cyclotomic_reduce17(polynomial):
    # First reduce X^17=1, then eliminate X^16 using Phi_17=0.
    cyclic = [0] * 17
    for i, value in enumerate(polynomial):
        cyclic[i % 17] += value
    top = cyclic[16]
    return [cyclic[i] - top for i in range(16)]


def multiply17(a, b):
    value = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            value[i + j] += x * y
    return cyclotomic_reduce17(value)


def power17(a, exponent):
    value = [1] + [0] * 15
    while exponent:
        if exponent & 1:
            value = multiply17(value, a)
        a = multiply17(a, a)
        exponent //= 2
    return value


def audit_internal_constant():
    numerator = [1] + [0] * 15
    denominator = numerator[:]
    for j in range(1, 5):
        cosine = [0] * 17
        cosine[(4 * j) % 17] += 1
        cosine[(-4 * j) % 17] += 1
        numerator = multiply17(numerator, power17(cyclotomic_reduce17(cosine), 4))
        cosine[0] += 2
        denominator = multiply17(denominator, cyclotomic_reduce17(cosine))
    difference = [a - b for a, b in zip(numerator, denominator)]
    expected = [216, 0, -535, -1132, -1468, -1348, -850, -238,
                159, 159, -238, -850, -1348, -1468, -1132, -535]
    assert difference == expected
    assert any(difference) and any(denominator)
    return {
        "cyclotomic_order": 17,
        "numerator_minus_denominator_mod_Phi17": difference,
        "K_not_equal_to_1": True,
        "purpose": "Exact obstruction to automatic propagation of near-1 conjugates; not a period counterexample.",
    }


def main():
    result = {
        "status": "PASS",
        "arithmetic": "Python integers and fractions.Fraction",
        "dyadic_weights": audit_dyadic_weights(),
        "relative_conjugate_constant": audit_internal_constant(),
        "scope": "Finite audits of exact algebraic constants; no proof or disproof of Milnor conjecture B.",
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
