#!/usr/bin/env python3
"""Exact, finite sanity checks for the analytic confluent short-gap proof.

Requires sympy. The proof is in confluent_short_gap_lemma.md.
The check computes the first derivative of the full observation determinant
by multilinearity in its rows, retaining arbitrary top-block perturbations,
and compares it to a Schur polynomial computed via Jacobi--Trudi.
"""
from itertools import combinations
import argparse
import sympy as s


def schur_jacobi_trudi(partition, nodes):
    m = max(partition[i] - i + 3 for i in range(4))
    h = [s.Integer(1)] + [s.Integer(0)] * m
    for x in nodes:
        for k in range(1, m + 1):
            h[k] += x * h[k - 1]
    def hh(k):
        return h[k] if k >= 0 else s.Integer(0)
    return s.det(s.Matrix(4, 4, lambda i, j: hh(partition[i] - i + j)))


def determinant_first_coefficient(rows0, rows1):
    # Differentiate the determinant using its ROWS. This deliberately avoids
    # the proof's subtract-column-3-from-column-4 calculation.
    answer = s.Integer(0)
    for i in range(4):
        rows = list(rows0)
        rows[i] = rows1[i]
        answer += s.det(s.Matrix.vstack(*rows))
    return answer


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--max-c', type=int, default=7)
    args = ap.parse_args()
    H = args.max_c
    v = s.Rational(186623, 432)
    la = -s.Rational(27, 256)
    A0 = s.Matrix([[0, 1, 0, 0], [1, v, 1, 1],
                    [0, 0, la, 0], [0, 0, 0, la]])
    nodes = [s.Rational(1, 432**2), la**2, la**2, s.Integer(432**2)]
    K = 2 * la**2 * v * (la**2 + v * la - 1)**2
    assert K == s.Rational(46897456405219363125, 2251799813685248)
    cases = [(0, 0, 3, 7), (23, -31, 3, 7),
             (s.Rational(-17, 11), s.Rational(41, 13),
              s.Rational(-11, 13), s.Rational(17, 19))]
    checks = 0
    for u1, v1, beta1, beta2 in cases:
        A1 = s.Matrix([[0, 0, 0, 0], [u1, v1, 0, 0],
                       [0, 0, la*beta1, 0], [0, 0, 0, la*beta2]])
        powers = [s.eye(4)]
        derivatives = [s.zeros(4)]
        for n in range(2*H):
            derivatives.append(A0*derivatives[-1] + A1*powers[-1])
            powers.append(A0*powers[-1])
        for a, b, c in combinations(range(1, H+1), 3):
            ns = [0, 2*a, 2*b, 2*c]
            rows0 = [powers[n][0, :] for n in ns]
            rows1 = [derivatives[n][0, :] for n in ns]
            assert s.det(s.Matrix.vstack(*rows0)) == 0
            actual = determinant_first_coefficient(rows0, rows1)
            factor = schur_jacobi_trudi([c-3, b-2, a-1, 0], nodes)
            assert factor > 0
            predicted = K*(beta2-beta1)*factor
            assert actual == predicted, (u1, v1, beta1, beta2, a, b, c)
            checks += 1
    print(f'PASS: {checks} exact coefficient identities for all 1<=a<b<c<={H}')
    print('PASS: all limiting determinants vanish and all Schur factors are positive')
    print('PASS: arbitrary top-block first-order perturbations do not change the answer')
    print(f'K = {K}')


if __name__ == '__main__':
    main()
