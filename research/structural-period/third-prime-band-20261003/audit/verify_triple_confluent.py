#!/usr/bin/env python3
"""Independent exact audit of the order-three observation determinant.

Uses truncated polynomial matrix products and permutation expansion of the
determinant, not the column-subtraction proof. All computations are rational.
"""
from fractions import Fraction as F
from itertools import combinations, permutations
import argparse
import sympy as sp

ORDER = 3


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def mul(a, b):
    return tuple(sum(a[j] * b[k-j] for j in range(k+1))
                 for k in range(ORDER+1))


Z = (F(0),) * 4
ONE = (F(1), F(0), F(0), F(0))


def at_shift(coeff, j):
    """f(x+j) for f(x)=c0+c1/x+c2/x²+c3/x³ modulo x^-4."""
    c0, c1, c2, c3 = map(F, coeff)
    return c0, c1, c2-j*c1, c3-2*j*c2+j*j*c1


def matmul(a, b):
    out = [[Z for _ in range(5)] for _ in range(5)]
    for i in range(5):
        for k in range(5):
            if a[i][k] != Z:
                for j in range(5):
                    if b[k][j] != Z:
                        out[i][j] = add(out[i][j], mul(a[i][k], b[k][j]))
    return out


PERMS = [(p, (-1) ** sum(p[i] > p[j] for i in range(4)
                         for j in range(i+1, 4)))
         for p in permutations(range(4))]


def determinant(rows):
    # Row zero is (1,0,0,0,0), exactly, so use the 4x4 minor.
    out = Z
    for p, sign in PERMS:
        term = ONE
        for i in range(4):
            term = mul(term, rows[i+1][p[i]+1])
        out = add(out, tuple(sign*x for x in term))
    return out


RP, RM, LAM = F(432), -F(1, 432), -F(27, 256)
V0, D = RP+RM, RP-RM
POLY_LAM = LAM*LAM - V0*LAM - 1
MUS = (RP*RP, RM*RM, LAM*LAM)


def predicted(gaps, betas):
    rows = [[sp.Rational(MUS[0])**k, sp.Rational(MUS[1])**k,
             sp.Rational(MUS[2])**k, k*sp.Rational(MUS[2])**k,
             k*k*sp.Rational(MUS[2])**k] for k in (0, *gaps)]
    w = F(sp.det(sp.Matrix(rows)))
    vand = (betas[1]-betas[0])*(betas[2]-betas[0])*(betas[2]-betas[1])
    return -4*vand*w/(D*POLY_LAM**3)


def schur(partition, nodes):
    max_h = max(partition[i]-i+4 for i in range(5))
    hs = [F(1)] + [F(0)] * max_h
    for z in nodes:
        for k in range(1, max_h+1):
            hs[k] += z*hs[k-1]
    return F(sp.det(sp.Matrix(5, 5,
        lambda i,j: hs[partition[i]-i+j] if partition[i]-i+j >= 0 else 0)))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--max-gap', type=int, default=6)
    h = ap.parse_args().max_gap
    cases = [
        ((1, V0), (0,0,0), (0,0,0), (1,2,4), (0,0,0), (0,0,0)),
        ((1, V0), (23,-17,29), (-31,41,-47), (1,2,4), (13,-11,19), (-5,7,11)),
        ((1, V0), (F(7,11),F(-17,13),F(19,23)),
         (F(-5,7),F(13,17),F(-29,31)),
         (F(-11,13), F(17,19), F(-23,29)),
         (F(2,3), F(-3,5), F(5,7)), (F(-7,11), F(11,13), F(-13,17))),
        # Coincident betas force the third-order coefficient to vanish,
        # even when second and third source coefficients are all distinct.
        ((1, V0), (3,5,7), (11,13,17), (2,2,2), (3,5,7), (11,13,17)),
    ]
    count = 0
    for base, uc, vc, betas, gammas, deltas in cases:
        betas = tuple(map(F, betas))
        powers = [[[ONE if i==j else Z for j in range(5)] for i in range(5)]]
        for j in range(2*h):
            a = [[Z for _ in range(5)] for _ in range(5)]
            a[0][1] = ONE
            a[1][0] = at_shift((base[0], *uc), j)
            a[1][1] = at_shift((base[1], *vc), j)
            for t in range(3):
                a[1][t+2] = ONE
                a[t+2][t+2] = at_shift((LAM, LAM*betas[t],
                                             LAM*gammas[t], LAM*deltas[t]), j)
            powers.append(matmul(a, powers[-1]))
        for gaps in combinations(range(1,h+1),4):
            rows = [powers[n][0] for n in (0, *(2*k for k in gaps))]
            coeff = determinant(rows)
            want = predicted(gaps, betas)
            assert coeff == (0,0,0,want), (gaps, betas, coeff, want)
            count += 1
    s1,s2,z = MUS
    for a,b,c,d in combinations(range(1,h+1),4):
        partition = (d-4,c-3,b-2,a-1,0)
        sf = schur(partition, (s2,z,z,z,s1))
        assert sf > 0
        target_w = 2*z**3*(z-s2)**3*(s1-s2)*(s1-z)**3*sf
        recovered_w = -predicted((a,b,c,d), (F(0),F(1),F(2))) * D*POLY_LAM**3/8
        assert target_w == recovered_w
    print(f'PASS: {count} exact observation determinant identities, through x^-3')
    print('PASS: coefficients x^0, x^-1 and x^-2 all vanish')
    print('PASS: arbitrary u/v coefficients through x^-3 and rho coefficients beyond beta cancel')
    print(f'PASS: all {len(list(combinations(range(1,h+1),4)))} confluent Schur factorizations')
    print('Minimal-gap coefficient per Vandermonde(beta):', predicted((1,2,3,4), (F(0),F(1),F(2)))/2)


if __name__ == '__main__':
    main()
