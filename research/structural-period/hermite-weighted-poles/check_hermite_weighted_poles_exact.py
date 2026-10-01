#!/usr/bin/env python3
"""Original stdlib-only algebra QA; positivity/localization is proved in the report."""
from fractions import Fraction as F
from math import comb, factorial, lcm
from itertools import permutations
import json


class K:
    def __init__(self, a=0, b=0):
        if isinstance(a, K):
            self.a, self.b = a.a, a.b
        else:
            self.a, self.b = F(a), F(b)
    def __add__(self, other):
        other = K(other)
        return K(self.a + other.a, self.b + other.b)
    __radd__ = __add__
    def __neg__(self):
        return K(-self.a, -self.b)
    def __sub__(self, other):
        return self + -K(other)
    def __rsub__(self, other):
        return K(other) + -self
    def __mul__(self, other):
        other = K(other)
        return K(self.a * other.a + 3 * self.b * other.b,
                 self.a * other.b + self.b * other.a)
    __rmul__ = __mul__
    def __truediv__(self, other):
        other = K(other)
        norm = other.a * other.a - 3 * other.b * other.b
        assert norm
        return self * K(other.a / norm, -other.b / norm)
    def __eq__(self, other):
        other = K(other)
        return self.a == other.a and self.b == other.b
    def integral(self):
        return self.a.denominator == self.b.denominator == 1
    def output(self):
        return [str(self.a), str(self.b)]


def trim(p):
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def multiply(p, q):
    out = [0] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            out[i + j] += x * y
    return trim(out)


def power(p, n):
    out = [1]
    for _ in range(n):
        out = multiply(out, p)
    return out


def divide_monic(p, q):
    assert q[-1] == 1
    p = list(p)
    out = [0] * max(1, len(p) - len(q) + 1)
    while len(p) >= len(q) and p != [0]:
        d = len(p) - len(q)
        c = p[-1]
        out[d] = c
        for i, v in enumerate(q):
            p[i + d] -= c * v
        trim(p)
    return trim(out), p


def evaluate(p, x):
    out = 0
    for c in reversed(p):
        out = out * x + c
    return out


def determinant_polynomial(matrix):
    size = len(matrix)
    answer = [K(0)] * (size + 1)
    for perm in permutations(range(size)):
        sign = (-1) ** sum(perm[i] > perm[j]
                          for i in range(size) for j in range(i + 1, size))
        prod = [K(sign)]
        for i in range(size):
            prod = multiply(prod, matrix[i][perm[i]])
        for i, c in enumerate(prod):
            answer[i] += c
    return trim(answer)


def grid_polynomial(M, J):
    out = [1]
    for k in range(1, J + 1):
        out = multiply(out, [(M * k) ** 2, 1])
    return out


def lc(n):
    return lcm(*range(1, n + 1)) if n else 1


Bernoulli = [F(1)]
for j in range(1, 40):
    Bernoulli.append(-sum(F(comb(j + 1, k)) * Bernoulli[k] for k in range(j)) / (j + 1))


def bernoulli_polynomial(n, x):
    return sum(F(comb(n, j)) * Bernoulli[j] * x ** (n - j) for j in range(n + 1))


c12 = [K(0), K(-1), K(0, 3), K(-2), K(0, 3), K(-1),
       K(0), K(1), K(0, -3), K(2), K(0, -3), K(1)]


def mu(j):
    return -K(F(12 ** j, j + 1)) * sum(
        (c12[r % 12] * bernoulli_polynomial(j + 1, F(r, 12)) for r in range(1, 13)), K(0))


def moment(e):
    return (2 * e + 1) * (-1) ** e * mu(2 * e)


def H(j):
    return sum((c12[k % 12] / (k * k) for k in range(1, j + 1)), K(0))


assert moment(0) == K(-2, 3)
assert moment(1) == K(-42, 72)
assert moment(2) == K(-3050, 5280)
# sinh(5x)-2sinh(x), divided by sinh(6x).
constant = F(5 - 2, 6)
quadratic = (F(5 ** 3 - 2, factorial(3)) - constant * F(6 ** 3, factorial(3))) / 6
assert constant == F(1, 2) and quadratic == F(5, 12)
w_pi2_coefficient = -4 * quadratic / 36
assert w_pi2_coefficient == F(-5, 108)

rank_cases = 0
derivative_checks = 0
for M in (3, 5, 12):
    for N in range(3):
        for h in range(1, 5):
            J = N + h
            DN = grid_polynomial(M, N)
            nodes = [-(M * k) ** 2 for k in range(N + 1, J + 1)]
            for d in (0, 1, 2, 5):
                B = []
                for i in range(h):
                    row = []
                    for j in range(h):
                        value = sum((F(s ** (d + i + j) * evaluate(DN, s) ** 5,
                                       __import__('math').prod(s - r for r in nodes if r != s))
                                     for s in nodes), F(0))
                        assert value.denominator == 1
                        row.append([K(value)])
                    B.append(row)
                actual = determinant_polynomial(B)[0]
                predicted = (-1) ** (h * (h - 1) // 2)
                for s in nodes:
                    predicted *= s ** d * evaluate(DN, s) ** 5
                assert actual == predicted and predicted != 0
                if N == d == 0:
                    for i in range(h):
                        for j in range(h):
                            if i + j < h - 1:
                                assert B[i][j][0] == 0
                            if i + j == h - 1:
                                assert B[i][j][0] == 1
                rank_cases += 1
            Delta = M ** (2 * J - 2) * factorial(2 * J)
            for k in range(1, J + 1):
                s = -(M * k) ** 2
                direct = __import__('math').prod(s + (M * l) ** 2 for l in range(1, J + 1) if l != k)
                formula = F((-1) ** (k - 1) * M ** (2 * J - 2) * factorial(J - k) * factorial(J + k), 2 * k * k)
                assert direct == formula and formula.denominator == 1
                assert Delta % abs(direct) == 0
                derivative_checks += 1

affine_cases = []
for h, N, d in ((1, 0, 2), (2, 0, 3), (2, 1, 2), (3, 1, 3)):
    M = 12
    J = N + h
    DN, DJ = grid_polynomial(M, N), grid_polynomial(M, J)
    rows = []
    E = max(0, d + h + 5 * N - 2)
    Delta = M ** (2 * J - 2) * factorial(2 * J)
    clearing = M * Delta * lc(M * J) ** 2  # Phi_12(1)=1.
    for i in range(h):
        row = []
        for j in range(h):
            numerator = [0] * (d + i + j) + power(DN, 6)
            quotient, remainder = divide_monic(numerator, DJ)
            assert all(isinstance(x, int) for x in quotient)
            assert quotient == [0] or len(quotient) - 1 <= E
            a = sum((coefficient * moment(e) for e, coefficient in enumerate(quotient)), K(0))
            b = F(0)
            for k in range(1, J + 1):
                s = -(M * k) ** 2
                derivative = __import__('math').prod(s + (M * l) ** 2 for l in range(1, J + 1) if l != k)
                residue = F(evaluate(numerator, s), derivative)
                assert (Delta * residue).denominator == 1
                if k <= N:
                    assert residue == 0
                a -= residue * H(M * k)
                b += residue
            assert b.denominator == 1
            assert (clearing * a).integral()
            row.append([a, K(b)])
        rows.append(row)
    polynomial = determinant_polynomial(rows)
    assert len(polynomial) == h + 1 and polynomial[-1] != 0
    assert all((clearing ** h * v).integral() for v in polynomial)
    affine_cases.append({'h': h, 'N': N, 'd': d, 'J': J,
                         'polynomial_degree_bound': E, 'degree_in_X': h,
                         'leading_coefficient': polynomial[-1].output(),
                         'entry_clearing': str(clearing)})

print(json.dumps({
    'status': 'passed', 'rank_cases': rank_cases, 'derivative_and_clearing_checks': derivative_checks,
    'moments_M12_q_1_minus2': [moment(e).output() for e in range(3)],
    'signed_kernel_y2_coefficient_divided_by_pi_squared': str(w_pi2_coefficient),
    'affine_hankel_cases': affine_cases,
    'scope': 'Exact finite algebra QA only. General Hermite identity and sqrt(h) localization are proved in the report and await independent review.',
    'not_claimed': ['net arithmetic budget', 'conjecture proof', 'optimal denominators',
                    'pointwise positive weight for general q', 'positivity inferred from finite examples'],
}, ensure_ascii=False, indent=2))
