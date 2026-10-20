"""Exact checks for section 15; no numerical hypothesis xi = 0 is used."""

from fractions import Fraction
from math import gcd, isqrt
from pathlib import Path
import json


def primitive_half(n):
    return [a for a in range(1, (n + 1) // 2) if 2 * a < n and gcd(a, n) == 1]


def directions(size):
    out = [[1] + [0] * (size - 1)]
    if size > 1:
        out += [[0] * (size - 1) + [1]]
        out += [[(-1) ** j * (j + 1) for j in range(size)]]
    return out


def check_even(n, c, limit=240):
    ind = primitive_half(n)
    dual = [0] * n
    for a, ca in zip(ind, c):
        dual[a] = ca
        dual[-a] = -ca
    assert all(dual[a] == 0 for a in range(0, n, 2))
    a_first = min(a for a, ca in zip(ind, c) if ca)
    d0 = 1 if n % 4 == 0 else 2
    half_return = 3 * n * d0
    level = 2 * half_return
    ramification = level // 4
    assert half_return % 4 == 0 and ramification % 2 == 0
    aa = [Fraction(0) for _ in range(limit + 1)]
    for ell in range(1, limit + 1):
        vl = dual[ell % n]
        if vl:
            for m in range(1, limit // ell + 1):
                aa[ell * m] += Fraction(vl, m * m)
    bb = [(aa[j // 2] if j % 2 == 0 else 0) - 4 * aa[j]
          for j in range(limit + 1)]
    assert all(bb[j] == 0 for j in range(0, limit + 1, 2))
    # The oscillatory part of v_{3d0} - 3 v_{d0}, divided by kappa_N.
    kk = [3 * d0 * (bb[j] - (bb[j // 3] if j % 3 == 0 else 0))
          for j in range(limit + 1)]
    assert all(kk[j] == 0 for j in range(0, limit + 1, 2))
    assert all(kk[j] == 0 for j in range(a_first))
    assert kk[a_first] == -12 * d0 * dual[a_first]
    # Phi/(-i/2) = theta_3(z/2)^2, in the same u coordinate.
    theta = [0] * (limit + 1)
    theta[0] = 1
    for j in range(1, isqrt(limit // ramification) + 1):
        theta[ramification * j * j] = 2
    phi = [sum(theta[a] * theta[j - a] for a in range(j + 1))
           for j in range(limit + 1)]
    hh = [sum(phi[a] * kk[j - a] for a in range(j + 1))
          for j in range(limit + 1)]
    assert all(hh[j] == 0 for j in range(0, limit + 1, 2))
    assert hh[a_first] == kk[a_first]
    # Homogeneous correction coefficients: xi F, xi tau F, A0 tau F.
    corrections = [(Fraction(1), Fraction(-half_return, 2), -2 * d)
                   for d in (d0, 3 * d0)]
    combined = [corrections[1][j] - 3 * corrections[0][j] for j in range(3)]
    assert combined == [-2, half_return, 0]
    return {
        "N": n, "c": c, "d0": d0, "M": level, "e": ramification,
        "a_first": a_first, "checked_u_degree": limit,
        "oscillatory_leading_divided_by_kappa": str(hh[a_first]),
        "return_correction_coefficients": [str(a) for a in combined],
        "all_even_coefficients_zero": True, "status": "PASS",
    }


def signed_double(n, ind, vector):
    loc = {a: j for j, a in enumerate(ind)}
    out = [Fraction(0)] * len(ind)
    for a, value in zip(ind, vector):
        b = (2 * a) % n
        sign = 1
        if 2 * b > n:
            b = n - b
            sign = -1
        out[loc[b]] += sign * value
    return out


def add_term(table, key, value):
    table[key] = table.get(key, Fraction(0)) + value
    if table[key] == 0:
        del table[key]


def check_odd(n, c):
    ind = primitive_half(n)
    ell, residue = 1, 2 % n
    while residue != 1:
        ell += 1
        residue = (2 * residue) % n
    pvec = list(map(Fraction, c))
    accum = [Fraction(0)] * len(ind)
    for j in range(ell):
        for i, value in enumerate(pvec):
            accum[i] += value / (2 ** j)
        pvec = signed_double(n, ind, pvec)
    assert pvec == c
    factor = -1 / (1 - Fraction(1, 2 ** ell))
    v = [factor * value for value in accum]
    pv = signed_double(n, ind, v)
    assert [pv[j] / 2 - v[j] for j in range(len(v))] == c
    target = {n - 2 * a: -value for a, value in zip(ind, v)}
    assert sorted(target) == primitive_half(2 * n)
    assert any(target.values())
    clearing_factor = 2 ** ell - 1
    integer_target = {b: clearing_factor * value for b, value in target.items()}
    assert all(value.denominator == 1 for value in integer_target.values())
    # Fourier coefficients after the parity twist; the common sine factor
    # and normalization s_N/s_{2N} cancel on both sides of this check.
    direct, folded = {}, {}
    for a, value in zip(ind, v):
        add_term(direct, (n + 2 * a) % (2 * n), value)
        add_term(direct, (n - 2 * a) % (2 * n), -value)
    for b, value in target.items():
        assert gcd(b, 2 * n) == 1
        add_term(folded, b, value)
        add_term(folded, 2 * n - b, -value)
    assert direct == folded
    return {
        "N": n, "c": c, "order_of_2_mod_N": ell,
        "target_N": 2 * n,
        "target_indices": sorted(target),
        "target_coefficients": [str(target[b]) for b in sorted(target)],
        "explicit_integer_clearing_factor": clearing_factor,
        "integer_target_coefficients": [int(integer_target[b]) for b in sorted(target)],
        "exact_inverse_and_primitive_frequency_transport": True,
        "status": "PASS",
    }


even_checks = []
for n in (4, 6, 8, 10, 12, 14, 18, 20, 30):
    for c in directions(len(primitive_half(n))):
        even_checks.append(check_even(n, c))
even_checks.append(check_even(12, [1, -5]))
odd_checks = []
for n in (3, 5, 7, 9, 11, 15, 21, 25):
    for c in directions(len(primitive_half(n))):
        odd_checks.append(check_odd(n, c))
result = {
    "scope": "Exact rational finite verification of section 15 identities; "
             "no numerical assertion of a nonzero primitive relation xi=0.",
    "even_count": len(even_checks), "odd_count": len(odd_checks),
    "even_return_checks": even_checks, "odd_transport_checks": odd_checks,
    "status": "PASS",
}
output = Path(__file__).with_name("SIGNED_RETURN_CHECKS.json")
output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({k: result[k] for k in ("even_count", "odd_count", "status")}))
