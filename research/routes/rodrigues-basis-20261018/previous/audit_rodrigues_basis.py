"""Exact diagnostics for the actual Rodrigues approximation, including +r.

All matrices are in the power basis of the maximal real cyclotomic field.
Finite checks support the implementation, not the all-order theorem.
"""

from fractions import Fraction
from math import comb, gcd
from functools import lru_cache
import json
from pathlib import Path


def divide_monic(num, den):
    num = list(num)
    out = [0] * (len(num) - len(den) + 1)
    while len(num) >= len(den):
        k = len(num) - len(den)
        c = num[-1]
        out[k] = c
        for j, x in enumerate(den):
            num[k + j] -= c * x
        while num and num[-1] == 0:
            num.pop()
    assert not num
    return out


@lru_cache(None)
def cyclotomic(M):
    poly = [-1] + [0] * (M - 1) + [1]
    for d in range(1, M):
        if M % d == 0:
            poly = divide_monic(poly, cyclotomic(d))
    return tuple(poly)


def field_polynomial(M):
    cyclo = cyclotomic(M)
    r = (len(cyclo) - 1) // 2
    cheb = [[2], [0, 1]]
    for j in range(2, r + 1):
        nxt = [0] + cheb[-1]
        for i, x in enumerate(cheb[-2]):
            nxt[i] -= x
        cheb.append(nxt)
    poly = [cyclo[r]] + [0] * r
    for j in range(1, r + 1):
        for i, x in enumerate(cheb[j]):
            poly[i] += cyclo[r + j] * x
    assert len(poly) == r + 1 and poly[-1] == 1
    return poly


def approximation_matrix(M, m):
    P = field_polynomial(M)
    r = len(P) - 1
    h = M // 2
    coeff = P[:-1]

    def times_t(v):
        high = v[-1]
        return [
            (v[i - 1] if i else 0) - high * coeff[i]
            for i in range(r)
        ]

    zero = [0] * r
    one = [1] + [0] * (r - 1)
    u = [zero, one]
    for k in range(2, M + 1):
        a = times_t(u[-1])
        u.append([a[i] - u[-2][i] for i in range(r)])
    assert u[M] == zero
    assert all(u[k + h] == [-x for x in u[k]] for k in range(h))

    indices = [a for a in range(1, h) if gcd(a, M) == 1]
    assert len(indices) == r
    weights = [comb(3 * m, j) * comb(4 * m + j, 3 * m) for j in range(3 * m + 1)]
    A = sum(weights)
    T = 4 * h * m + r
    coeffs = [[Fraction(0) for _ in indices] for _ in range(r)]
    for k in range(1, T + 1):
        W = sum(weights[j] for j in range(3 * m + 1) if h * (m + j) + r >= k)
        for column, a in enumerate(indices):
            factor = Fraction(W, A * k * k)
            for power, val in enumerate(u[a * k % M]):
                coeffs[power][column] += factor * val
    return P, indices, A, T, coeffs


def determinant(matrix):
    matrix = [list(row) for row in matrix]
    r = len(matrix)
    det = Fraction(1)
    for k in range(r):
        pivot = next((i for i in range(k, r) if matrix[i][k]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != k:
            matrix[pivot], matrix[k] = matrix[k], matrix[pivot]
            det = -det
        p = matrix[k][k]
        det *= p
        for i in range(k + 1, r):
            a = matrix[i][k] / p
            for j in range(k + 1, r):
                matrix[i][j] -= a * matrix[k][j]
            matrix[i][k] = Fraction(0)
    return det


def main():
    configs = [(M, m) for M in (4, 6, 8, 10, 12, 18, 30) for m in (1, 2)]
    output = []
    for M, m in configs:
        P, indices, A, T, B = approximation_matrix(M, m)
        det = determinant(B)
        assert det != 0
        numerator, denominator = det.numerator, det.denominator
        entry = {
            "M": M,
            "m": m,
            "r": len(B),
            "I_M": indices,
            "field_polynomial_low_to_high": P,
            "normalization_A": A,
            "actual_cutoff_T": T,
            "matrix": [[str(x) for x in row] for row in B],
            "determinant_numerator": str(numerator),
            "determinant_denominator": str(denominator),
            "numerator_bits": abs(numerator).bit_length(),
            "denominator_bits": denominator.bit_length(),
            "determinant_nonzero": bool(det != 0),
        }
        output.append(entry)
        print(json.dumps({k: entry[k] for k in ("M", "m", "r", "actual_cutoff_T", "numerator_bits", "denominator_bits", "determinant_nonzero")}, ensure_ascii=False))
    target = Path(__file__).with_name("audit_rodrigues_basis_results.json")
    target.write_text(json.dumps({"checks": output, "all_nonzero": True}, indent=2, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
