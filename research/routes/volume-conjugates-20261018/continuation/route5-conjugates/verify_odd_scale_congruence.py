"""Exact coefficient-ring checks for actual odd-scale auxiliaries.

All arithmetic is in (Z/ell^k Z)[X]/Phi_M, including its nilpotents.
No zero-period relation is imposed.  Sympy is used only for Phi_M and
Euclidean inversion over F_ell[X].
"""
from math import gcd
import json
from pathlib import Path
from sympy import Poly, cyclotomic_poly, invert, symbols

x = symbols("x")


class Ring:
    def __init__(self, conductor, ell, precision=2):
        self.M = conductor
        self.ell = ell
        self.precision = precision
        self.mod = ell ** precision
        p = Poly(cyclotomic_poly(conductor, x), x)
        self.phi = [int(c) for c in reversed(p.all_coeffs())]
        self.d = len(self.phi) - 1
        self.tail = [(i, c) for i, c in enumerate(self.phi[:-1]) if c]
        self._xp = {}

    def red(self, a):
        a = [c % self.mod for c in a]
        for k in range(len(a) - 1, self.d - 1, -1):
            c = a[k]
            if c:
                for i, v in self.tail:
                    pos = k - self.d + i
                    a[pos] = (a[pos] - c * v) % self.mod
        a = a[:self.d]
        while len(a) > 1 and not a[-1]:
            a.pop()
        return a or [0]

    def add(self, a, b, sign=1):
        out = [0] * max(len(a), len(b))
        for i, v in enumerate(a):
            out[i] += v
        for i, v in enumerate(b):
            out[i] += sign * v
        return self.red(out)

    def mul(self, a, b):
        out = [0] * (len(a) + len(b) - 1)
        aa = [(i, c) for i, c in enumerate(a) if c]
        bb = [(i, c) for i, c in enumerate(b) if c]
        for i, c in aa:
            for j, d in bb:
                out[i + j] += c * d
        return self.red(out)

    def xp(self, t):
        t %= self.M
        if t not in self._xp:
            self._xp[t] = self.red([0] * t + [1])
        return self._xp[t]

    def inverse(self, a):
        pa = Poly.from_list(list(reversed(a)), x, modulus=self.ell)
        pf = Poly.from_list(list(reversed(self.phi)), x, modulus=self.ell)
        inv = invert(pa, pf)
        out = self.red([int(c) % self.ell for c in reversed(inv.all_coeffs())])
        reached = 1
        while reached < self.precision:
            out = self.mul(out, self.add([2], self.mul(a, out), -1))
            reached *= 2
        assert self.mul(a, out) == [1]
        return out

    def power(self, a, n):
        if n < 0:
            a, n = self.inverse(a), -n
        out = [1]
        while n:
            if n & 1:
                out = self.mul(out, a)
            a = self.mul(a, a)
            n //= 2
        return out

    def alpha(self, N, m, direction):
        stride = self.M // (2 * N * m)
        S = sum(a * q for a, q in direction.items())
        out = [pow(2, -S, self.mod)]
        for a, q in direction.items():
            product = [1]
            for u in range(1, 2 * m, 2):
                t = stride * a * u
                chord = self.add(self.add([2], self.xp(t), -1), self.xp(-t), -1)
                product = self.mul(product, chord)
            out = self.mul(out, self.power(product, a * q))
        return out


def coefficients(ell, J):
    c = [-1, 1]
    for k in range(1, J + 1):
        q = ell ** (2 * k - 1)
        out = [0] * (len(c) + 1)
        for j, v in enumerate(c):
            out[j] -= v
            out[j + 1] += q * v
        c = out
    return c


def run(N, ell, p, J, direction):
    assert ell % N == 1 and gcd(ell, p * N) == 1
    M = 2 * N * ell ** (J + 1) * p
    ring = Ring(M, ell, precision=2)
    alphas = [ring.alpha(N, ell ** j * p, direction) for j in range(J + 2)]
    c = coefficients(ell, J)
    U = [1]
    for a, exponent in zip(alphas, c):
        U = ring.mul(U, ring.power(a, exponent))
    difference = ring.add(U, [1], -1)
    assert all(v % ell == 0 for v in difference)
    witness = next(((i, v) for i, v in enumerate(difference) if v % (ell * ell)), None)
    return {
        "N": N, "ell": ell, "p": p, "J": J, "q": direction,
        "conductor": M, "complex_degree": ring.d, "coefficients": c,
        "actual_U_minus_1_divisible_by_ell": True,
        "actual_U_minus_1_divisible_by_ell_squared": witness is None,
        "nonzero_mod_ell_squared_coefficient": witness,
        "ring": f"(Z/{ell**2}Z)[X]/Phi_{M}(X)",
        "relation_status": "No zero-period hypothesis used or asserted",
    }


if __name__ == "__main__":
    cases = [run(4, 5, 3, 1, {1: 1}), run(4, 5, 7, 1, {1: 1}),
             run(4, 5, 3, 2, {1: 1})]
    payload = {"arithmetic": "Exact modular coefficient arithmetic, not floating point", "cases": cases}
    target = Path(__file__).with_name("odd-scale-congruence-results.json")
    with target.open("x") as stream:
        json.dump(payload, stream, indent=2)
        stream.write("\n")
    print(json.dumps(payload, indent=2))
