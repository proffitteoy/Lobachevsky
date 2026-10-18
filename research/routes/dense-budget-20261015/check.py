"""Exact checks for the stated local bounds, not a proof of Milnor's conjecture."""
from __future__ import annotations

import argparse
from fractions import Fraction
import hashlib
import json
import math
from pathlib import Path
import platform

import sympy as sp


def valuation(value: int, p: int) -> int:
    assert value != 0
    out = 0
    while value % p == 0:
        value //= p
        out += 1
    return out


def local_beta(a: int, b: int, d: int, M: int, p: int) -> int:
    costs = []
    for rho in range(min(a, p - 1) + 1):
        kappa = (2 * (a // p) - 2 * ((a - rho) // p)
                 + 2 * ((M * rho + b) // p)
                 - 2 * ((M * rho) // p) - 2 * (b // p))
        actual = math.comb(a, rho) ** 2 * math.comb(M * rho + b, b) ** 2
        assert valuation(actual, p) == kappa
        cap = 2 * (1 + (a - rho) // p)
        # Convex integer allocation: each successive marginal costs two more.
        costs.extend(2 * m + kappa - 4 for m in range(1, cap + 1))
    costs.sort()
    assert len(costs) >= d
    factorial = 2 * sum(valuation(math.factorial(i), p) for i in range(d))
    return sum(costs[:d]) - factorial


def run() -> dict:
    counts = {"p_le_a": 0, "a_lt_p_le_half_Ma": 0, "half_Ma_lt_p": 0}
    parameters = 0
    for M in (4, 6, 8, 12):
        for A in range(2, 6):
            for B in range(1, A):
                for C in range(1, A - B + 1):
                    for n in (1, 2, 4):
                        parameters += 1
                        a, b, d = A * n, B * n, C * n
                        for p in map(int, sp.primerange(2, M * a + 1)):
                            if M % p == 0 or p * p <= M * a + b:
                                continue
                            beta = local_beta(a, b, d, M, p)
                            if p <= a:
                                assert beta <= 2 * d
                                counts["p_le_a"] += 1
                            elif 2 * p <= M * a:
                                assert beta <= 0
                                counts["a_lt_p_le_half_Ma"] += 1
                            else:
                                assert beta == -2 * d
                                counts["half_Ma_lt_p"] += 1
    exp_lower = sum((Fraction(4 ** k, math.factorial(k)) for k in range(8)), Fraction())
    gap = exp_lower - Fraction(3125, 64)
    assert gap > 0
    t = sp.Symbol("t")
    derivative_checks = 0
    for L, a, b, s, d in ((2, 4, 1, 2, 2), (6, 4, 1, 2, 2), (6, 6, 2, 2, 2)):
        assert s * b + 2 * d <= a + 2
        f = (sp.Rational((-1) ** (s * b) * L ** a * math.factorial(a),
                         math.factorial(b) ** s)
             * sp.prod((t - i) ** s for i in range(1, b + 1))
             / sp.prod(t + L * j for j in range(a + 1)))
        weights = [math.comb(a, j) * math.comb(L * j + b, b) ** s for j in range(a + 1)]
        for degree in range(2 * d - 1):
            P = t ** degree
            partial = sum((-1) ** j * weights[j] * P.subs(t, -L * j) / (t + L * j)
                          for j in range(a + 1))
            pure_double = -sum((-1) ** j * weights[j] * P.subs(t, -L * j) / (t + L * j) ** 2
                               for j in range(a + 1))
            assert sp.cancel(f * P - partial) == 0
            assert sp.cancel(sp.diff(f * P, t) - pure_double) == 0
            for k in range(1, b + 1):
                assert sp.diff(f * P, t).subs(t, k) == 0
            derivative_checks += 1
    return {"status": "passed", "scope": "finite exact checks; global conclusions require the report proofs",
            "python": platform.python_version(), "sympy": sp.__version__,
            "parameter_cases": parameters, "local_cases": counts,
            "exp4_partial_sum": str(exp_lower), "strict_rational_gap": str(gap),
            "half_period_derivative_checks": derivative_checks,
            "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled.")
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    if args.output.exists():
        raise FileExistsError(args.output)
    result = run()
    with args.output.open("x", encoding="utf-8") as handle:
        json.dump(result, handle, indent=2, ensure_ascii=False)
        handle.write("\n")
    print(json.dumps(result, ensure_ascii=False))
