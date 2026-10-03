#!/usr/bin/env python3
"""Exact finite regressions for the normalization identities (not asymptotics)."""
from fractions import Fraction as F
from math import gcd
import json


def coefficient_ideal_generator(A, B):
    # In Q every fractional ideal is g Z with g>0. Compute without the lemma.
    A, B = F(A), F(B)
    den = A.denominator * B.denominator // gcd(A.denominator, B.denominator)
    return F(gcd(abs(A.numerator * (den // A.denominator)),
                 abs(B.numerator * (den // B.denominator))), den)


def denominator_norm(b):
    return b.denominator


def numerator_norm(b):
    assert b
    return abs(b.numerator)


def rational_regression():
    values = sorted({F(n, d) for n in range(-5, 6) if n
                     for d in range(1, 5)})
    pair_cases = integral_cases = quotient_cases = 0
    for A in range(1, 9):
        for B in values:
            b = B / A
            I = coefficient_ideal_generator(A, B)
            d = denominator_norm(b)
            n = numerator_norm(b)
            assert I == F(A, d)
            cancellation = gcd(A, numerator_norm(B))
            assert I == F(cancellation, denominator_norm(B))
            assert d == F(denominator_norm(B)*A, cancellation)
            assert abs(B) / I == n
            E = abs(b) + 1  # A valid one-dimensional upper bound.
            original = d * E
            for scalar in values:
                J = coefficient_ideal_generator(scalar * A, scalar * B)
                transported = abs(scalar) * A * E
                assert J == abs(scalar) * I
                assert abs(scalar * B) / J == n
                assert transported / J == original
                is_integral_pair = (scalar * A).denominator == 1 and (scalar * B).denominator == 1
                assert is_integral_pair == (J.denominator == 1)
                if is_integral_pair:
                    assert transported / original == J
                    assert J >= 1
                    assert (transported == original) == (J == 1)
                    integral_cases += 1
                pair_cases += 1

                eta = scalar
                c = eta * b
                changed = denominator_norm(c) * abs(eta) * E
                assert changed / original == F(numerator_norm(c), n)
                assert changed >= 1  # This chosen E is an actual bound.
                quotient_cases += 1
    return {"rational_pair_cases": pair_cases,
            "integral_pair_cases": integral_cases,
            "changed_quotient_cases": quotient_cases}


def local_regression():
    cases = 0
    for a in range(0, 5):  # v_P(A); examples with ramification use these same integers.
        for t in range(-6, 7):  # v_P(b)
            i = min(a, a + t)
            assert i == a - max(-t, 0)
            w = a + t  # v_P(B)
            assert i == min(a, max(w, 0)) - max(-w, 0)
            for x in range(-6, 7):  # v_P(scalar)
                j = min(x + a, x + a + t)
                assert j == x + i
                assert (x + a + t) - j == max(t, 0)
                assert (x + a) - j == max(-t, 0)
                integral_pair = x + a >= 0 and x + a + t >= 0
                assert integral_pair == (j >= 0)
                if integral_pair:
                    assert x + a - max(-t, 0) == j >= 0
                delta = max(t + x, 0) - max(t, 0)
                if t <= 0:
                    assert delta >= 0
                if delta < 0:
                    assert t > 0 and x < 0
                    assert delta >= -t
                cases += 1
    # Prime-ideal norm is p^f. Raising to f preserves every asserted sign.
    return {"local_valuation_cases": cases}


def named_examples():
    A, B = F(6), F(4)
    b, scalar = B / A, F(1, 4)
    I = coefficient_ideal_generator(A, B)
    J = coefficient_ideal_generator(scalar * A, scalar * B)
    assert I == 2 and J == F(1, 2)
    assert scalar * A == F(3, 2) and scalar * B == 1
    assert abs(scalar) * A / denominator_norm(b) == F(1, 2)
    eta = F(3, 2)
    assert eta * b == 1
    assert F(denominator_norm(eta * b), denominator_norm(b)) * abs(eta) == F(1, 2)
    assert numerator_norm(eta * b) == 1 and numerator_norm(b) == 2
    # Fractional B: the primitive scalar still exists over Q and achieves equality.
    A, B, scalar = F(6), F(4, 5), F(5, 2)
    assert coefficient_ideal_generator(A, B) == F(2, 5)
    assert coefficient_ideal_generator(scalar * A, scalar * B) == 1
    assert (scalar * A, scalar * B) == (15, 2)
    return {"named_examples": "passed",
            "nonintegral_pair_example": {"A": "6", "B": "4", "scalar": "1/4",
                "scaled_pair": ["3/2", "1"], "coefficient_ideal_norm": "1/2",
                "raw_certificate_ratio": "1/2", "ideal_certificate_ratio": "1"},
            "changed_quotient_example": {"b": "2/3", "eta": "3/2", "eta_b": "1",
                "true_denominator_certificate_ratio": "1/2"}}


if __name__ == "__main__":
    result = {"status": "PASS", "arithmetic": "exact integers and Fraction",
              "scope": "finite consistency checks only; no asymptotic inference"}
    result.update(rational_regression())
    result.update(local_regression())
    result.update(named_examples())
    print(json.dumps(result, indent=2, sort_keys=True))
