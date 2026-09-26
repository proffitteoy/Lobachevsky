#!/usr/bin/env python3
"""Exact M=8 audit of Legendre sums, local residues and denominator ideals.

Python >= 3.10, standard library only.  This verifies finite instances of
identities proved in REPORT_ZH.md.  It does not prove a limiting gcd estimate
or Milnor B.  No networking and no modification of a remote repository.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations
from math import comb, gcd, isqrt, lcm, log
from pathlib import Path
import json
import platform
import sys
import time

SOURCE_COMMIT = "d3ae08e7270e119e2a90eafad3af3cf3acb69734"
DIRECTIONS = [(1, -1), (1, 0), (2, -1), (1, -2), (1, 1), (3, 1), (5, 2)]


def chi4(k: int) -> int:
    return 0 if k % 2 == 0 else (1 if k % 4 == 1 else -1)


def chi8(k: int) -> int:
    return 0 if k % 2 == 0 else (1 if k % 8 in (1, 3) else -1)


def primes_to(limit: int) -> list[int]:
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[:2] = b"\x00\x00"
    for p in range(2, isqrt(limit) + 1):
        if sieve[p]:
            sieve[p * p : limit + 1 : p] = b"\x00" * ((limit - p * p) // p + 1)
    return [p for p in range(2, limit + 1) if sieve[p]]


def ideal_norm(D: int, a: int, b: int) -> int:
    """Norm of (D, a+b*sqrt(2)) in Z[sqrt(2)], by the Smith formula."""
    if D <= 0:
        raise ValueError("D must be positive")
    g = gcd(a, b)
    if g == 0:
        return D * D
    return gcd(D, g) * gcd(D, abs(a * a - 2 * b * b) // g)


def lattice_index(columns: list[tuple[int, int]]) -> int:
    """Independent gcd-of-maximal-minors formula for a rank-two lattice."""
    index = 0
    for (a, b), (c, d) in combinations(columns, 2):
        index = gcd(index, a * d - b * c)
    return index


@dataclass
class Data:
    n: int
    T: int
    A: int
    L: int
    w: list[int]
    W: list[int]
    P: int
    Q: int
    odd_gcd: int
    even_gcd: int

    @property
    def D(self) -> int:
        return self.A * self.L * self.L

    @property
    def G(self) -> int:
        return gcd(self.odd_gcd, self.even_gcd)

    @property
    def c(self) -> int:
        return gcd(self.D, gcd(self.P, self.Q))


def cutoff_index(k: int) -> int:
    return max(0, (k + 1) // 4)


def build(n: int) -> Data:
    if n < 1:
        raise ValueError("n must be positive")
    T = 4 * n + 2
    L = lcm(*range(1, T + 1))
    w = [1] + [comb(n, j) * comb(n + j, j) // 2 for j in range(1, n + 1)]
    W = [0] * (n + 1)
    running = 0
    for j in range(n, -1, -1):
        running += w[j]
        W[j] = running
    P = Q = 0
    for k in range(1, T + 1):
        coef = W[cutoff_index(k)] * (L // k) ** 2
        if k % 2:
            P += coef * chi8(k)
        elif k % 4 == 2:
            Q += coef * chi4(k // 2)
    odd_gcd = even_gcd = 0
    for j in range(n + 1):
        for k in range(1, 4 * j + 3):
            coef = w[j] * (L // k) ** 2
            if k % 2:
                odd_gcd = gcd(odd_gcd, coef)
            elif k % 4 == 2:
                even_gcd = gcd(even_gcd, coef)
    return Data(n, T, running, L, w, W, P, Q, odd_gcd, even_gcd)


def exact_record(z: Data, q: tuple[int, int]) -> dict:
    s, d = q[0] + q[1], q[0] - q[1]
    a, b = s * z.P, d * z.Q
    G = gcd(z.odd_gcd if s else 0, z.even_gcd if d else 0)
    t = gcd(z.D, abs(s) * z.odd_gcd)
    term = gcd(t, abs(d) * z.even_gcd) * gcd(t, 2 * abs(d) * z.even_gcd)
    full = ideal_norm(z.D, a, b)
    assert full % term == 0
    DL = z.L * z.L // G
    Ya, Yb = a // G, b // G
    lcm_gain = ideal_norm(DL, Ya, Yb)
    scalar_gain = ideal_norm(z.A * DL, Ya, Yb)
    assert scalar_gain % lcm_gain == 0
    A_gain = scalar_gain // lcm_gain
    assert z.A * z.A % A_gain == 0
    correction = term // (G * G)
    assert term % (G * G) == 0
    assert full == G * G * scalar_gain
    return {
        "n": z.n, "q": list(q), "A": z.A, "D": z.D, "G": G,
        "norm_full_gcd": full, "norm_term_gcd": term,
        "extra_gain_integer": full // term,
        "lcm_first_gain_integer": lcm_gain, "A_after_lcm_gain_integer": A_gain,
        "term_over_scalar_correction_integer": correction,
        "R_over_n": log(full // term) / z.n,
        "lcm_first_gain_over_n": log(lcm_gain) / z.n,
        "A_after_lcm_gain_over_n": log(A_gain) / z.n,
        "R_required_over_n": (log(z.A) + 4 * log(z.L) - log(term)) / z.n,
        "Hfin_over_n": log(z.D * z.D // full) / z.n,
        "gcd_A_norm_Y": gcd(z.A, abs(Ya * Ya - 2 * Yb * Yb)),
    }


def residue_components(z: Data, ell: int) -> tuple[int, int]:
    """Z = s*a + sqrt(2)*d*b modulo ell**2; requires ell**2 > T."""
    modulus = ell * ell
    a = sum(
        chi8(t) * z.W[cutoff_index(ell * t)] * pow(t * t, -1, modulus)
        for t in range(1, z.T // ell + 1, 2)
    ) * chi8(ell)
    b = sum(
        chi4(v) * z.W[(ell * v - 1) // 2] * pow(v * v, -1, modulus)
        for v in range(1, (2 * z.n + 1) // ell + 1, 2)
    ) * chi4(ell) * pow(4, -1, modulus)
    return a % modulus, b % modulus


def run(max_n: int, out: Path) -> None:
    start = time.perf_counter()
    counts: dict[str, int] = {}

    def check(name: str, value: bool) -> None:
        if not value:
            raise AssertionError(name)
        counts[name] = counts.get(name, 0) + 1

    # An independent recurrence for u_k in the basis (1,sqrt(2)).
    u = [(0, 0), (1, 0)]
    for k in range(1, 512):
        a, b = u[-1]
        c, d = u[-2]
        u.append((2 * b - c, a - d))
    for k in range(1, 171):
        for q in DIRECTIONS:
            s, d = q[0] + q[1], q[0] - q[1]
            target = (s * chi8(k), d * chi4(k // 2) if k % 2 == 0 else 0)
            actual = tuple(q[0] * u[k][i] + q[1] * u[3 * k][i] for i in (0, 1))
            check("periodic_decomposition", actual == target)

    # Auxiliary arbitrary integral lattices, independent of the Legendre data.
    for D in range(1, 31):
        for a in range(-4, 5):
            for b in range(-4, 5):
                check("smith_vs_maximal_minors", ideal_norm(D, a, b) == lattice_index(
                    [(D, 0), (0, D), (a, b), (2 * b, a)]))

    prime_list = primes_to(4 * max_n + 2)
    selected_n = {5, 17, 23, 47, 97, 101}
    records, common_records, local_examples = [], [], []
    counterexamples = {}
    Lprev, Lcur = 1, 3  # Legendre P_0(3), P_1(3)
    for n in range(1, max_n + 1):
        if n > 1:
            nxt_num = 3 * (2 * n - 1) * Lcur - (n - 1) * Lprev
            check("legendre_recurrence_integrality", nxt_num % n == 0)
            Lprev, Lcur = Lcur, nxt_num // n
        z = build(n)
        check("A_legendre_formula", 2 * z.A == 1 + Lcur)
        check("common_content_divisibility", z.c % z.G == 0)
        check("positive_coordinates", z.P > 0 and z.Q > 0)

        if n <= 16:
            f = h = Fraction(0)
            FP = HQ = Fraction(0)
            for j in range(n + 1):
                f = sum((Fraction(chi8(k), k * k) for k in range(1, 4 * j + 3)), Fraction(0))
                h += Fraction((-1) ** j, (2 * j + 1) ** 2)
                FP += z.w[j] * f
                HQ += z.w[j] * h / 4
            check("independent_fraction_reconstruction_P", FP * z.L * z.L == z.P)
            check("independent_fraction_reconstruction_Q", HQ * z.L * z.L == z.Q)

        reference = exact_record(z, (1, 0))
        check("reference_term_correction_at_most_two", reference["term_over_scalar_correction_integer"] in (1, 2))
        check("universal_content_in_reference_gcd", reference["norm_full_gcd"] % (z.c * z.c) == 0)

        for q in DIRECTIONS:
            s, d = q[0] + q[1], q[0] - q[1]
            a, b = s * z.P, d * z.Q
            rec = exact_record(z, q)
            check("full_gcd_independent_lattice", rec["norm_full_gcd"] == lattice_index(
                [(z.D, 0), (0, z.D), (a, b), (2 * b, a)]))
            go, ge = s * z.odd_gcd, d * z.even_gcd
            check("term_gcd_independent_lattice", rec["norm_term_gcd"] == lattice_index(
                [(z.D, 0), (0, z.D), (go, 0), (0, go), (0, ge), (2 * ge, 0)]))
            check("budget_exact_decomposition", rec["extra_gain_integer"] * rec["term_over_scalar_correction_integer"]
                  == rec["lcm_first_gain_integer"] * rec["A_after_lcm_gain_integer"])
            if s and d:
                cq = gcd(z.D, gcd(a, b))
                check("scaled_common_content_bound", cq <= abs(s * d) * z.c)
                Nden = z.D * z.D // rec["norm_full_gcd"]
                check("denominator_lower_bound", Nden * abs(s * d) * z.c >= z.D)
                # The direct transfer inequality after squaring, with no logarithmic roundoff.
                Rref = reference["extra_gain_integer"]
                K = z.L * z.L // z.G
                check("direct_reference_transfer_bound", Nden * Nden * 2 * (s * d) ** 2 * Rref >= z.A ** 2 * K ** 2)
            if n in selected_n and q in DIRECTIONS[:4]:
                records.append(rec)

        for ell in prime_list:
            if ell * ell <= z.T or ell > z.T or ell == 2:
                continue
            mod = ell * ell
            av, bv = residue_components(z, ell)
            factor = pow((z.L // ell) ** 2, -1, mod)
            check("local_components_from_global_P", av == z.P * factor % mod)
            check("local_components_from_global_Q", bv == z.Q * factor % mod)
            for q in DIRECTIONS:
                s, d = q[0] + q[1], q[0] - q[1]
                actual_a = actual_b = 0
                for t in range(1, z.T // ell + 1):
                    k = ell * t
                    w = z.W[cutoff_index(k)] * pow(t * t, -1, mod)
                    actual_a += w * s * chi8(k)
                    if k % 2 == 0:
                        actual_b += w * d * chi4(k // 2)
                check("local_reduced_vs_original_sum", (actual_a % mod, actual_b % mod) == (s * av % mod, d * bv % mod))
                if s and d and (s * d) % ell:
                    check("full_mod_square_direction_independence", ((s * av) % mod == 0 and (d * bv) % mod == 0)
                          == (av == 0 and bv == 0))
                    if ell % 8 in (3, 5):
                        check("inert_gain_direction_independence", ideal_norm(mod, s * av, d * bv) == ideal_norm(mod, av, bv))
                    elif ell % 8 in (1, 7):
                        c_local = gcd(mod, gcd(av, bv))
                        check("split_residual_at_most_one_branch", ideal_norm(mod, s * av, d * bv) <= c_local * mod)
            if n < ell <= 2 * n:
                # All terms in this tail have one ell factor.
                m = ell - 1 - n
                factorial = [1]
                for j in range(1, ell):
                    factorial.append(factorial[-1] * j % ell)
                for j in range(m + 1, n + 1):
                    rhs = ((-1) ** (j + m) * factorial[m + j] * factorial[j - m - 1]
                           * pow(2 * factorial[j] ** 2 % ell, -1, ell)) % ell
                    check("factorial_weight_mod_ell", z.w[j] % ell == 0 and (z.w[j] // ell) % ell == rhs)
                J = (ell - 1) // 2
                anti = 2 * bv % mod
                expected = chi4(ell) * z.W[J] * pow(2, -1, mod) % mod
                check("antisymmetric_single_tail", anti == expected)
                if n == 5 and ell == 7:
                    counterexamples["Z_7_5_antisymmetric"] = {"basis_1": 0, "basis_sqrt2": anti, "modulus": 49,
                        "W3": z.W[3], "A5": z.A}
            if n in selected_n and z.A % ell:
                local_examples.append({"n": n, "ell": ell, "a": av, "b": bv,
                                       "split": ell % 8 in (1, 7)})

        if n in selected_n:
            common_records.append({"n": n, "A": z.A, "L": z.L, "P": z.P, "Q": z.Q,
                "G_generic": z.G, "c": z.c, "c_over_G": z.c // z.G,
                "log_c_over_G_over_n": log(z.c // z.G) / n,
                "log_L_squared_over_c_over_n": (2 * log(z.L) - log(z.c)) / n,
                "R_reference_over_n": reference["R_over_n"]})
        if n == 5:
            rec = exact_record(z, (1, -1))
            Ya, Yb = 0, 2 * z.Q // rec["G"]
            counterexamples["A_does_not_divide_norm_Y"] = {
                "n": n, "q": [1, -1], "A": z.A, "G": rec["G"],
                "Y_basis_1": Ya, "Y_basis_sqrt2": Yb,
                "gcd_A_norm_Y": rec["gcd_A_norm_Y"],
                "norm_Y_mod_421": (Ya * Ya - 2 * Yb * Yb) % 421,
            }

    out.mkdir(parents=True, exist_ok=True)
    result = {
        "status": "finite exact checks passed; no proof of Milnor B or limiting common-content growth",
        "source_commit": SOURCE_COMMIT, "max_n": max_n, "directions": DIRECTIONS,
        "environment": {"python": sys.version, "platform": platform.platform(), "dependencies": "standard library only"},
        "elapsed_seconds": time.perf_counter() - start,
        "check_counts": counts, "total_checks": sum(counts.values()),
        "counterexamples": counterexamples, "common_content_records": common_records,
        "direction_records": records, "selected_local_records": local_examples,
    }
    (out / "verification.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": result["status"], "max_n": max_n, "total_checks": result["total_checks"],
                      "elapsed_seconds": result["elapsed_seconds"], "check_counts": counts}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-n", type=int, default=101)
    parser.add_argument("--out", type=Path, default=Path(__file__).resolve().parent / "results")
    args = parser.parse_args()
    if args.max_n < 5:
        parser.error("--max-n must be at least 5")
    run(args.max_n, args.out)
