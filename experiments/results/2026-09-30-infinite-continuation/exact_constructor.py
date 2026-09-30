#!/usr/bin/env python3
"""Exact constructor for the polynomial in REPORT_ZH.md §§3–5.

The infinite statements are proved in the report. This command constructs one
chosen instance; optional checks detect implementation errors only.
Python >= 3.10, standard library only. No network access or remote writes.
"""
from __future__ import annotations

import argparse
import json
from fractions import Fraction
from functools import reduce
from math import comb, factorial, gcd, lcm
from pathlib import Path
from typing import Any


def factorial_ratio(h: int, j: int, n: int) -> int:
    """Return C_h(j,n), with exact divisibility checked."""
    if h < 2 or j < 0 or n < 0:
        raise ValueError("Require h >= 2 and j,n >= 0.")
    numerator = factorial(h * (j + n)) * factorial(j)
    denominator = factorial(h * j) * factorial(j + n) * factorial(n) ** (h - 1)
    quotient, remainder = divmod(numerator, denominator)
    if remainder:
        raise ArithmeticError("Factorial ratio is not integral: implementation error.")
    return quotient


def build(h: int, n: int, verify: bool = False) -> dict[str, Any]:
    if h < 2 or n < 1:
        raise ValueError("Require h >= 2 and n >= 1.")
    degree = 2 * (h - 1) * n
    raw = [(-1) ** j * comb(degree, j) * factorial_ratio(h, j, n) ** 2
           for j in range(degree + 1)]
    content = reduce(gcd, (abs(c) for c in raw))
    polynomial = [c // content for c in raw]
    normalization = sum((-1) ** j * c for j, c in enumerate(polynomial))
    if normalization <= 0:
        raise ArithmeticError("Normalization must be positive.")
    quotient = [0] * degree
    quotient[-1] = -polynomial[-1]
    for j in range(degree - 2, -1, -1):
        quotient[j] = -polynomial[j + 1] - quotient[j + 1]
    if quotient[0] != normalization - polynomial[0]:
        raise ArithmeticError("Polynomial division check failed.")

    clearing_lcm = 1
    for k in range(1, h * degree + 1):
        clearing_lcm = lcm(clearing_lcm, k)
    components = {}
    for v in range(1, h):
        numerator = sum((Fraction(c, (v + h * j) ** 2)
                         for j, c in enumerate(quotient)), Fraction())
        if (numerator * clearing_lcm**2).denominator != 1:
            raise ArithmeticError("Global denominator certificate failed.")
        components[str(v)] = str(numerator / normalization)

    if verify:
        for v in range(1, h):
            for k in range(n):
                z = Fraction(v, h) + k
                ordinary = sum((Fraction(c) / (z + j)
                                for j, c in enumerate(polynomial)), Fraction())
                logarithmic = sum((Fraction(c) / (z + j)**2
                                   for j, c in enumerate(polynomial)), Fraction())
                if ordinary or logarithmic:
                    raise ArithmeticError("Confluent moment identity failed.")

    unit_q_error = (Fraction(7 * h, 2) * Fraction(3, 17)**n
                    * Fraction(polynomial[-1], normalization))
    return {
        "h": h, "M": 2*h, "n": n, "degree": degree,
        "raw_content": str(content),
        "primitive_polynomial_coefficients_ascending": [str(c) for c in polynomial],
        "normalization_A_tilde": str(normalization),
        "quotient_T_coefficients_ascending": [str(c) for c in quotient],
        "rational_components_b_v": components,
        "L": str(clearing_lcm),
        "scalar_denominator_certificate_A_tilde_L_squared": str(normalization * clearing_lcm**2),
        "error_certificate_per_l1_unit_q": str(unit_q_error),
        "confluent_moment_checks_requested": verify,
        "proof_scope": "One constructed instance; the all-order proofs are in REPORT_ZH.md."
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("h", type=int)
    parser.add_argument("n", type=int)
    parser.add_argument("--verify", action="store_true")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    try:
        result = build(args.h, args.n, args.verify)
    except (ValueError, ArithmeticError) as exc:
        parser.error(str(exc))
    text = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(text, encoding="utf-8")
    else:
        print(text, end="")


if __name__ == "__main__":
    main()
