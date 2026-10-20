"""Exact cyclotomic orbit audit for the dyadic square-root auxiliary.

Uses only Python standard-library rational arithmetic. Selected q are actual
directions, never assumed to be zero relations. General proofs are in the note.
"""
from fractions import Fraction as F
from math import gcd
import json

from weights import filter_weights, b2


def trim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def padd(a, b, sign=1):
    out = [F(0)] * max(len(a), len(b))
    for i, x in enumerate(a):
        out[i] += x
    for i, x in enumerate(b):
        out[i] += sign * x
    return trim(out)


def pmul(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return trim(out)


def pdiv(a, b):
    a, b = trim(a), trim(b)
    assert b != [0]
    quotient = [F(0)] * max(1, len(a) - len(b) + 1)
    while a != [0] and len(a) >= len(b):
        k, c = len(a) - len(b), a[-1] / b[-1]
        quotient[k] += c
        for i, x in enumerate(b):
            a[i + k] -= c * x
        a = trim(a)
    return trim(quotient), a


_cyclotomic = {1: [F(-1), F(1)]}


def cyclotomic(n):
    if n not in _cyclotomic:
        polynomial = [F(-1)] + [F(0)] * (n - 1) + [F(1)]
        for d in range(1, n):
            if n % d == 0:
                polynomial, remainder = pdiv(polynomial, cyclotomic(d))
                assert remainder == [0]
        _cyclotomic[n] = polynomial
    return _cyclotomic[n]


class CyclotomicRing:
    def __init__(self, n):
        self.n = n
        self.modulus = cyclotomic(n)
        self.degree = len(self.modulus) - 1
        self.one = [F(1)]

    def reduce(self, a):
        return pdiv(a, self.modulus)[1]

    def zpow(self, exponent):
        exponent %= self.n
        return self.reduce([F(0)] * exponent + [F(1)])

    def mul(self, a, b):
        return self.reduce(pmul(a, b))

    def add(self, a, b, sign=1):
        return padd(a, b, sign)

    def inverse(self, a):
        r0, r1 = self.modulus, trim(a)
        t0, t1 = [F(0)], [F(1)]
        while r1 != [0]:
            quotient, remainder = pdiv(r0, r1)
            r0, r1 = r1, remainder
            t0, t1 = t1, padd(t0, pmul(quotient, t1), -1)
        assert len(r0) == 1 and r0[0]
        return self.reduce([x / r0[0] for x in t0])

    def power(self, a, exponent):
        if exponent < 0:
            a, exponent = self.inverse(a), -exponent
        out = self.one
        while exponent:
            if exponent & 1:
                out = self.mul(out, a)
            a = self.mul(a, a)
            exponent //= 2
        return out

    def automorphism(self, a, b):
        out = [F(0)]
        for i, coefficient in enumerate(a):
            if coefficient:
                out = padd(out, [coefficient * x for x in self.zpow(i * b)])
        return out

    def cosine2(self, exponent):
        return padd(self.zpow(exponent), self.zpow(-exponent))


def run_case(N, n, p, coefficients):
    aa = [a for a in range(1, N // 2) if gcd(a, N) == 1]
    assert len(aa) == len(coefficients)
    assert n >= 2 and n & (n - 1) == 0 and N % 2 == 0
    assert p > max(aa) and gcd(p, 2 * n * N) == 1 and p % (2 * n) in (1, 2 * n - 1)
    M = 2 * n * N * p
    ring = CyclotomicRing(M)
    w = filter_weights(n)
    S = sum(a * q for a, q in zip(aa, coefficients))
    cost = S * b2(N, n, w)
    epsilon = -1 if cost < 0 else 1
    sqrt2 = ring.cosine2(M // 8)
    negative_i = [-x for x in ring.zpow(M // 4)]
    shifted = []
    for r in range(1, n + 1):
        denominator = ring.mul(negative_i, padd(ring.zpow(M * r // (4 * n)), ring.zpow(-M * r // (4 * n)), -1))
        alpha = ring.one
        for a, q in zip(aa, coefficients):
            Fp = ring.inverse(denominator)
            for k in range(p):
                pair = padd(ring.cosine2(a * (r - n)), ring.cosine2(a * n * (2 * k + 1)), -1)
                Fp = ring.mul(Fp, pair)
            alpha = ring.mul(alpha, ring.power(Fp, a * q))
        shifted.append(alpha)
    C = ring.power(sqrt2, -S)
    for a, q in zip(aa, coefficients):
        P = ring.one
        for k in range(1, p + 1):
            exponent = (n // 2) * a * (2 * k - 1)
            sine = ring.mul(negative_i, padd(ring.zpow(exponent), ring.zpow(-exponent), -1))
            P = ring.mul(P, sine)
        C = ring.mul(C, ring.power(P, a * q))
    assert ring.power(C, 2) == shifted[-1]
    Y = ring.power(C, w[-1])
    Z = ring.one
    for r, (alpha, weight) in enumerate(zip(shifted, w), 1):
        Z = ring.mul(Z, ring.power(alpha, weight))
        if r < n:
            assert weight % 4 == 0
            Y = ring.mul(Y, ring.power(alpha, weight // 2))
    Y, Z = ring.power(Y, epsilon), ring.power(Z, epsilon)
    assert ring.power(Y, 2) == Z
    assert ring.automorphism(Y, M - 1) == Y
    embeddings = [b for b in range(1, M // 2) if gcd(b, M) == 1]
    orbit = {tuple(ring.automorphism(Y, b)): b for b in embeddings}
    polynomial = [ring.one]
    for conjugate in orbit:
        next_polynomial = [[F(0)] for _ in range(len(polynomial) + 1)]
        for j, coefficient in enumerate(polynomial):
            next_polynomial[j] = padd(next_polynomial[j], ring.mul(coefficient, conjugate), -1)
            next_polynomial[j + 1] = padd(next_polynomial[j + 1], coefficient)
        polynomial = next_polynomial
    assert all(len(c) == 1 and c[0].denominator == 1 for c in polynomial), polynomial
    polynomial = [int(c[0]) for c in polynomial]
    assert polynomial[-1] == 1
    norm_Y_minus_one = (-1) ** len(orbit) * sum(polynomial)
    norm_Y_plus_one = (-1) ** len(orbit) * sum(c * (-1) ** j for j, c in enumerate(polynomial))
    multiplicity = len(embeddings) // len(orbit)
    return {'N': N, 'n': n, 'p': p, 'q': coefficients,
            'status': 'actual direction; no zero-period hypothesis',
            'conductor': M, 'ambient_real_degree': len(embeddings),
            'epsilon': epsilon, 'normalized_2_valuation_Z': str(epsilon * cost),
            'weights': w, 'minimal_degree_Y': len(orbit),
            'Y_minimal_polynomial_constant_first': polynomial,
            'norm_L_Y_minus_one': str(norm_Y_minus_one ** multiplicity),
            'norm_L_Y_plus_one': str(norm_Y_plus_one ** multiplicity),
            'norm_L_Z_minus_one': str((norm_Y_minus_one * norm_Y_plus_one) ** multiplicity),
            'square_identity_exact': True}


if __name__ == '__main__':
    cases = [run_case(4, 2, 3, [1]), run_case(6, 2, 5, [1])]
    print(json.dumps({'algorithm': 'exact rational polynomial quotient ring and complete Galois orbit', 'cases': cases}, indent=2))
