#!/usr/bin/env python3
"""Original stdlib exact QA for residue support and actual constant cores."""
from fractions import Fraction as F
from math import comb, gcd, factorial
import json


def trim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def add(a, b):
    return trim([(a[i] if i < len(a) else 0) +
                 (b[i] if i < len(b) else 0) for i in range(max(len(a), len(b)))])


def scale(a, c):
    return trim([c * x for x in a])


def mul(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return trim(out)


def divide(a, b):
    a, b = list(map(F, trim(a))), list(map(F, trim(b)))
    q = [F(0)] * max(1, len(a) - len(b) + 1)
    while len(a) >= len(b) and a != [0]:
        d, c = len(a) - len(b), a[-1] / b[-1]
        q[d] = c
        for j, x in enumerate(b):
            a[d + j] -= c * x
        a = trim(a)
    return trim(q), trim(a)


Phi = {}
for n in range(1, 37):
    a = [-1] + [0] * (n - 1) + [1]
    for d in range(1, n):
        if n % d == 0:
            a, rem = divide(a, Phi[d])
            assert rem == [0]
    Phi[n] = a


class Ring:
    def __init__(self, M):
        self.M, self.modulus = M, Phi[M]
        self.dim = len(self.modulus) - 1
        self.zero = (F(0),) * self.dim
        self.one = (F(1),) + (F(0),) * (self.dim - 1)
        self.z = self.red([0, 1])
        self.zpowers = [self.one]
        for i in range(1, M):
            self.zpowers.append(self.mul(self.zpowers[-1], self.z))
        self.sine = [self.zero, self.one]
        cosine = self.add(self.z, self.zpowers[-1])
        for i in range(1, M):
            self.sine.append(self.add(self.mul(cosine, self.sine[-1]),
                                      self.scale(self.sine[-2], -1)))
        self.delta = self.add(self.z, self.scale(self.zpowers[-1], -1))

    def red(self, a):
        r = divide(a, self.modulus)[1]
        return tuple(r + [F(0)] * (self.dim - len(r)))

    def add(self, a, b):
        return tuple(x + y for x, y in zip(a, b))

    def scale(self, a, c):
        return tuple(c * x for x in a)

    def mul(self, a, b):
        return self.red(mul(a, b))

    def inv(self, a):
        r0, r1, s0, s1 = self.modulus, trim(a), [0], [1]
        while r1 != [0]:
            q, r = divide(r0, r1)
            r0, r1, s0, s1 = r1, r, s1, add(s0, scale(mul(q, s1), -1))
        assert len(r0) == 1 and r0[0] != 0
        return self.red(scale(s0, 1 / r0[0]))

    def sum(self, terms):
        out = self.zero
        for x in terms:
            out = self.add(out, x)
        return out


def vp(x, p):
    x = F(x)
    if not x:
        return 10 ** 9
    n, d, out = abs(x.numerator), x.denominator, 0
    while n % p == 0:
        n //= p
        out += 1
    while d % p == 0:
        d //= p
        out -= 1
    return out


def valuation_lower(x, p):
    return min(vp(v, p) for v in x)


def ell(x, p):
    out = 0
    while x >= p:
        x //= p
        out += 1
    return out


def odd_Q(M, q):
    Q = [0] * M
    for b, value in q.items():
        assert 0 < b < M / 2 and gcd(b, M) == 1
        Q[b], Q[M - b] = value, -value
    return Q


def c_values(ring, q):
    return [ring.sum(ring.scale(ring.sine[(b * k) % ring.M], value)
                     for b, value in q.items()) for k in range(ring.M)]


def grid(M, n):
    out = [1]
    for k in range(1, n + 1):
        out = mul(out, [(M * k) ** 2, 1])
    return out


def evaluate(poly, x):
    out = F(0)
    for c in reversed(poly):
        out = out * x + c
    return out


Bernoulli = [F(1)]
for n in range(1, 40):
    Bernoulli.append(-sum(F(comb(n + 1, j)) * Bernoulli[j]
                          for j in range(n)) / (n + 1))


def bernoulli(n, x):
    return sum(comb(n, j) * Bernoulli[j] * x ** (n - j) for j in range(n + 1))


def moments(ring, M, c, count=19):
    return [ring.scale(ring.sum(ring.scale(c[b], bernoulli(2 * e + 1, F(b, M)))
                                for b in range(M)), (-1) ** (e + 1) * M ** (2 * e))
            for e in range(count)]


def harmonic(ring, M, c, J):
    out, rows = ring.zero, [ring.zero]
    for k in range(1, M * J + 1):
        out = ring.add(out, ring.scale(c[k % M], F(1, k * k)))
        if k % M == 0:
            rows.append(out)
    return rows


def actual_entry(ring, M, h, N, exponent, mom, H):
    J = N + h
    base = grid(M, N)
    numerator = [1]
    for _ in range(6):
        numerator = mul(numerator, base)
    numerator = [0] * exponent + numerator
    quotient = divide(numerator, grid(M, J))[0]
    A = ring.sum(ring.scale(mom[e], value) for e, value in enumerate(quotient))
    B = F(0)
    for k in range(1, J + 1):
        node = -(M * k) ** 2
        derivative = 1
        for l in range(1, J + 1):
            if l != k:
                derivative *= node + (M * l) ** 2
        residue = F(evaluate(numerator, node), derivative)
        B += residue
        A = ring.add(A, ring.scale(H[k], -residue))
    return A, B


counts = dict(support_classes=0, support_finite_restrictions=0,
              pole_class_fourier_equivalences=0, shell_classifications=0,
              alpha_unit_certificates=0, laurent_scalings=0,
              actual_core_remainder_bounds=0, actual_constant_bounds=0,
              selected_integral_entries=0, harmonic_decompositions=0,
              polynomial_core_decompositions=0, shell_pole_congruences=0)
support_examples = []
cases = [(6, 2, {1: 1}), (6, 3, {1: 1}),
         (10, 5, {1: 1, 3: -1}),
         (12, 2, {1: 1, 5: 1}), (12, 2, {1: 1, 5: -1}),
         (12, 3, {1: 1, 5: -1}), (12, 3, {1: 1, 5: -2}),
         (15, 3, {1: 1, 2: 1, 4: 1, 7: -1}),
         (15, 5, {1: 1, 2: 1, 4: 1, 7: -1}),
         (18, 3, {1: 1, 5: 1, 7: 1}),
         (20, 2, {1: 1, 3: -1, 7: 1, 9: -1}),
         (24, 2, {1: 1, 5: -1, 7: 1, 11: -1}),
         (36, 3, {1: 1, 5: -1, 7: 1, 11: -1, 13: 1, 17: -1}),
         (3, 2, {1: 1}), (6, 5, {1: 1})]

for M, p, q in cases:
    ring, Q = Ring(M), odd_Q(M, q)
    P, a, m = 1, 0, M
    while m % p == 0:
        P, a, m = P * p, a + 1, m // p
    assert m > 1
    units = [v for v in range(m) if gcd(v, m) == 1]
    fibers = {v: [Q[v + m * k] for k in range(P)] for v in units}
    Qprime = {v: sum(fibers[v]) for v in units}
    for v in units:
        assert Qprime[(m - v) % m] == -Qprime[v]
    delta_inv = ring.inv(ring.delta)
    c = c_values(ring, q)
    zero_pole_class = not any(Qprime.values())
    assert zero_pole_class == all(c[P * k] == ring.zero for k in range(m))
    counts['pole_class_fourier_equivalences'] += 1

    omega = {v: ring.zpowers[(P * v) % M] for v in units}
    # One deep partition with at least phi(m) points determines the restriction.
    L = 1
    while L < len(units):
        L *= p
    denominators = {v: ring.inv(ring.add(ring.one,
                                       ring.scale(ring.zpowers[(P * v * L) % M], -1)))
                    for v in units}
    zero_classes = []
    for b in range(P):
        Av = {v: ring.sum(ring.scale(ring.zpowers[((v + m * k) * b) % M], fibers[v][k])
                         for k in range(P)) for v in units}
        zero = all(value == ring.zero for value in Av.values())
        if zero:
            zero_classes.append(b)
        if b == 0:
            predicted = zero_pole_class
        else:
            s = vp(b, p)
            predicted = all(divide(fibers[v], Phi[p ** (a - s)])[1] == [0] for v in units)
        assert zero == predicted
        counts['shell_classifications'] += 1
        weights = []
        for x in range(L):
            weight = ring.mul(delta_inv, ring.sum(
                ring.mul(Av[v], ring.mul(ring.zpowers[(P * v * x) % M], denominators[v]))
                for v in units))
            weights.append(weight)
            # Compare directly with the original full-conductor ball formula.
            direct = ring.mul(delta_inv, ring.sum(
                ring.scale(ring.mul(ring.zpowers[(u * (b + P * x)) % M],
                                    ring.inv(ring.add(ring.one,
                                        ring.scale(ring.zpowers[(u * P * L) % M], -1)))), Q[u])
                for u in range(M) if Q[u]))
            assert weight == direct
            counts['support_finite_restrictions'] += 1
        assert zero == all(x == ring.zero for x in weights)
        counts['support_classes'] += 1
    support_examples.append({'M': M, 'p': p, 'q': q, 'P': P, 'm': m,
                             'zero_residue_classes': zero_classes,
                             'lower_odd_coefficients': Qprime})

    if a == 0:
        assert zero_classes == []
        continue
    if m == 2:
        assert zero_pole_class
        alpha, lower_c = ring.zero, [ring.zero] * m
    else:
        alpha = ring.mul(ring.add(ring.zpowers[P % M],
                                  ring.scale(ring.zpowers[(-P) % M], -1)), delta_inv)
        # Alpha and its inverse are integral at every place above p.
        assert valuation_lower(alpha, p) >= 0 and valuation_lower(ring.inv(alpha), p) >= 0
        counts['alpha_unit_certificates'] += 1
        lower_c = [ring.mul(c[P * k], ring.inv(alpha)) for k in range(m)]
    mom = moments(ring, M, c)
    lower_mom = moments(ring, m, lower_c)
    full_H, lower_H = harmonic(ring, M, c, 6), harmonic(ring, m, lower_c, 6)
    if M <= 12:
        R, T = a + 2, p ** (a + 2)
        denominators_at_T = {u: ring.inv(ring.add(ring.one,
                                    ring.scale(ring.zpowers[(u * T) % M], -1)))
                             for u in range(M) if Q[u]}
        weights = {x: ring.mul(delta_inv, ring.sum(
            ring.scale(ring.mul(ring.zpowers[(u * x) % M], denominators_at_T[u]), Q[u])
            for u in denominators_at_T)) for x in range(T) if x % P}
        for e in range(5):
            quadrature = ring.sum(ring.scale(value, (2 * e + 1) * (-1) ** e * x ** (2 * e))
                                  for x, value in weights.items())
            exact = ring.add(mom[e], ring.scale(ring.mul(alpha, lower_mom[e]), -P ** (2 * e)))
            assert valuation_lower(ring.add(quadrature, ring.scale(exact, -1)), p) >= R
            counts['polynomial_core_decompositions'] += 1
        Y = ring.sum(ring.scale(value, F(1, x * x)) for x, value in weights.items())
        assert valuation_lower(Y, p) >= -2 * (a - 1)
        for k in (1, 2):
            Hshell = ring.add(full_H[k], ring.scale(ring.mul(alpha, lower_H[k]), -F(1, P * P)))
            for j in (M * k, -M * k):
                quadrature = ring.sum(ring.scale(value, F(1, (x - j) ** 2))
                                      for x, value in weights.items())
                residual = ring.add(ring.add(quadrature, ring.scale(Y, -1)), Hshell)
                assert valuation_lower(residual, p) >= R - 3 * (a - 1)
                counts['shell_pole_congruences'] += 1
    for k in range(1, 7):
        nonP = ring.sum(ring.scale(c[j % M], F(1, j * j))
                        for j in range(1, M * k + 1) if j % P)
        assert full_H[k] == ring.add(nonP, ring.scale(ring.mul(alpha, lower_H[k]), F(1, P * P)))
        counts['harmonic_decompositions'] += 1

    # For each actual entry, the lower constant is computed from its own exact
    # partial fractions; E is not assumed to be small before the check.
    for N in range(3):
        for h in range(1, 5):
            J = N + h
            C = vp(factorial(2 * J), p) + 2 * ell(m * J, p)
            for d in range(4):
                for ij in range(2 * h - 1):
                    r = d + ij + 5 * N - h
                    A, B = actual_entry(ring, M, h, N, d + ij, mom, full_H)
                    low_A, low_B = actual_entry(ring, m, h, N, d + ij, lower_mom, lower_H)
                    assert B.denominator == 1
                    if r < -1:
                        assert B == 0
                    else:
                        assert (B / (M ** (2 * r + 2))).denominator == 1
                    assert B == F(P) ** (2 * r + 2) * low_B
                    counts['laurent_scalings'] += 1
                    E = ring.add(A, ring.scale(ring.mul(alpha, low_A), -(F(P) ** (2 * r))))
                    bound_E = 2 * (a - 1) * min(r, 0)
                    assert valuation_lower(E, p) >= bound_E, (M, p, q, h, N, d, ij, E, bound_E)
                    counts['actual_core_remainder_bounds'] += 1
                    bound_A = bound_E if zero_pole_class else min(2 * a * r - C, bound_E)
                    assert valuation_lower(A, p) >= bound_A
                    counts['actual_constant_bounds'] += 1
                    if (zero_pole_class and r >= 0) or (r >= 0 and 2 * a * r >= C):
                        assert valuation_lower(A, p) >= 0
                        counts['selected_integral_entries'] += 1

# Exact actual-constant examples where unsupported removal would be wrong.
obstructions = []
for M, p, q, expected in [(3, 2, {1: 1}, F(-3, 4)),
                           (6, 2, {1: 1}, F(-459, 400))]:
    ring = Ring(M)
    c = c_values(ring, q)
    A, B = actual_entry(ring, M, 1, 0, 0, moments(ring, M, c), harmonic(ring, M, c, 1))
    assert A == ring.scale(ring.one, expected) and B == 1
    obstructions.append({'M': M, 'p': p, 'A_00': str(expected), 'valuation': vp(expected, p)})

print(json.dumps({'status': 'passed', 'counts': counts,
                  'support_examples': support_examples,
                  'actual_constant_boundary_examples': obstructions,
                  'scope': 'Exact finite implementation QA; all-parameter statements are proved in the report.',
                  'not_claimed': ['real period equals a p-adic constant', 'global net budget',
                                  'necessary parameter threshold', 'impossibility of other regularizations']},
                 ensure_ascii=False, indent=2))
