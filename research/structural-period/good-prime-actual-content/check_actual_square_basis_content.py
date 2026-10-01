#!/usr/bin/env python3
"""Original stdlib exact QA: actual A, quotient loss, and global integrality."""
from fractions import Fraction as F
from math import comb, factorial, gcd, lcm
import json


class K:
    def __init__(self, a=0, b=0):
        if isinstance(a, K):
            self.a, self.b = a.a, a.b
        else:
            self.a, self.b = F(a), F(b)

    def __add__(self, z):
        z = K(z)
        return K(self.a + z.a, self.b + z.b)
    __radd__ = __add__

    def __neg__(self):
        return K(-self.a, -self.b)

    def __sub__(self, z):
        return self + -K(z)

    def __rsub__(self, z):
        return K(z) + -self

    def __mul__(self, z):
        z = K(z)
        return K(self.a * z.a + 3 * self.b * z.b,
                 self.a * z.b + self.b * z.a)
    __rmul__ = __mul__

    def __truediv__(self, z):
        z = K(z)
        norm = z.a * z.a - 3 * z.b * z.b
        assert norm
        return self * K(z.a / norm, -z.b / norm)

    def __eq__(self, z):
        z = K(z)
        return self.a == z.a and self.b == z.b

    def integer(self):
        return self.a.denominator == self.b.denominator == 1

    def out(self):
        return [str(self.a), str(self.b)]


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


def kv(x, p):
    return min(vp(x.a, p), vp(x.b, p))


def ell(x, p):
    v = 0
    while x >= p:
        x //= p
        v += 1
    return v


def lc(n):
    out = 1
    for k in range(1, n + 1):
        out = lcm(out, k)
    return out


def trim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def mul(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return trim(out)


def quotient(a, b):
    a = list(map(F, trim(a)))
    out = [F(0)] * max(1, len(a) - len(b) + 1)
    assert b[-1] == 1
    while len(a) >= len(b) and a != [0]:
        k, c = len(a) - len(b), a[-1]
        out[k] = c
        for i, x in enumerate(b):
            a[k + i] -= c * x
        a = trim(a)
    return trim(out)


def evaluate(a, x):
    value = F(0)
    for c in reversed(a):
        value = value * x + c
    return value


def grid(M, n):
    out = [1]
    for k in range(1, n + 1):
        out = mul(out, [(M * k) ** 2, 1])
    return out


def genbinom(x, n):
    out = F(1)
    for k in range(n):
        out *= F(x - k, k + 1)
    return out


def det(a):
    a = [list(row) for row in a]
    out = K(1)
    for i in range(len(a)):
        r = next((r for r in range(i, len(a)) if a[r][i] != 0), None)
        if r is None:
            return K(0)
        if r != i:
            a[i], a[r] = a[r], a[i]
            out = -out
        pivot = a[i][i]
        out *= pivot
        for r in range(i + 1, len(a)):
            ratio = a[r][i] / pivot
            for c in range(i + 1, len(a)):
                a[r][c] -= ratio * a[i][c]
    return out


B = [F(1)]
for n in range(1, 65):
    B.append(-sum(comb(n + 1, k) * B[k] for k in range(n)) / (n + 1))


def bernoulli(n, x):
    return sum(comb(n, k) * B[k] * x ** (n - k) for k in range(n + 1))


S12 = list(map(K, [0, 1])) + [K(0, 1), K(2), K(0, 1), K(1), K(0),
                              K(-1), K(0, -1), K(-2), K(0, -1), K(-1)]
cases = {3: list(map(K, [0, 1, -1])), 4: list(map(K, [0, 1, 0, -1])),
         6: list(map(K, [0, 1, 1, 0, -1, -1])),
         12: [S12[k] - 2 * S12[(5 * k) % 12] for k in range(12)]}
primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43]
counts = dict(actual_entries=0, quotient_valuations=0, residue_tail_valuations=0,
              actual_entry_valuations=0, determinant_valuations=0,
              unimodular_determinant_equalities=0, global_integrality=0,
              binomial_lcm_divisibilities=0, exact_newton_quotient_values=0,
              square_input_integer_values=0)
examples = []

# The elementary denominator claim used in the proof.
for k in range(1, 81):
    L = lc(k)
    for s in range(k + 1):
        assert L % comb(k, s) == 0
        counts['binomial_lcm_divisibilities'] += 1

for M, c in cases.items():
    moments = [(-1) ** (e + 1) * M ** (2 * e) *
               sum((c[b] * bernoulli(2 * e + 1, F(b, M)) for b in range(M)), K())
               for e in range(27)]
    H, value = [K()], K()
    for k in range(1, M * 6 + 1):
        value += c[k % M] * F(1, k * k)
        if k % M == 0:
            H.append(value)

    def apply(numerator, J):
        Q = quotient(numerator, grid(M, J))
        poly = sum((moments[e] * x for e, x in enumerate(Q)), K())
        tail, coeff = K(), F(0)
        for k in range(1, J + 1):
            node = -(M * k) ** 2
            deriv = 1
            for l in range(1, J + 1):
                if k != l:
                    deriv *= node + (M * l) ** 2
            residue = evaluate(numerator, node) / deriv
            tail -= H[k] * residue
            coeff += residue
        return poly + tail, poly, tail, Q, coeff

    for N in range(3):
        base = [1]
        for _ in range(6):
            base = mul(base, grid(M, N))
        for h in range(1, 5):
            J = N + h
            for d in range(4):
                T = max(M * J, 2 * d + 4 * h + 12 * N - 3, 1)
                transformed = [[None] * h for _ in range(h)]
                original = [[None] * h for _ in range(h)]
                oldmom = [apply([0] * (d + ij) + base, J)[0]
                          for ij in range(2 * h - 1)]
                for i in range(h):
                    for j in range(i, h):
                        numerator = [0] * d + mul(mul(base, grid(M, i)), grid(M, j))
                        A, poly, tail, Q, coeff = apply(numerator, J)
                        transformed[i][j] = transformed[j][i] = A
                        r = d + i + j + 6 * N - J
                        D = 2 * d + 2 * i + 2 * j + 12 * N + 1
                        C = factorial(N) ** 12 * factorial(i) ** 2 * factorial(j) ** 2
                        counts['actual_entries'] += 1
                        for p in primes:
                            if M % p == 0:
                                continue
                            beta = vp(C, p)
                            poly_bound = (beta - vp(factorial(2 * J + 1), p)
                                          - ell(D, p) - ell(2 * r + 1, p)) if r >= 0 else 10 ** 8
                            assert kv(poly, p) >= poly_bound
                            counts['quotient_valuations'] += 1
                            assert kv(tail, p) >= beta - vp(factorial(2 * J), p) - 2 * ell(M * J, p)
                            counts['residue_tail_valuations'] += 1
                            assert kv(A, p) >= beta - vp(factorial(2 * J + 1), p) - 2 * ell(T, p)
                            counts['actual_entry_valuations'] += 1
                        # Independent Newton-division identity on a bounded but
                        # nontrivial selection. It includes d=0 and p=2 cases.
                        if M == 3 and N in (0, 1) and h in (1, 3) and d in (0, 2):
                            samples = [F(x) * evaluate(numerator, -(M * x) ** 2)
                                       for x in range(-J, -J + D + 1)]
                            differences = []
                            while samples:
                                differences.append(samples[0])
                                samples = [samples[k + 1] - samples[k]
                                           for k in range(len(samples) - 1)]
                            s = 2 * J + 1
                            for x in range(-3, 5):
                                expected = (-1) ** J * M ** (2 * J) * evaluate(Q, -(M * x) ** 2)
                                newton = sum((differences[k] * F(factorial(k - s), factorial(k)) *
                                              genbinom(x - J - 1, k - s)
                                              for k in range(s, D + 1)), F(0))
                                assert expected == newton
                                counts['exact_newton_quotient_values'] += 1
                                assert (evaluate(numerator, -(M * x) ** 2) / C).denominator == 1
                                counts['square_input_integer_values'] += 1
                for i in range(h):
                    for j in range(h):
                        original[i][j] = oldmom[i + j]
                determinant = det(transformed)
                assert determinant == det(original)
                counts['unimodular_determinant_equalities'] += 1
                for p in primes:
                    if M % p == 0:
                        continue
                    lower = (12 * h * vp(factorial(N), p) +
                             4 * sum(vp(factorial(i), p) for i in range(h)) -
                             h * vp(factorial(2 * J + 1), p) - 2 * h * ell(T, p))
                    assert kv(determinant, p) >= lower
                    counts['determinant_valuations'] += 1
                S = F(factorial(N) ** (12 * h) *
                      __import__('functools').reduce(lambda x, i: x * factorial(i) ** 4, range(h), 1),
                      factorial(2 * J + 1) ** h * lc(T) ** (2 * h))
                Sgood, clearing = S, 1
                r0 = d + 5 * N - h
                for p in (2, 3):
                    if M % p:
                        continue
                    Sgood /= F(p) ** vp(S, p)
                    a, m = 0, M
                    while m % p == 0:
                        a, m = a + 1, m // p
                    if m == 1:
                        beta = min(-a + (a - 1) * min(0, 2 * r0 + 1), -2 * a + 1)
                    elif m == 2:
                        beta = 2 * (a - 1) * min(r0, 0)
                    else:
                        CJ = vp(factorial(2 * J), p) + 2 * ell(m * J, p)
                        beta = min(2 * a * r0 - CJ, 2 * (a - 1) * min(r0, 0))
                    clearing *= p ** max(0, -h * beta)
                cleared = determinant * (clearing / Sgood)
                assert cleared.integer(), (M, N, h, d, cleared.out())
                counts['global_integrality'] += 1
                if M == 6 and N == 1 and h == 3 and d in (0, 2):
                    examples.append({'M': M, 'N': N, 'h': h, 'd': d,
                                     'actual_determinant': determinant.out(),
                                     'rational_good_content': str(Sgood),
                                     'conductor_clearing': str(clearing),
                                     'globally_integral_result': cleared.out()})

print(json.dumps({'status': 'passed', 'counts': counts, 'examples': examples,
                  'scope': 'Finite implementation QA; the proof covers all M, original integer q, and parameters.',
                  'not_claimed': ['optimal content', 'negative global budget', 'analytic capacity estimate',
                                  'all-coefficient content is necessary']}, ensure_ascii=False, indent=2))
