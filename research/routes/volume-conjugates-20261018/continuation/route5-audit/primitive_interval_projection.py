"""Exact finite-character obstruction test for a proposed kappa classification.

This script tests only the finite interval projection.  It does not by itself
identify this interval with a logarithmic coefficient or prove the general
classification of actual kappa constants.
"""
from math import gcd
import json


def prime_factors(n):
    pp = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            pp.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        pp.append(n)
    return pp


def projection_test(N, a, ell, power):
    modulus = a * ell ** power
    cutoff = modulus // N
    units = [x for x in range(1, modulus) if gcd(x, modulus) == 1]
    def interval(x):
        x %= modulus
        return int(x <= cutoff or x >= modulus - cutoff)
    values = {x: interval(2 * x) - interval(x) for x in units}
    denominator = 1
    for p in prime_factors(modulus):
        smaller = modulus // p
        totals, sizes = {}, {}
        for x, value in values.items():
            residue = x % smaller
            totals[residue] = totals.get(residue, 0) + value
            sizes[residue] = sizes.get(residue, 0) + 1
        expected = p if modulus % (p * p) == 0 else p - 1
        assert all(size == expected for size in sizes.values())
        values = {x: expected * value - totals[x % smaller]
                  for x, value in values.items()}
        denominator *= expected
    assert all(values[x] == values[modulus - x] for x in units)
    nonzero = [(x, value) for x, value in values.items() if value]
    return {
        "N": N, "a": a, "ell": ell, "power": power,
        "modulus": modulus, "cutoff": cutoff,
        "unit_count": len(units), "projection_denominator": denominator,
        "primitive_even_doubling_projection_nonzero": bool(nonzero),
        "first_witness": nonzero[0] if nonzero else None,
        "squared_numerator_norm": sum(value * value for value in values.values()),
    }


if __name__ == "__main__":
    cases = [(8, 3, 17, 1), (8, 3, 17, 2), (8, 3, 257, 1),
             (8, 3, 257, 2), (12, 5, 13, 1), (12, 5, 13, 2),
             (12, 5, 577, 1), (20, 9, 41, 1), (20, 9, 41, 2),
             (4, 1, 5, 1), (4, 1, 5, 2)]
    print(json.dumps({"status": "finite interval projection only; no period relation assumed",
                      "cases": [projection_test(*case) for case in cases]}, indent=2))
