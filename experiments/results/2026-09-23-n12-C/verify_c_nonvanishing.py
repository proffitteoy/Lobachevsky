#!/usr/bin/env python3
"""Exact regression checks for the 3-power-ray nonvanishing theorem.

Uses only the Python standard library. All mathematical checks use integers
and fractions.Fraction; there is no floating-point nonvanishing test.
The proof for infinitely many orders is in the accompanying Markdown report.
"""
from __future__ import annotations

import argparse
import json
import math
import platform
import sys
import time
from fractions import Fraction as F
from functools import reduce
from pathlib import Path
from typing import TypeAlias

Pair: TypeAlias = tuple[F, F]
PARAMS = (
    ((288, -168), (7, 3), (2, 1)),
    ((14310, -8262), (81, 51), (27, 16)),
)
BASE_COMMIT = "083866755dcbbbb4349e9176fa38ba22f3182edc"


def add(a: Pair, b: Pair) -> Pair:
    return a[0] + b[0], a[1] + b[1]


def sub(a: Pair, b: Pair) -> Pair:
    return a[0] - b[0], a[1] - b[1]


def mul(a: Pair, b: Pair) -> Pair:
    return a[0] * b[0] + 3 * a[1] * b[1], a[0] * b[1] + a[1] * b[0]


def div(a: Pair, b: Pair) -> Pair:
    norm = b[0] * b[0] - 3 * b[1] * b[1]
    if not norm:
        raise ZeroDivisionError("Division by zero in Q(sqrt(3))")
    return ((a[0] * b[0] - 3 * a[1] * b[1]) / norm,
            (a[1] * b[0] - a[0] * b[1]) / norm)


def evaluate(coeffs: list[int] | list[F], x: Pair) -> Pair:
    value = (F(0), F(0))
    for c in reversed(coeffs):
        value = add(mul(value, x), (F(c), F(0)))
    return value


def valuation_integer(k: int, p: int = 3) -> int | float:
    if k == 0:
        return math.inf
    k = abs(k)
    result = 0
    while k % p == 0:
        result += 1
        k //= p
    return result


def valuation(r: F, p: int = 3) -> int | float:
    r = F(r)
    if not r:
        return math.inf
    return valuation_integer(r.numerator, p) - valuation_integer(r.denominator, p)


def vpi(r: Pair) -> int | float:
    # v(sqrt(3))=1. The two coordinate valuations have different parity.
    return min(2 * valuation(r[0]), 2 * valuation(r[1]) + 1)


def residue(r: F, modulus: int = 3) -> int:
    r = F(r)
    if math.gcd(r.denominator, modulus) != 1:
        raise ValueError("The rational number is not integral at this modulus")
    return r.numerator * pow(r.denominator, -1, modulus) % modulus


def C(k: int) -> int:
    return math.comb(2*k, k)**2 * math.comb(3*k, k)


def h(k: int) -> int:
    if k < 1:
        raise ValueError("h(k) requires k >= 1")
    return k**3 * C(k)


def floor_log3(k: int) -> int:
    if k < 1:
        raise ValueError("logarithm input must be positive")
    answer = 0
    while k >= 3:
        answer += 1
        k //= 3
    return answer


def factorial_v3(k: int) -> int:
    answer = 0
    while k:
        k //= 3
        answer += k
    return answer


def H_scale(c: int) -> int:
    # v_3(C_{4c} binom(4c,c)^3), using factorial valuations only.
    return (factorial_v3(8*c) + factorial_v3(12*c) - 5*factorial_v3(4*c)
            + 3*(factorial_v3(4*c)-factorial_v3(c)-factorial_v3(3*c)))


def ray_threshold(c: int) -> dict[str, int]:
    H = H_scale(c)
    m = max(0, H - int(valuation_integer(c)) - 2)
    minimum_n = max(3, (H + 2)//2)
    while c * 3**m < minimum_n:
        m += 1
    return {"c": c, "H": H, "sufficient_m": m, "first_order_under_bound": c*3**m}


def denominator(n: int, primitive: bool = True) -> tuple[list[int], int]:
    """Ascending coefficients; also return the removed positive content."""
    if n < 1:
        raise ValueError("n must be positive")
    descending = [C(n)]
    for j in range(3*n):
        numerator = (-descending[-1]*6*(3*n-j)*(2*n+2*j+1)
                     *(3*n+3*j+1)*(3*n+3*j+2))
        divisor = (j+1)**4
        value, rem = divmod(numerator, divisor)
        assert rem == 0
        descending.append(value)
    content = abs(reduce(math.gcd, descending)) if primitive else 1
    return [q//content for q in reversed(descending)], content


def numerators(n: int, q: list[int], max_ell: int = 1) -> list[list[F]]:
    d = 3*n
    a = [F(0)] + [F(1, h(k)) for k in range(1, d+1)]
    ps = [[F(0)]*(d+1) for _ in range(max_ell+1)]
    for k in range(1, d+1):
        for j in range(1, k+1):
            value = q[k-j]*a[j]
            for ell in range(max_ell+1):
                ps[ell][k] += j**ell*value
    return ps


def approximants(n: int) -> tuple[list[Pair], list[int | float], list[int]]:
    q, content = denominator(n)
    p0, p1 = numerators(n, q)
    answers, raw_q_valuations = [], []
    for x0, A0, B0 in PARAMS:
        x, A, B = tuple(map(F, x0)), tuple(map(F, A0)), tuple(map(F, B0))
        qx = evaluate(q, x)
        assert qx != (F(0), F(0))
        U = sub(mul(A, evaluate(p1, x)), mul(B, evaluate(p0, x)))
        answers.append(div(U, qx))
        raw_q_valuations.append(vpi(qx) + 2*valuation_integer(content))
    return answers, raw_q_valuations, q


def partial(case: int, length: int) -> Pair:
    x0, A0, B0 = PARAMS[case-1]
    x = tuple(map(F, x0))
    power, total = (F(1), F(0)), (F(0), F(0))
    for k in range(1, length+1):
        power = mul(power, x)
        w = (F(A0[0]*k-B0[0]), F(A0[1]*k-B0[1]))
        value = mul(power, w)
        total = add(total, (value[0]/h(k), value[1]/h(k)))
    return total


def record(n: int, rs: list[Pair], qv: list[int | float]) -> dict:
    ratio = div(rs[0], rs[1])
    d = rs[0][1]*rs[1][0] - rs[0][0]*rs[1][1]
    norm2 = rs[1][0]**2 - 3*rs[1][1]**2
    result = {
        "n": n,
        "raw_Q_vpi": qv,
        "R_vpi": [vpi(r) for r in rs],
        "coefficient_residues": {
            "R1_rational_over_3": residue(rs[0][0]/3),
            "R1_radical": residue(rs[0][1]),
            "R2_rational_over_27": residue(rs[1][0]/27),
            "R2_radical_over_9": residue(rs[1][1]/9),
        },
        "cross_coordinate_v3": valuation(d),
        "R2_norm_v3": valuation(norm2),
        "ratio_radical_v3": valuation(ratio[1]),
        "nine_times_ratio_coordinate_residues": [residue(9*t) for t in ratio],
        "ratio_is_not_rational_exactly": bool(ratio[1]),
    }
    assert result["coefficient_residues"] == {
        "R1_rational_over_3": 2, "R1_radical": 2,
        "R2_rational_over_27": 0, "R2_radical_over_9": 1}
    assert result["cross_coordinate_v3"] == 3
    assert result["R2_norm_v3"] == 5
    assert result["ratio_radical_v3"] == -2
    assert result["nine_times_ratio_coordinate_residues"] == [2, 2]
    return result


def verify_known_hp_identity() -> dict:
    count = 0
    for n in range(1, 9):
        q, _ = denominator(n)
        # Independent direct binomial definition, up to common content.
        raw = [((-1)**(3*n-j)*math.comb(3*n, j)*C(4*n-j)
                *math.comb(4*n-j, n)**3) for j in range(3*n+1)]
        g = abs(reduce(math.gcd, raw))
        assert q == [r//g for r in raw]
        aa = [F(0)] + [F(1, h(k)) for k in range(1, 4*n+1)]
        for ell in range(3):
            for k in range(3*n+1, 4*n+1):
                coefficient = sum((F(q[j])*(k-j)**ell*aa[k-j]
                                   for j in range(min(3*n,k-1)+1)), F(0))
                assert coefficient == 0
                count += 1
    return {"orders": list(range(1,9)), "zero_coefficients_verified": count,
            "status": "regression of the existing construction, not a new theorem"}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-order", type=int, default=50,
                        help="finite exploratory check of all orders up to this integer")
    parser.add_argument("--powers", default="0,1,2,3,4")
    parser.add_argument("--extra", default="90,162",
                        help="extra finite checks, including two proved scaled rays")
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("results.json"))
    args = parser.parse_args()
    if args.max_order < 1:
        parser.error("--max-order must be positive")
    exponents = [int(x) for x in args.powers.split(",") if x.strip()]
    extras = [int(x) for x in args.extra.split(",") if x.strip()]
    if any(x < 0 for x in exponents) or any(x < 1 for x in extras):
        parser.error("power exponents must be nonnegative and extra orders positive")
    start = time.perf_counter()
    for k in range(1,10001):
        exact = (3*int(valuation_integer(k)) + factorial_v3(2*k)
                 + factorial_v3(3*k) - 5*factorial_v3(k))
        assert exact <= 3*floor_log3(3*k)
        if k <= 300:
            assert exact == valuation_integer(h(k))
        if k >= 9:
            assert floor_log3(3*k) <= F(k,3)
    t13, t21, t18, t28 = partial(1,3), partial(2,1), partial(1,8), partial(2,8)
    assert t13 == (F(125268,175), F(-72532,175))
    assert t21 == (F(-15795,2), F(9117,2))
    assert vpi(sub(t18,t13)) >= 6
    assert vpi(sub(t28,t21)) >= 7
    hp_checks = verify_known_hp_identity()
    power_orders = {3**m for m in exponents}
    orders = sorted(set(range(1,args.max_order+1)) | power_orders | set(extras))
    rows, stored = [], {}
    for n in orders:
        rs, qv, _ = approximants(n)
        stored[n] = rs
        rows.append(record(n,rs,qv))
        if n in power_orders:
            assert qv == [4,4]
    mixed = []
    if 81 in stored and 162 in stored:
        ratio = div(stored[81][0],stored[162][1])
        assert [residue(9*t) for t in ratio] == [2,2]
        mixed.append({"first_order":81,"second_order":162,
                      "nine_times_ratio_coordinate_residues":[2,2]})
    result = {
        "source_base_commit": BASE_COMMIT,
        "environment": {"python":sys.version,"platform":platform.platform()},
        "arithmetic":"Python integers and fractions.Fraction only",
        "theorem_scope":"all n=3^m; also sufficiently large orders on each fixed ray c*3^m",
        "unproved_stronger_scope":"the assertion for every positive integer n",
        "finite_orders_tested": orders,
        "number_of_orders_tested":len(orders),
        "powers_of_three_tested":sorted(power_orders),
        "valuation_bound_checks":10000,
        "factorial_formula_direct_checks":300,
        "existing_HP_regression":hp_checks,
        "low_order_exact_values":{
            "T1_3":[str(t) for t in t13], "T2_1":[str(t) for t in t21],
            "R1_1":[str(t) for t in stored[1][0]],
            "R2_1":[str(t) for t in stored[1][1]],
        },
        "ray_sufficient_thresholds":[ray_threshold(c) for c in range(1,13)],
        "records":rows,
        "mixed_order_checks":mixed,
        "elapsed_seconds":time.perf_counter()-start,
        "all_checks_passed":True,
        "evidence_boundary":"Finite checks corroborate the written proof; they are not its replacement."
    }
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"all_checks_passed":True,"orders_tested":len(orders),
                      "power_orders":sorted(power_orders),"output":str(args.output),
                      "elapsed_seconds":round(result["elapsed_seconds"],3)},ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
