"""Exact arithmetic checks for geometric midpoint sampling.

The input directions have their actual nonzero periods.  No numerical relation
is imposed.  This is a finite check of the algebraic objects, not a proof of
conjugate contraction under a hypothetical relation.
"""
import argparse
import json
from fractions import Fraction as F
from math import gcd, isqrt
from functools import lru_cache

from exact_square_root import CyclotomicRing, padd, pmul


def filter_coefficients(Q, J):
    coeffs = [F(-1), F(1)]
    for ell in range(1, J + 1):
        coeffs = pmul(coeffs, [F(-1), F(Q ** (2 * ell - 1))])
    return [int(x) for x in coeffs]


def run_case(N, Q, J, m, qq):
    aa = [a for a in range(1, N // 2) if gcd(a, N) == 1]
    assert len(aa) == len(qq)
    assert N % 2 == 0 and Q >= 3 and Q % 2 == 1 and m % 2 == 1
    assert all(gcd(Q * m, a) == 1 for a, q in zip(aa, qq) if q)
    D = Q ** (J + 1)
    M = 2 * N * D * m
    ring = CyclotomicRing(M)
    ring.zpow = lru_cache(None)(ring.zpow)
    ring.cosine2 = lru_cache(None)(ring.cosine2)
    cc = filter_coefficients(Q, J)
    # C(1)=0 cancels the common rational scalar 2^{-S} exactly.
    assert sum(cc) == 0
    U = ring.one
    for j, c in enumerate(cc):
        mm = Q ** j * m
        alpha_without_scalar = ring.one
        for a, q in zip(aa, qq):
            if q == 0:
                continue
            value = ring.one
            for k in range(1, mm + 1):
                exponent = (D * m // mm) * a * (2 * k - 1)
                chord = padd([F(2)], ring.cosine2(exponent), -1)
                value = ring.mul(value, chord)
            alpha_without_scalar = ring.mul(alpha_without_scalar, ring.power(value, a * q))
        U = ring.mul(U, ring.power(alpha_without_scalar, c))
    assert ring.automorphism(U, M - 1) == U
    assert all(x.denominator == 1 for x in U)
    inverse_U = ring.inverse(U)
    assert all(x.denominator == 1 for x in inverse_U)
    difference = padd(U, ring.one, -1)
    assert difference != [F(0)]
    K_conductor = 2 * N * D
    relative = None
    relative_degree = None
    if m > 1 and gcd(m, K_conductor) == 1:
        # m is prime in the supplied examples. The complete cyclotomic and
        # real relative Galois groups have the same representatives.
        labels = [1 + K_conductor * j for j in range(m)
                  if gcd(1 + K_conductor * j, M) == 1]
        relative = ring.one
        for b in labels:
            relative = ring.mul(relative, ring.automorphism(difference, b))
        relative_degree = len(labels)
        assert all(x.denominator == 1 for x in relative)
        assert all(ring.automorphism(relative, b) == relative for b in labels)
    # Multiplying all real conjugates avoids taking an unverified square root
    # of the full cyclotomic resultant.
    norm_difference = ring.one
    norm_U = ring.one
    for b in range(1, M // 2):
        if gcd(b, M) == 1:
            norm_difference = ring.mul(norm_difference, ring.automorphism(difference, b))
            norm_U = ring.mul(norm_U, ring.automorphism(U, b))
    assert len(norm_difference) == 1 and norm_difference[0].denominator == 1
    assert norm_U == [F(1)]
    return {
        "N": N, "Q": Q, "J": J, "m": m, "q": qq,
        "status": "actual direction; no zero-period hypothesis",
        "conductor": M, "real_degree": ring.degree // 2,
        "filter_coefficients": cc,
        "U_integral_exact": True, "U_inverse_integral_exact": True,
        "U_minus_one_nonzero_exact": True,
        "norm_U_exact": "1", "norm_U_minus_one_exact": str(norm_difference[0]),
        "relative_base_conductor": K_conductor,
        "relative_degree": relative_degree,
        "relative_norm_computed_and_invariant": relative is not None,
        "relative_norm_polynomial_in_zeta_constant_first":
            [str(x) for x in relative] if relative is not None else None,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--m", type=int, default=1)
    args = parser.parse_args()
    print(json.dumps(run_case(4, 3, 1, args.m, [1]), indent=2))
