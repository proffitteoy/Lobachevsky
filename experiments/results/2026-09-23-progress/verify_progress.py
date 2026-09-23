#!/usr/bin/env python3
"""Checks accompanying progress_2026-09-23_zh.md.

Exact checks: integer relation matrices, Smith forms, polynomial moments,
             and proof-backed integer threshold/sign certificates.
Supplementary checks: mpmath, NOT interval arithmetic and NOT proof certificates.

Run: python verify_progress.py --output verification_results.json
Dependencies: sympy, mpmath. No network or repository credentials required.
"""
from __future__ import annotations

import argparse
import itertools
import json
import math
from collections import Counter
from pathlib import Path
from typing import Any, Sequence

import mpmath as mp
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form


def require_integer(value: int, name: str, minimum: int) -> None:
    if isinstance(value, bool) or not isinstance(value, int) or value < minimum:
        raise ValueError(f"{name} must be an integer >= {minimum}")


def finite_height_certificate(N: int, m: int, H: int) -> dict[str, Any]:
    """Return the theorem's exact applicability test; no special values evaluated."""
    require_integer(N, "N", 1)
    require_integer(m, "m", 2)
    require_integer(H, "H", 1)
    B = H * m * (m + 1) // 2
    threshold = 8 * H * m ** (B + 2)
    applies = N >= threshold
    return {
        "N": str(N), "m": m, "H": H, "B": B,
        "threshold": str(threshold), "applies": applies,
        "lower_bound": f"pi / (4 * {m}^2 * N^{2*m-1})" if applies else None,
        "scope": "all nonzero integer vectors of length m and sup norm <= H",
        "method": "exact integer comparison plus Theorem A, not floating point",
    }


def sign_certificate(N: int, coefficients: Sequence[int]) -> dict[str, Any]:
    """Determine sign under Theorem A's threshold using integer arithmetic only.

    The product comparison can be large for very large input coefficients;
    this implementation targets moderate coefficient height.
    """
    c = list(coefficients)
    if len(c) < 2 or any(isinstance(x, bool) or not isinstance(x, int) for x in c):
        raise ValueError("coefficients must be at least two integers")
    if not any(c):
        raise ValueError("the coefficient vector must be nonzero")
    H = max(map(abs, c))
    cert = finite_height_certificate(N, len(c), H)
    if not cert["applies"]:
        raise ValueError("Theorem A's sufficient threshold is not met")
    S1 = sum(j * a for j, a in enumerate(c, 1))
    if S1:
        return {"case": "first moment", "witness": str(S1), "sign": 1 if S1 > 0 else -1}
    P = math.prod(j ** (j*a) for j, a in enumerate(c, 1) if a > 0)
    Q = math.prod(j ** (-j*a) for j, a in enumerate(c, 1) if a < 0)
    if P != Q:
        return {"case": "integer product comparison", "P": str(P), "Q": str(Q),
                "sign": 1 if Q > P else -1}
    for r in range(1, len(c)):
        moment = sum(a * j ** (2*r+1) for j, a in enumerate(c, 1))
        if moment:
            return {"case": "higher odd moment", "r": r,
                    "witness": str(moment), "sign": 1 if moment > 0 else -1}
    raise AssertionError("Vandermonde nondegeneracy would be violated")


def prime_power_rows(N: int, p: int) -> sp.Matrix:
    """Independent odd distribution rows, with e_0=e_(N/2)=0 by definition."""
    width = (N - 1) // 2
    rows: list[list[int]] = []

    def add(row: list[int], a: int, coefficient: int) -> None:
        a %= N
        if a == 0 or 2*a == N:
            return
        if 2*a > N:
            a, coefficient = N-a, -coefficient
        row[a-1] += coefficient

    for a in range(1, ((N//p - 1)//2) + 1):
        row = [0] * width
        add(row, p*a, 1)
        for h in range(p):
            add(row, a+h*(N//p), -p)
        rows.append(row)
    return sp.Matrix(rows) if rows else sp.zeros(0, width)


def predicted_nontrivial_factors(p: int, k: int) -> list[int]:
    factors: list[int] = []
    if p == 2:
        if k >= 3:
            factors.append(2 ** (k-2))
            for ell in range(1, k-2):
                factors.extend([2**ell] * 2**(k-ell-3))
    elif k >= 2:
        factors.extend([p**(k-1)] * ((p-1)//2))
        for ell in range(1, k-1):
            factors.extend([p**ell] * ((p-1)**2 * p**(k-ell-2)//2))
    return sorted(factors)


def check_prime_powers(limit: int = 400) -> list[dict[str, Any]]:
    results = []
    for p0 in sp.primerange(2, math.isqrt(limit)+1):
        p = int(p0)
        k, N = 2, p*p
        while N <= limit:
            R = prime_power_rows(N, p)
            d = (N - N//p)//2
            r0 = (N//p - 1)//2
            high = R[:, d:]
            assert high.shape == (r0, r0)
            nonunit_cols = [j-1 for j in range(1, (N-1)//2+1) if j % p == 0]
            primitive_pivots = R[:, nonunit_cols]
            primitive_det = int(primitive_pivots.det(method="domain-ge"))
            assert abs(primitive_det) == 1
            smith = smith_normal_form(high, domain=sp.ZZ)
            diagonal = sorted(abs(int(smith[j,j])) for j in range(r0))
            factors = predicted_nontrivial_factors(p, k)
            expected = [1] * (r0-len(factors)) + factors
            assert diagonal == expected, (N, diagonal, expected)
            index = math.prod(diagonal)
            assert index == p**r0
            high_det = int(high.det(method="domain-ge"))
            assert abs(high_det) == index
            results.append({
                "p": p, "k": k, "N": N, "dimension": d, "relation_count": r0,
                "primitive_pivot_determinant": primitive_det,
                "continuous_index": str(index),
                "smith_diagonal_histogram": {str(x): n for x,n in sorted(Counter(diagonal).items())},
                "optimal_common_denominator": max(factors, default=1), "passed": True,
            })
            k, N = k+1, N*p
    return sorted(results, key=lambda item: item["N"])


def check_dyadic_templates(max_r: int = 8) -> list[dict[str, Any]]:
    t = sp.Symbol("t")
    results = []
    for r in range(1, max_r+1):
        W = sp.Poly((t-1)**2 * sp.prod(t-4**ell for ell in range(1,r)), t)
        c = [2**(r+1-k)*int(W.nth(k)) for k in range(r+2)]
        first = sum(c[k]*2**k for k in range(r+2))
        log_exponent = sum(c[k]*2**k*k for k in range(r+2))
        assert first == log_exponent == 0
        vanished = []
        for n in range(1,r):
            moment = sum(c[k]*2**(k*(2*n+1)) for k in range(r+2))
            assert moment == 0
            vanished.append(2*n+1)
        leading_moment = sum(c[k]*2**(k*(2*r+1)) for k in range(r+2))
        assert leading_moment == 2**(r+1)*int(W.eval(4**r)) > 0
        leading_constant = sp.simplify(sp.pi * sp.zeta(2*r) * leading_moment / (r*(2*r+1)))
        results.append({
            "r": r, "indices": [2**k for k in range(r+2)], "coefficients": c,
            "first_moment": first, "log2_exponent": log_exponent,
            "vanishing_higher_moment_orders": vanished,
            "first_nonzero_odd_moment": str(leading_moment),
            "asymptotic_numerator": str(leading_constant),
            "asymptotic_N_power": 2*r+1, "positive_for_integer_N_at_least": 2**(r+1)+1,
            "passed": True,
        })
    return results


def numerical_box_checks() -> list[dict[str, Any]]:
    """Exhaustive small boxes, evaluated with non-certified floating point."""
    results = []
    for m,H in [(2,1),(3,1),(4,1),(5,1),(6,1),(3,2)]:
        B = H*m*(m+1)//2
        N = 8*H*m**(B+2)
        precision = int(math.ceil(2*m*math.log10(N)))+60
        with mp.workdps(precision):
            vals = [mp.im(mp.polylog(2, mp.exp(2j*mp.pi*j/N)))/2 for j in range(1,m+1)]
            lower = mp.pi / (4*m*m*mp.mpf(N)**(2*m-1))
            minimum = mp.inf
            count = 0
            cases: Counter[str] = Counter()
            for c in itertools.product(range(-H,H+1), repeat=m):
                if not any(c):
                    continue
                certificate = sign_certificate(N,c)
                value = mp.fsum(a*x for a,x in zip(c, vals))
                assert value != 0 and int(mp.sign(value)) == certificate["sign"]
                assert abs(value) >= lower
                minimum = min(minimum, abs(value))
                count += 1
                cases[certificate["case"]] += 1
            results.append({
                "m": m, "H": H, "N": str(N), "precision_decimal_digits": precision,
                "vectors_checked": count, "case_counts": dict(cases),
                "minimum_absolute_value_approx": mp.nstr(minimum, 30),
                "theorem_lower_bound_approx": mp.nstr(lower, 30),
                "minimum_to_theorem_bound_ratio_approx": mp.nstr(minimum/lower, 30),
                "all_signs_and_lower_bounds_matched": True,
                "certified_interval_arithmetic": False,
            })
    return results


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("verification_results.json"))
    parser.add_argument("--skip-numerical", action="store_true")
    args = parser.parse_args()
    # Boundary and error-path checks use exact integer comparisons.
    T_boundary = 8 * 2**5
    assert not finite_height_certificate(T_boundary-1, 2, 1)["applies"]
    assert finite_height_certificate(T_boundary, 2, 1)["applies"]
    for function, arguments in [
        (finite_height_certificate, (10, 1, 1)),
        (finite_height_certificate, (10, 2, 0)),
        (sign_certificate, (1000, [0, 0])),
        (sign_certificate, (3, [1, 1])),
    ]:
        try:
            function(*arguments)
        except ValueError:
            pass
        else:
            raise AssertionError(f"Expected input rejection from {function.__name__}")
    formal = check_prime_powers()
    templates = check_dyadic_templates()
    special_c = [4,-4,0,1]
    m,H = 4,4
    N = 8*H*m**(H*m*(m+1)//2+2)
    special_cert = sign_certificate(N, special_c)
    assert special_cert["case"] == "higher odd moment" and special_cert["sign"] == 1
    numerical = [] if args.skip_numerical else numerical_box_checks()
    record = {
        "title": "Lobachevsky continuation verification",
        "date": "2026-09-23",
        "repository_baseline": "proffitteoy/Lobachevsky@6cb3d972d71fd1b350e88e189add75aded1d2b84",
        "software": {"sympy": sp.__version__, "mpmath": mp.__version__},
        "scope": {
            "formal_checks": "Every nontrivial prime power p^k <= 400, k>=2; exact integer algebra",
            "numeric_checks": "Supplementary mpmath evaluations, not interval certificates",
            "logical_limit": "No assertion of full rational independence for a fixed denominator",
        },
        "prime_power_count": len(formal), "prime_powers": formal,
        "dyadic_template_count": len(templates), "dyadic_templates": templates,
        "higher_moment_sign_certificate_example": {
            "coefficients": special_c, "applicability": finite_height_certificate(N,m,H), "sign": special_cert,
        },
        "numerical_box_count": len(numerical),
        "numerical_vector_count": sum(row["vectors_checked"] for row in numerical),
        "numerical_boxes": numerical,
        "additional_api_checks": {
            "threshold_below_boundary": True, "threshold_at_boundary": True,
            "invalid_input_rejection_cases": 4,
        },
        "status": "All executed checks passed",
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(record, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    print(f"Exact prime-power checks: {len(formal)} passed")
    print(f"Exact dyadic templates: {len(templates)} passed")
    print(f"Supplementary floating-point vectors: {record['numerical_vector_count']} passed")
    print(f"Results written to: {args.output}")


if __name__ == "__main__":
    main()
