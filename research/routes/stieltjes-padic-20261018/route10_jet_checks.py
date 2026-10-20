"""Exact checks for the first p-denominator in cyclotomic Pochhammer jets.

This script does not approximate Lobachevsky values or p-adic regulators.
It checks identities in Q[X]/Phi_N(X) and its reduction modulo p.
The identification with p^{-2} D_p(sigma_p beta) uses GSWZ, Proposition 3.2.
"""

from fractions import Fraction as F
from functools import lru_cache
from math import gcd, comb
import json


@lru_cache(None)
def cyclotomic_coefficients(n):
    out = [-1] + [0] * (n - 1) + [1]
    for d in range(1, n):
        if n % d:
            continue
        divisor = cyclotomic_coefficients(d)
        quotient = [0] * (len(out) - len(divisor) + 1)
        remainder = out[:]
        while len(remainder) >= len(divisor):
            shift = len(remainder) - len(divisor)
            coefficient = remainder[-1]
            quotient[shift] = coefficient
            for j, v in enumerate(divisor):
                remainder[shift + j] -= coefficient * v
            while remainder and remainder[-1] == 0:
                remainder.pop()
        assert not remainder
        out = quotient
    return tuple(out)


@lru_cache(None)
def bernoulli_number(n):
    if n == 0:
        return F(1)
    return -sum(F(comb(n + 1, k)) * bernoulli_number(k) for k in range(n)) / (n + 1)


class CyclotomicRing:
    def __init__(self, n):
        coeffs = cyclotomic_coefficients(n)
        self.modulus = tuple(F(int(v)) for v in coeffs)
        self.degree = len(coeffs) - 1
        self.n = n
        self.zero = (F(0),) * self.degree
        self.one = (F(1),) + (F(0),) * (self.degree - 1)
        self.x = self.reduce((F(0), F(1)))

    def reduce(self, coeffs):
        a = list(coeffs)
        while len(a) > self.degree:
            c = a.pop()
            if c:
                offset = len(a) - self.degree
                for j in range(self.degree):
                    a[offset + j] -= c * self.modulus[j]
        return tuple(a + [F(0)] * (self.degree - len(a)))

    def add(self, a, b):
        return tuple(x + y for x, y in zip(a, b))

    def scale(self, a, c):
        return tuple(c * x for x in a)

    def mul(self, a, b):
        c = [F(0)] * (2 * self.degree - 1)
        for i, u in enumerate(a):
            for j, v in enumerate(b):
                c[i + j] += u * v
        return self.reduce(c)

    def power(self, a, k):
        result = self.one
        while k:
            if k & 1:
                result = self.mul(result, a)
            a = self.mul(a, a)
            k //= 2
        return result

    @lru_cache(None)
    def zeta(self, a):
        return self.power(self.x, a % self.n)

    @lru_cache(None)
    def inv_one_minus_zeta(self, a):
        # (1-z) sum_{j=0}^{N-1}(N-1-j)z^j = N for z^N=1, z!=1.
        out = self.zero
        for j in range(self.n):
            out = self.add(out, self.scale(self.zeta(a * j), F(self.n - 1 - j, self.n)))
        assert self.mul(self.add(self.one, self.scale(self.zeta(a), F(-1))), out) == self.one
        return out

    @lru_cache(None)
    def li_nonpositive(self, m, a):
        # Li_{-m}(z) = P_m(z)/(1-z)^{m+1}.
        poly = [0, 1]
        for order in range(m):
            derivative = [j * poly[j] for j in range(1, len(poly))]
            inside = derivative + [0]
            for j, v in enumerate(derivative):
                inside[j + 1] -= v
            for j, v in enumerate(poly):
                inside[j] += (order + 1) * v
            poly = [0] + inside
            while poly[-1] == 0:
                poly.pop()
        numerator = self.zero
        for j, c in enumerate(poly):
            numerator = self.add(numerator, self.scale(self.zeta(a * j), F(c)))
        return self.mul(numerator, self.power(self.inv_one_minus_zeta(a), m + 1))

    def residue(self, a, p):
        values = []
        for c in a:
            assert c.denominator % p, (self.n, p, c)
            values.append((c.numerator % p) * pow(c.denominator % p, -1, p) % p)
        return tuple(values)

    def integral_at(self, a, p):
        return all(c.denominator % p for c in a)


def exp_series(ring, logarithm):
    out = [ring.one]
    for n in range(1, len(logarithm)):
        total = ring.zero
        for j in range(1, n + 1):
            total = ring.add(total, ring.scale(ring.mul(logarithm[j], out[n - j]), F(j)))
        out.append(ring.scale(total, F(1, n)))
    return out


def substitute_negative_log(ring, series):
    """Substitute t=-log(1+h), checking the sign in h=w-1 coordinates."""
    degree = len(series) - 1
    power = [F(1)] + [F(0)] * degree
    out = [ring.zero] * (degree + 1)
    inner = [F(0)] + [F((-1) ** j, j) for j in range(1, degree + 1)]
    for coefficient in series:
        for j, v in enumerate(power):
            out[j] = ring.add(out[j], ring.scale(coefficient, v))
        nxt = [F(0)] * (degree + 1)
        for i, u in enumerate(power):
            if u:
                for j in range(1, degree + 1 - i):
                    nxt[i + j] += u * inner[j]
        power = nxt
    return out


def finite_regulator_residue(ring, p, direction):
    """Residue of p^{-2} D_p(sigma_p beta), from GSWZ Prop. 3.2."""
    regulator_residue = ring.zero
    for a, c in direction.items():
        for sign, exponent in ((1, a), (-1, -a)):
            finite_li = ring.zero
            for k in range(1, p):
                finite_li = ring.add(finite_li, ring.scale(ring.zeta(exponent * k), F(1, k * k)))
            inverse = ring.scale(ring.inv_one_minus_zeta(exponent % ring.n), F(-1))
            term = ring.mul(finite_li, ring.power(inverse, p))
            regulator_residue = ring.add(regulator_residue, ring.scale(term, F(ring.n * c * sign)))
    return ring.residue(regulator_residue, p)


def logarithm_series(ring, degree, direction, half_shift):
    logarithm = [ring.zero] * (degree + 1)
    for j in range(1, (degree + 1) // 2 + 1):
        factorial = 1
        for k in range(1, 2 * j + 1):
            factorial *= k
        prefactor = -bernoulli_number(2 * j) / factorial
        if half_shift:
            prefactor *= F(1, 2 ** (2 * j - 1)) - 1
        total = ring.zero
        for a, c in direction.items():
            for sign, exponent in ((1, a), (-1, -a)):
                term = ring.li_nonpositive(2 * j - 2, exponent % ring.n)
                total = ring.add(total, ring.scale(term, F(ring.n * c * sign)))
        logarithm[2 * j - 1] = ring.scale(total, prefactor)
    return logarithm


def check(n, p, direction, half_shift=False):
    ring = CyclotomicRing(n)
    degree = p - 2
    logarithm = logarithm_series(ring, degree, direction, half_shift)

    # GSWZ: r_p(beta)=sum N c_a li_{2,p}(z)/(z-1)^p,
    # which is the mod-p residue of p^{-2} D_p(sigma_p beta).
    expected = finite_regulator_residue(ring, p, direction)

    assert all(ring.integral_at(v, p) for v in logarithm[:degree])
    assert ring.residue(ring.scale(logarithm[degree], F(p)), p) == expected
    series = exp_series(ring, logarithm)
    assert all(ring.integral_at(v, p) for v in series[:degree])
    assert ring.residue(ring.scale(series[degree], F(p)), p) == expected
    h_series = substitute_negative_log(ring, series)
    assert all(ring.integral_at(v, p) for v in h_series[:degree])
    assert ring.residue(ring.scale(h_series[degree], F(p)), p) == tuple((-x) % p for x in expected)

    # Multiplication by a p-integral unit: u(h)=2+h+h^2.
    gauge_top = ring.scale(h_series[degree], F(2))
    gauge_top = ring.add(gauge_top, h_series[degree - 1])
    gauge_top = ring.add(gauge_top, h_series[degree - 2])
    assert ring.residue(ring.scale(gauge_top, F(p)), p) == tuple((-2 * x) % p for x in expected)
    return {"N": n, "p": p, "split": p % n == 1, "direction": direction,
            "half_shift": half_shift, "degree": degree,
            "nonzero_residue": any(expected), "residue": expected}


def check_higher_valuation(n, p, extra_power):
    """The base residue is nonzero, so p^k beta has regulator valuation 2+k."""
    ring = CyclotomicRing(n)
    base_residue = finite_regulator_residue(ring, p, {1: 1})
    assert any(base_residue)
    degree = (extra_power + 1) * (p - 1) - 1
    logarithm = logarithm_series(ring, degree, {1: p ** extra_power}, True)
    series = substitute_negative_log(ring, exp_series(ring, logarithm))
    assert all(ring.integral_at(v, p) for v in series[:degree])
    expected = tuple(((-1) ** (extra_power + 1) * x) % p for x in base_residue)
    assert ring.residue(ring.scale(series[degree], F(p)), p) == expected
    return {"N": n, "p": p, "regulator_valuation": extra_power + 2,
            "first_nonintegral_degree": degree, "exact_residue": expected}


if __name__ == "__main__":
    checks = []
    for n in (3, 4, 5, 7, 8, 9, 10, 12, 15):
        indices = [a for a in range(1, (n + 1) // 2) if gcd(a, n) == 1]
        directions = [{indices[0]: 1}, {a: (-1) ** j * (j + 1) for j, a in enumerate(indices)}]
        for p in (5, 7, 11, 13):
            if n % p:
                for direction in directions:
                    for half_shift in (False, True):
                        checks.append(check(n, p, direction, half_shift))
    cancellation = finite_regulator_residue(CyclotomicRing(4), 149, {1: 1})
    assert cancellation == (0, 0)
    higher_valuation = [check_higher_valuation(n, p, power)
                       for n, p in ((3, 5), (4, 5), (5, 7), (7, 5), (8, 5), (12, 7))
                       for power in (1, 2)]
    print(json.dumps({"checks": len(checks),
                      "split_checks": sum(c["split"] for c in checks),
                      "nonsplit_checks": sum(not c["split"] for c in checks),
                      "nonzero_residues": sum(c["nonzero_residue"] for c in checks),
                      "zero_residue_examples": [c for c in checks if not c["nonzero_residue"]],
                      "first_layer_cancellation": {"N": 4, "p": 149, "direction": {1: 1},
                                                   "residue_in_basis_1_i": cancellation},
                      "higher_valuation_checks": higher_valuation,
                      "status": "all exact identities passed"}, ensure_ascii=False, indent=2))
