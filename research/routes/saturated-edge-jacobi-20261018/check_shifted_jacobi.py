#!/usr/bin/env python3
"""Exact checks for the moving monomial Jacobi reference.

No numerical approximation is used.  The finite checks supplement, and do not
replace, the polynomial and lattice proofs in SHIFTED_JACOBI_ZH.md.
"""
from fractions import Fraction as F
from math import comb, prod
from pathlib import Path
import json


def jacobi(d, a):
    return [(-1) ** (d - j) * comb(d, j) * comb(d + a + j, d)
            for j in range(d + 1)]


def projection(m, d, a):
    if m < d:
        return [F(int(i == m)) for i in range(d)]
    den = comb(m + a + d, d)
    return [F((-1) ** (d - 1 - i) * comb(i + a + d, d)
              * comb(m, i) * comb(m - i - 1, d - i - 1), den)
            for i in range(d)]


def hilbert_inverse(d, a):
    basis = [jacobi(j, a) for j in range(d)]
    return [[sum((2 * k + a + 1)
                 * (basis[k][i] if i <= k else 0)
                 * (basis[k][j] if j <= k else 0)
                 for k in range(d))
             for j in range(d)] for i in range(d)]


def main():
    counts = dict(jacobi_orthogonality=0, inverse_entries=0,
                  projection_moments=0, column_integrality=0)
    for a in [0, 1, 2, 5, 12, 24, 60, 120]:
        for d in range(1, 10):
            pol = jacobi(d, a)
            for j in range(d):
                assert sum(F(c, a + j + k + 1)
                           for k, c in enumerate(pol)) == 0
                counts['jacobi_orthogonality'] += 1
            inv = hilbert_inverse(d, a)
            for i in range(d):
                for j in range(d):
                    assert sum(F(inv[k][j], a + i + k + 1)
                               for k in range(d)) == int(i == j)
                    counts['inverse_entries'] += 1
            for m in range(d, d + 14):
                pr = projection(m, d, a)
                for i in range(d):
                    assert sum(pr[j] / (a + i + j + 1)
                               for j in range(d)) == F(1, a + i + m + 1)
                    counts['projection_moments'] += 1
            for w in range(1, min(5, d) + 1):
                ell = comb(2 * d + a, d) * prod(
                    2 * d + a + j for j in range(1, w))
                for shift in range(w + 1):
                    for j in range(d):
                        scale = ell if j >= d - w else 1
                        for c in projection(j + shift, d, a):
                            assert (c * scale).denominator == 1
                            counts['column_integrality'] += 1
    out = dict(status='passed', arithmetic='fractions.Fraction and exact integers',
               parameters=dict(a=[0, 1, 2, 5, 12, 24, 60, 120],
                               d=list(range(1, 10)), max_tail_shift=5),
               counts=counts,
               scope='Finite verification of the all-parameter identities, not a proof of Milnor B.')
    path = Path(__file__).with_name('shifted_jacobi_checks.json')
    path.write_text(json.dumps(out, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps(out, ensure_ascii=False))


if __name__ == '__main__':
    main()
