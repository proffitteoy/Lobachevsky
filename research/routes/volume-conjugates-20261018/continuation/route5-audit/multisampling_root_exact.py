"""Actual same-field root and prime-divided difference, exact rational arithmetic."""
from fractions import Fraction as F
from functools import lru_cache
from math import gcd
import argparse
import json

from exact_square_root import CyclotomicRing, padd
from multisampling_exact import filter_coefficients


def run(N=4, ell=5, J=1, m=1, qq=(1,)):
    assert ell % N == 1 and gcd(ell, m) == 1
    aa = [a for a in range(1, N // 2) if gcd(a, N) == 1]
    assert len(aa) == len(qq)
    cc = filter_coefficients(ell, J)
    D = ell ** (J + 1)
    M = 2 * N * D * m
    ring = CyclotomicRing(M)
    ring.zpow = lru_cache(None)(ring.zpow)
    V = ring.one
    # For ell == 1 mod N, the combined sine phase is exactly 1.
    assert sum(cc) == 0
    C_ell = sum(c * ell ** j for j, c in enumerate(cc))
    assert C_ell % (8 * N) == 0
    for j, c in enumerate(cc):
        mm = ell ** j * m
        B = ring.one
        for a, q in zip(aa, qq):
            if q == 0:
                continue
            product = ring.one
            for k in range(1, mm + 1):
                exponent = D // ell ** j * a * (2 * k - 1)
                product = ring.mul(product, padd(ring.one, ring.zpow(exponent), -1))
            B = ring.mul(B, ring.power(product, a * q))
        V = ring.mul(V, ring.power(B, c))
    assert ring.automorphism(V, M - 1) == V
    assert all(x.denominator == 1 for x in V)
    assert all(x.denominator == 1 for x in ring.inverse(V))
    V_minus_one = padd(V, ring.one, -1)
    assert V_minus_one != [F(0)]
    A = [x / ell for x in V_minus_one]
    assert all(x.denominator == 1 for x in A)
    prime_square_divides = all((x / ell).denominator == 1 for x in A)
    base_conductor = 2 * N * ell * m
    relative_labels = [1 + base_conductor * j
                       for j in range(ell ** J)]
    assert all(gcd(b, M) == 1 for b in relative_labels)
    norm_relative_V = ring.one
    for b in relative_labels:
        norm_relative_V = ring.mul(norm_relative_V, ring.automorphism(V, b))
    assert norm_relative_V == ring.one
    norm_A = ring.one
    sign_counts = [0, 0]
    negative_labels = []
    for b in range(1, M // 2):
        if gcd(b, M) != 1:
            continue
        norm_A = ring.mul(norm_A, ring.automorphism(A, b))
        parity = sum(a * q * c * (
            ell ** j * m * (b - 1) // 2
            + sum(b * a * (2 * k - 1) // (2 * N * ell ** j * m)
                  for k in range(1, ell ** j * m + 1)))
            for a, q in zip(aa, qq) for j, c in enumerate(cc)) % 2
        sign_counts[parity] += 1
        if parity:
            negative_labels.append(b)
    assert len(norm_A) == 1 and norm_A[0].denominator == 1
    first_nondivisible = next((i, int(x)) for i, x in enumerate(A)
                             if int(x) % ell != 0) if not prime_square_divides else None
    return {
        "N": N, "ell": ell, "J": J, "m": m, "q": list(qq),
        "status": "actual direction; no zero-period hypothesis",
        "conductor": M, "real_degree": ring.degree // 2,
        "filter_coefficients": cc,
        "V_unit_exact": True,
        "V_minus_one_divided_by_ell_integral_exact": True,
        "ell_squared_divides_V_minus_one": prime_square_divides,
        "first_coefficient_of_A_not_divisible_by_ell": first_nondivisible,
        "norm_V_over_first_ell_layer_exact": "1",
        "norm_V_over_Q_exact": "1",
        "norm_V_over_Q_method": "transitivity from explicitly computed relative norm 1",
        "norm_A_exact": str(norm_A[0]),
        "positive_and_negative_conjugate_counts": sign_counts,
        "negative_labels": negative_labels,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--m", type=int, default=1)
    args = parser.parse_args()
    print(json.dumps(run(m=args.m), indent=2))
