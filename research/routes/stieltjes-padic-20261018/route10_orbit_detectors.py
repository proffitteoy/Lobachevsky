"""Exact finite-field detectors for rational character blocks of cyclotomic K3.

This does not infer any archimedean period relation. It tests the first p-adic
regulator residue on rational character blocks, using GSWZ Proposition 3.2.
All arithmetic below is exact; no floating-point L-values are used.
"""
from functools import lru_cache
from itertools import product
from math import gcd, lcm
import json

from route10_jet_checks import cyclotomic_coefficients


@lru_cache(None)
def factor(n):
    out = []
    p = 2
    while p * p <= n:
        k = 0
        while n % p == 0:
            n //= p
            k += 1
        if k:
            out.append((p, k))
        p += 1
    if n > 1:
        out.append((n, 1))
    return tuple(out)


def phi(n):
    ans = n
    for p, _ in factor(n):
        ans = ans // p * (p - 1)
    return ans


def ramanujan(d, s):
    k = d // gcd(d, s)
    f = factor(k)
    if any(e > 1 for _, e in f):
        return 0
    return (-1) ** len(f) * phi(d) // phi(k)


def character_blocks(n):
    units = [a for a in range(1, n) if gcd(a, n) == 1]
    components = []
    for p, k in factor(n):
        modulus = p ** k
        if p == 2:
            if k >= 2:
                components.append((2, {a: int(a % 4 == 3) for a in units}))
            if k >= 3:
                size = 2 ** (k - 2)
                logs = {pow(5, j, modulus): j for j in range(size)}
                components.append((size, {
                    a: logs[(a if a % 4 == 1 else -a) % modulus]
                    for a in units}))
        else:
            size = phi(modulus)
            generator = next(g for g in range(2, modulus)
                             if gcd(g, modulus) == 1
                             and all(pow(g, size // ell, modulus) != 1
                                     for ell, _ in factor(size)))
            logs = {pow(generator, j, modulus): j for j in range(size)}
            components.append((size, {a: logs[a % modulus] for a in units}))
    sizes = [s for s, _ in components]
    seen = set()
    blocks = []
    for j in product(*(range(s) for s in sizes)):
        if j in seen:
            continue
        d = lcm(*(s // gcd(s, c) for s, c in zip(sizes, j)))
        orbit = {tuple((k * c) % s for s, c in zip(sizes, j))
                 for k in range(1, d + 1) if gcd(k, d) == 1}
        seen.update(orbit)
        exponents = {a: sum(c * d // s * logs[a]
                            for c, (s, logs) in zip(j, components)) % d
                     for a in units}
        if d % 2 or exponents[n - 1] != d // 2:
            continue
        direction = {a: ramanujan(d, exponents[a])
                     for a in units if 2 * a < n}
        assert any(direction.values())
        blocks.append({"character_order": d, "dimension": phi(d),
                       "parameter": j, "direction": direction})
    assert sum(b["dimension"] for b in blocks) == len(units) // 2
    return blocks


class ResidueRing:
    def __init__(self, n, p):
        assert n % p
        self.n, self.p = n, p
        self.modulus = [a % p for a in cyclotomic_coefficients(n)]
        self.degree = len(self.modulus) - 1
        self.zero = (0,) * self.degree
        self.one = (1,) + (0,) * (self.degree - 1)
        self.x = self.reduce([0, 1])
        self.powers = [self.one]
        for _ in range(1, n):
            self.powers.append(self.mul(self.powers[-1], self.x))
        assert self.mul(self.powers[-1], self.x) == self.one

    def reduce(self, coefficients):
        a = [v % self.p for v in coefficients]
        while len(a) > self.degree:
            c = a.pop()
            offset = len(a) - self.degree
            for j in range(self.degree):
                a[offset + j] = (a[offset + j] - c * self.modulus[j]) % self.p
        return tuple(a + [0] * (self.degree - len(a)))

    def add(self, a, b):
        return tuple((x + y) % self.p for x, y in zip(a, b))

    def scale(self, a, c):
        return tuple(c * x % self.p for x in a)

    def mul(self, a, b):
        c = [0] * (2 * self.degree - 1)
        for i, u in enumerate(a):
            if u:
                for j, v in enumerate(b):
                    c[i + j] = (c[i + j] + u * v) % self.p
        return self.reduce(c)

    def power(self, a, k):
        result = self.one
        while k:
            if k & 1:
                result = self.mul(result, a)
            a = self.mul(a, a)
            k //= 2
        return result

    def automorphism(self, a, exponent):
        out = self.zero
        for j, c in enumerate(a):
            if c:
                out = self.add(out, self.scale(self.powers[(j * exponent) % self.n], c))
        return out

    def base_residue(self):
        # Inverse of z-1, using z^N=1 and z != 1.
        inv = self.zero
        for j in range(self.n):
            inv = self.add(inv, self.scale(self.powers[j],
                            -(self.n - 1 - j) * pow(self.n, -1, self.p)))
        assert self.mul(self.add(self.x, self.scale(self.one, -1)), inv) == self.one
        finite_li = self.zero
        for j in range(1, self.p):
            finite_li = self.add(finite_li, self.scale(self.powers[j % self.n],
                                pow(j * j, -1, self.p)))
        return self.scale(self.mul(finite_li, self.power(inv, self.p)), 2 * self.n)


def rank(columns, p):
    if not columns:
        return 0
    a = [list(row) for row in zip(*columns)]
    row = 0
    for col in range(len(columns)):
        pivot = next((i for i in range(row, len(a)) if a[i][col]), None)
        if pivot is None:
            continue
        a[row], a[pivot] = a[pivot], a[row]
        inv = pow(a[row][col], -1, p)
        a[row] = [(v * inv) % p for v in a[row]]
        for i in range(len(a)):
            if i != row and a[i][col]:
                coefficient = a[i][col]
                a[i] = [(u - coefficient * v) % p for u, v in zip(a[i], a[row])]
        row += 1
    return row


def check(n, p):
    ring = ResidueRing(n, p)
    indices = [a for a in range(1, n) if 2 * a < n and gcd(a, n) == 1]
    base = ring.base_residue()
    columns = {a: ring.automorphism(base, a) for a in indices}
    blocks = character_blocks(n)
    for block in blocks:
        image = ring.zero
        for a, c in block["direction"].items():
            image = ring.add(image, ring.scale(columns[a], c))
        block["detected"] = any(image)
        block["residue"] = image
    return {"N": n, "p": p, "dimension": len(indices),
            "residual_rank": rank(list(columns.values()), p),
            "all_rational_blocks_detected": all(b["detected"] for b in blocks),
            "blocks": blocks}


if __name__ == "__main__":
    examples = []
    for n in range(3, 101):
        if n % 5 and phi(n) % 5:
            result = check(n, 5)
            examples.append(result)
    output = {"checked": len(examples),
              "weaker_certificate_examples": [r for r in examples
                 if r["all_rational_blocks_detected"]
                 and r["residual_rank"] < r["dimension"]],
              "undetected_examples": [r for r in examples
                 if not r["all_rational_blocks_detected"]]}
    print(json.dumps(output, ensure_ascii=False, indent=2))
