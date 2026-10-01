#!/usr/bin/env python3
"""Original stdlib QA: immutable-source replay and cyclotomic clearing checks."""
from fractions import Fraction as F
from math import comb, gcd
from pathlib import Path
import hashlib
import json
import os
import subprocess
import sys

ROOT = Path('/workspace/shared')
SOURCE = ROOT / 'lobachevsky-hermite-padic'
EXPECTED_REPORT = '45fab2b04e1e7e885c60131fadc49c233202b51a8a11df02205227e772af948e'


def trim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def divide(a, b):
    a, b = list(map(F, trim(a))), list(map(F, trim(b)))
    q = [F(0)] * max(1, len(a) - len(b) + 1)
    while len(a) >= len(b) and a != [0]:
        d, c = len(a) - len(b), a[-1] / b[-1]
        q[d] = c
        for j, v in enumerate(b):
            a[j + d] -= c * v
        a = trim(a)
    return trim(q), trim(a)


Phi = {}
for n in range(1, 26):
    a = [-1] + [0] * (n - 1) + [1]
    for d in range(1, n):
        if n % d == 0:
            a, remainder = divide(a, Phi[d])
            assert remainder == [0]
    assert all(F(x).denominator == 1 for x in a)
    Phi[n] = a


class Ring:
    def __init__(self, conductor):
        self.M = conductor
        self.modulus = Phi[conductor]
        self.dimension = len(self.modulus) - 1
        self.zero = (F(0),) * self.dimension
        self.one = (F(1),) + (F(0),) * (self.dimension - 1)

    def reduce(self, a):
        remainder = divide(a, self.modulus)[1]
        return tuple(remainder + [F(0)] * (self.dimension - len(remainder)))

    def add(self, a, b):
        return tuple(x + y for x, y in zip(a, b))

    def scale(self, a, b):
        return tuple(F(b) * x for x in a)

    def multiply(self, a, b):
        out = [F(0)] * (2 * self.dimension - 1)
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                out[i + j] += x * y
        return self.reduce(out)

    def power(self, a, n):
        out = self.one
        while n:
            if n & 1:
                out = self.multiply(out, a)
            a = self.multiply(a, a)
            n //= 2
        return out


Bernoulli = [F(1)]
for n in range(1, 24):
    Bernoulli.append(-sum(F(comb(n + 1, k)) * Bernoulli[k] for k in range(n)) / (n + 1))


def bernoulli_polynomial(n, x):
    return sum(F(comb(n, j)) * Bernoulli[j] * x ** (n - j) for j in range(n + 1))


def prime_power(n):
    primes = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            primes.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        primes.append(n)
    return len(primes) == 1


report_path = SOURCE / 'PADIC_HERMITE_MOMENTS_CONTENT_AND_POLE_BOUNDARY_ZH.md'
assert hashlib.sha256(report_path.read_bytes()).hexdigest() == EXPECTED_REPORT
manifest = json.loads((SOURCE / 'PROVENANCE.json').read_text())
for item in manifest['files']:
    path = ROOT / item['path']
    raw = path.read_bytes()
    assert len(raw) == item['bytes']
    assert hashlib.sha256(raw).hexdigest() == item['sha256']
replay = subprocess.run([sys.executable, str(SOURCE / 'check_hermite_padic_exact.py')],
                        check=True, capture_output=True, text=True,
                        env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1'))
assert json.loads(replay.stdout) == json.loads((SOURCE / 'padic-exact-checks.json').read_text())

conductors = (3, 4, 5, 6, 7, 8, 9, 10, 12, 15, 16, 18, 20, 24, 25)
clearing_checks = 0
odd_moment_checks = 0
rows = []
for M in conductors:
    ring = Ring(M)
    z = ring.reduce([0, 1])
    u = ring.add(z, ring.power(z, M - 1))
    sine = [ring.zero, ring.one]
    for j in range(1, M):
        sine.append(ring.add(ring.multiply(u, sine[-1]), ring.scale(sine[-2], -1)))
    assert sine[M] == ring.zero
    for j in range(1, M):
        assert sine[M - j] == ring.scale(sine[j], -1)
    directions = [b for b in range(1, (M + 1) // 2) if gcd(b, M) == 1]
    Htilde = M if prime_power(M) else 1
    moments_at = {(n, h): bernoulli_polynomial(n, F(h, M))
                  for n in list(range(1, 20, 2)) + [2, 4, 6]
                  for h in range(M)}
    for b in directions:
        c = [sine[(b * h) % M] for h in range(M)]
        assert c[0] == ring.zero
        for e in range(10):
            value = ring.zero
            for h in range(M):
                value = ring.add(value, ring.scale(c[h], moments_at[2 * e + 1, h]))
            value = ring.scale(value, (-1) ** (e + 1) * M ** (2 * e))
            cleared = ring.scale(value, Htilde)
            assert all(x.denominator == 1 for x in cleared)
            clearing_checks += 1
        for n in (1, 3, 5):
            value = ring.zero
            for h in range(M):
                value = ring.add(value, ring.scale(c[h], moments_at[n + 1, h]))
            assert value == ring.zero
            odd_moment_checks += 1
    rows.append({'M': M, 'cyclotomic_degree': ring.dimension,
                 'primitive_upper_directions': len(directions), 'Htilde': Htilde})

# Mixed-conductor support example, with entirely rational real-field values.
c6 = (0, 1, 1, 0, -1, -1)
cos6 = (2, 1, -1, -2, -1, 1)
support_checks = 0
for r in range(1, 5):
    N = 3 ** r
    for a in range(N):
        weight = F(c6[a % 6] + c6[(N - a) % 6], 2 - cos6[N % 6])
        assert weight == F(c6[a % 6], 2)
        if a % 3 == 0:
            assert weight == 0
        support_checks += 1

assert hashlib.sha256(report_path.read_bytes()).hexdigest() == EXPECTED_REPORT
print(json.dumps({
    'status': 'passed', 'source_manifest_entries_matched': len(manifest['files']),
    'original_QA_replay_equal': True,
    'cyclotomic_primitive_direction_clearings': clearing_checks,
    'odd_moment_checks': odd_moment_checks,
    'mixed_conductor_support_ball_checks': support_checks,
    'conductors': rows,
    'scope': 'Finite supplementary QA; universal conclusions follow from the independent review proofs.',
    'not_claimed': ['rational-family positive content', 'optimal denominators',
                    'identification of a p-adic period with formal X', 'net budget'],
}, ensure_ascii=False, indent=2))
