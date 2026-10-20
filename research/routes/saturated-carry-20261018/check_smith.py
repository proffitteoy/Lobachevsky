"""Independent exact checks for the projection-lattice Smith theorem.

Only Python standard library.  No repository files are modified.
"""

from fractions import Fraction as F
from math import comb, gcd, lcm, log
import json


def shifted_legendre_coeff(j, k):
    return ((-1) ** (j - k) * comb(j, k) * comb(j + k, k)) if k <= j else 0


def projection_high(d, w):
    """Columns pi_d(x^d), ..., pi_d(x^(d+w-1)), by exact orthogonality."""
    out = []
    for j in range(w):
        high = [F(int(k == j)) for k in range(w)]
        coeff = [F(0) for _ in range(w)]
        for k in range(w - 1, -1, -1):
            coeff[k] = high[k] / shifted_legendre_coeff(d + k, d + k)
            for i in range(k):
                high[i] -= coeff[k] * shifted_legendre_coeff(d + k, d + i)
        out.append([
            -sum(coeff[k] * shifted_legendre_coeff(d + k, i) for k in range(w))
            for i in range(d)
        ])
    return out


def matmul(a, b):
    bt = list(zip(*b))
    return [[sum(x * y for x, y in zip(row, col)) for col in bt] for row in a]


def projected_power(d, a, high):
    """Matrix of pi_d multiplication by x^a in monomial coordinates."""
    cols = []
    for j in range(d):
        k = j + a
        cols.append([F(int(i == k)) for i in range(d)] if k < d else high[k - d])
    return [list(row) for row in zip(*cols)]


def actual_matrix(d, coeff):
    w = len(coeff) - 1
    high = projection_high(d, w)
    ks = [projected_power(d, a, high) for a in range(w + 1)]
    dim = d * d
    out = [[F(0) for _ in range(dim)] for _ in range(dim)]
    for a, ca in enumerate(coeff):
        if not ca:
            continue
        ka = ks[a]
        for i in range(d):
            for j in range(d):
                row = out[i * d + j]
                for k in range(d):
                    if not ka[i][k]:
                        continue
                    c = ca * ka[i][k]
                    for ell in range(d):
                        row[k * d + ell] += c * ka[j][ell]
    return out


def vp_int(x, p):
    if not x:
        return 10 ** 9
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v


def negative_smith_counts(a, p):
    """All negative exponents, by exact two-layer DVR elimination mod p^2."""
    modulus = p * p
    b = []
    for row in a:
        b_row = []
        for x in row:
            scaled = x * modulus
            assert scaled.denominator % p
            b_row.append(scaled.numerator * pow(scaled.denominator, -1, modulus) % modulus)
        b.append(b_row)
    counts = []
    size = len(b)
    at = 0
    current_mod = modulus
    for layer in range(2):
        start = at
        while at < size:
            pos = next(((i, j) for i in range(at, size) for j in range(at, size)
                        if b[i][j] % p), None)
            if pos is None:
                break
            i, j = pos
            b[at], b[i] = b[i], b[at]
            for row in b:
                row[at], row[j] = row[j], row[at]
            inv = pow(b[at][at], -1, current_mod)
            for i in range(at + 1, size):
                factor = b[i][at] * inv % current_mod
                if factor:
                    for j in range(at + 1, size):
                        b[i][j] = (b[i][j] - factor * b[at][j]) % current_mod
                b[i][at] = 0
            at += 1
        counts.append(at - start)
        if layer == 0:
            for i in range(at, size):
                for j in range(at, size):
                    assert b[i][j] % p == 0
                    b[i][j] //= p
            current_mod //= p
    return {"minus_two": counts[0], "minus_one": counts[1]}


def check_gram_identity(d, coeff, a):
    """Independently verify H A=G with direct rational moment sums."""
    h = [[F(1, (i + k + 1) * (j + ell + 1))
          for k in range(d) for ell in range(d)]
         for i in range(d) for j in range(d)]
    g = [[sum(F(ca, (i + k + t + 1) * (j + ell + t + 1))
                for t, ca in enumerate(coeff))
          for k in range(d) for ell in range(d)]
         for i in range(d) for j in range(d)]
    assert matmul(h, a) == g


def main():
    cases = [
        (5, [1, 2], [7]),
        (6, [1, 1, 1], [11]),
        (8, [3, -2, 1], [11, 13]),
        (9, [1, -3, 3, -1], [13, 17]),
        (10, [7, 0, 0, 2], [17, 19]),
        (11, [1, 2, 3], [7]),
        (11, [1, -3, 3, -1], [7]),
        (12, [2, -1, 1], [7]),
        (15, [1, 1, 1], [11]),
        (17, [1, 3, 1], [11]),
    ]
    results = []
    for d, coeff, primes in cases:
        w = len(coeff) - 1
        a = actual_matrix(d, coeff)
        if d <= 6:
            check_gram_identity(d, coeff, a)
        for p in primes:
            assert p * p > 2 * (d + w) and coeff[-1] % p
            residue = d % p
            carry = (p + 1) // 2 <= residue <= p - w
            no_carry = residue <= (p + 1) // 2 - w
            assert carry or no_carry
            high = projection_high(d, w)
            assert all((x * p).denominator % p for col in high for x in col)
            got = negative_smith_counts(a, p)
            want = ({"minus_two": w * w, "minus_one": 2 * w * (d - w)}
                    if carry else {"minus_two": 0, "minus_one": 0})
            assert got == want, (d, coeff, p, got, want)
            result = {"d": d, "W": coeff, "p": p, "d_mod_p": residue,
                      "carry": carry, **got,
                      "negative_mass": 2 * got["minus_two"] + got["minus_one"]}
            results.append(result)
            print(json.dumps(result), flush=True)
    report = {"exact_cases": results,
              "rational_gram_identities_checked": 2,
              "scope": "Finite exact verification only; all-order proof is in LOCAL_SMITH_ZH.md."}
    from pathlib import Path
    Path(__file__).with_name("smith_checks.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
