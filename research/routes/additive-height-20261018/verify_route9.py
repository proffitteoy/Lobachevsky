#!/usr/bin/env python3
"""Exact normalization checks for the Route 9 research notes.

Only the Python standard library is used.  No numerical search for a
Lobachevsky relation is performed.  These finite checks test implementation
and normalization; the general-N arguments are proved in the notes.

Run:
    python3 verify_route9.py > verification.json
"""

from fractions import Fraction
from functools import lru_cache
from math import gcd
import json

F = Fraction
LEVELS = (3, 5, 8, 12, 15)
IDENTITY = (1, 0, 0, 1)
S = (0, -1, 1, 0)
T = (1, 1, 0, 1)


def primitive_half(n):
    return tuple(a for a in range(1, (n + 1) // 2) if gcd(a, n) == 1)


def b1_periodic(x):
    return x - F(1, 2) if x else F(0)


def b2(x):
    return x * x - x + F(1, 6)


def b3(x):
    return x * x * x - F(3, 2) * x * x + F(1, 2) * x


def matmul(g, h):
    a, b, c, d = g
    e, f, j, k = h
    return (a * e + b * j, a * f + b * k,
            c * e + d * j, c * f + d * k)


def label_action(label, g, n):
    u, v = label
    a, b, c, d = g
    return ((a * u + c * v) % n, (b * u + d * v) % n)


def polynomial_action(g, value):
    a, b, c, d = g
    x, y = value
    return (a * x + b * y, c * x + d * y)


def xi_generator(label, generator, n):
    u, v = (F(z, n) for z in label)
    if generator == S:
        return (b1_periodic(u) * b2(v) / 2,
                -b2(u) * b1_periodic(v) / 2)
    if generator == T:
        return (b3(u) / 6, b3(u) / 3)
    raise ValueError("Only S and T are generator inputs")


def xi_word(label, word, n):
    """xi_E(gh) = xi_E(g) + g xi_{E|g}(h), with left polynomial action."""
    g = IDENTITY
    total = (F(0), F(0))
    for h in word:
        term = polynomial_action(g, xi_generator(label_action(label, g, n), h, n))
        total = tuple(x + y for x, y in zip(total, term))
        g = matmul(g, h)
    return g, total


def check_generator_relations_and_denominators():
    rows = []
    for n in LEVELS:
        cleared = 24 * n ** 3
        label_count = 0
        coefficient_count = 0
        for u in range(n):
            for v in range(n):
                label = (u, v)
                assert xi_word(label, (S,) * 4, n) == (IDENTITY, (0, 0))
                assert xi_word(label, (S, S), n) == ((-1, 0, 0, -1), (0, 0))
                assert xi_word(label, (S, T) * 3, n) == xi_word(label, (S, S), n)
                for generator in (S, T):
                    for coefficient in xi_generator(label, generator, n):
                        assert (cleared * coefficient).denominator == 1
                        coefficient_count += 1
                label_count += 1
        rows.append({"N": n, "labels": label_count,
                     "cleared_generator_coefficients": coefficient_count,
                     "D": cleared, "status": "PASS"})
    return rows


def determinant(matrix):
    a = [list(row) for row in matrix]
    size = len(a)
    det = F(1)
    for col in range(size):
        pivot = next((i for i in range(col, size) if a[i][col]), None)
        if pivot is None:
            return F(0)
        if pivot != col:
            a[pivot], a[col] = a[col], a[pivot]
            det = -det
        entry = a[col][col]
        det *= entry
        for j in range(col, size):
            a[col][j] /= entry
        for i in range(col + 1, size):
            factor = a[i][col]
            for j in range(col, size):
                a[i][j] -= factor * a[col][j]
    return det


def check_cusp_matrices():
    rows = []
    for n in LEVELS:
        units = primitive_half(n)
        matrix = [[b3(F((c * a) % n, n)) for a in units] for c in units]
        det = determinant(matrix)
        assert det != 0
        rows.append({"N": n, "I_N": units, "rank": len(units),
                     "determinant_B3": str(det), "status": "PASS"})
    return rows


def divisors(n):
    return tuple(d for d in range(1, n + 1) if n % d == 0)


def mobius(n):
    sign = 1
    p = 2
    remaining = n
    while p * p <= remaining:
        if remaining % p == 0:
            remaining //= p
            sign = -sign
            if remaining % p == 0:
                return 0
        p += 1
    if remaining > 1:
        sign = -sign
    return sign


def prime_divisors(n):
    return tuple(p for p in divisors(n)
                 if p > 1 and all(p % k for k in range(2, p)))


def check_fourier_mobius_inversion():
    rows = []
    for n in LEVELS:
        units = primitive_half(n)
        q = {a: (-1) ** j * (j + 1) for j, a in enumerate(units)}
        coefficients = {
            d: -F(sum(a * a * coefficient for a, coefficient in q.items() if d % a == 0), d)
            for d in range(1, max(units) + 1)
        }
        factors = {}
        for a in units:
            recovered = -sum(mobius(a // d) * d * coefficients[d] for d in divisors(a))
            assert recovered == a * a * q[a]
            divisor_sum = sum(abs(mobius(a // d)) * d for d in divisors(a))
            product = F(a)
            for p in prime_divisors(a):
                product *= 1 + F(1, p)
            assert divisor_sum == product
            coefficient_bound = F(a * a, 4 * divisor_sum)
            assert coefficient_bound >= F(1, 4)
            factors[str(a)] = str(coefficient_bound)
        rows.append({"N": n, "coordinates": len(units),
                     "exact_bound_factor_per_coordinate": factors, "status": "PASS"})
    return rows


def trim(poly):
    poly = list(poly)
    while len(poly) > 1 and poly[-1] == 0:
        poly.pop()
    return tuple(poly)


def multiply(left, right):
    result = [0] * (len(left) + len(right) - 1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            result[i + j] += x * y
    return trim(result)


def power(poly, exponent):
    assert exponent >= 0
    result = (1,)
    while exponent:
        if exponent & 1:
            result = multiply(result, poly)
        exponent //= 2
        if exponent:
            poly = multiply(poly, poly)
    return result


def divide_exact(numerator, denominator):
    remainder = list(trim(numerator))
    denominator = trim(denominator)
    assert denominator[-1] in (-1, 1)
    quotient = [0] * max(1, len(remainder) - len(denominator) + 1)
    while len(remainder) >= len(denominator) and any(remainder):
        degree = len(remainder) - len(denominator)
        coefficient = remainder[-1] // denominator[-1]
        quotient[degree] = coefficient
        for j, x in enumerate(denominator):
            remainder[degree + j] -= coefficient * x
        remainder = list(trim(remainder))
    assert not any(remainder)
    return trim(quotient)


@lru_cache(None)
def cyclotomic(n):
    polynomial = (-1,) + (0,) * (n - 1) + (1,)
    for d in divisors(n):
        if d < n:
            polynomial = divide_exact(polynomial, cyclotomic(d))
    return polynomial


def normalized_cyclotomic(n):
    # Psi_1 = 1-X; Psi_d = Phi_d for d>1, so every constant term is 1.
    return (1, -1) if n == 1 else cyclotomic(n)


def binomial(a):
    return (1,) + (0,) * (a - 1) + (-1,)


def route9_factorization(n, q):
    exponents = {}
    raw_num, raw_den = (1,), (1,)
    for a, coefficient in q.items():
        exponent = a * coefficient
        for d in divisors(a):
            exponents[d] = exponents.get(d, 0) + exponent
        if exponent >= 0:
            raw_num = multiply(raw_num, power(binomial(a), exponent))
        else:
            raw_den = multiply(raw_den, power(binomial(a), -exponent))
    exponents = {d: b for d, b in exponents.items() if b}
    numerator, denominator = (1,), (1,)
    for d, exponent in exponents.items():
        factor = normalized_cyclotomic(d)
        if exponent > 0:
            numerator = multiply(numerator, power(factor, exponent))
        else:
            denominator = multiply(denominator, power(factor, -exponent))
    assert multiply(numerator, raw_den) == multiply(denominator, raw_num)
    assert numerator[0] == denominator[0] == 1
    assert abs(numerator[-1]) == abs(denominator[-1]) == 1
    active = [a for a, coefficient in q.items() if coefficient]
    if active:
        largest = max(active)
        assert exponents[largest] == largest * q[largest] != 0
        assert numerator != denominator
    else:
        assert numerator == denominator == (1,)
    # Distinct Phi_d are irreducible and pairwise coprime over Q.
    return {"N": n, "q": {str(a): q[a] for a in sorted(q)},
            "cyclotomic_exponents": {str(d): exponents[d] for d in sorted(exponents)},
            "degree_A": len(numerator) - 1, "degree_B": len(denominator) - 1,
            "A_coefficients_ascending": numerator, "B_coefficients_ascending": denominator,
            "status": "PASS"}


def check_rational_function_factorizations():
    rows = []
    for n in LEVELS:
        units = primitive_half(n)
        samples = [{a: 1} for a in units]
        samples.append({a: (-1) ** j * (j + 1) for j, a in enumerate(units)})
        for q in samples:
            rows.append(route9_factorization(n, q))
    return rows


def fourier_coefficient(n, a, level):
    """Coefficient of Q^n as an exact vector in Z[Z/level Z]."""
    result = [0] * level
    for d in divisors(n):
        r = a * (n // d) % level
        result[r] -= d * d
        result[-r % level] += d * d
    return result


def check_hecke_coefficients():
    rows = []
    for level in LEVELS:
        primes = [p for p in (2, 3, 5, 7) if level % p][:2]
        count = 0
        for p in primes:
            for a in primitive_half(level):
                for n in range(1, 13):
                    lhs = fourier_coefficient(p * n, a, level)
                    b_n = fourier_coefficient(n, a, level)
                    b_p = fourier_coefficient(n, p * a, level)
                    previous = (fourier_coefficient(n // p, p * a, level)
                                if n % p == 0 else [0] * level)
                    rhs = [p * p * x + y - p * p * z
                           for x, y, z in zip(b_n, b_p, previous)]
                    assert lhs == rhs
                    count += 1
        rows.append({"N": level, "primes": primes,
                     "coefficient_identities": count, "status": "PASS"})
    return rows


def period_basis(residue, n):
    residue %= n
    assert gcd(residue, n) == 1
    if 2 * residue < n:
        return residue, 1
    return n - residue, -1


def add_formal(target, source, scale=1):
    for key, value in source.items():
        target[key] = target.get(key, 0) + scale * value
        if target[key] == 0:
            del target[key]


def formal_l(q, d, n):
    result = {}
    for a, coefficient in q.items():
        basis, sign = period_basis(d * a, n)
        result[basis] = result.get(basis, 0) + sign * coefficient
    return {a: c for a, c in result.items() if c}


def check_framing_boundary_formula():
    # Factors 2*pi^2 are removed.  Formal symbols lambda_a are never evaluated.
    rows = []
    for n in LEVELS:
        units = primitive_half(n)
        q = {a: (-1) ** j * (j + 1) for j, a in enumerate(units)}
        matrices = [IDENTITY, S, T, (1, 0, 1, 1), (1, 0, n, 1)]
        for d in range(1, n):
            if gcd(d, n) == 1:
                a = pow(d, -1, n)
                matrices.append((a, (a * d - 1) // n, n, d))
        count = 0
        for g in matrices:
            a, b, c, d = g
            assert a * d - b * c == 1
            # Direct sum of g*C(phi_(0,r)|g)-C(phi_(0,r)).
            actual_x, actual_y = {}, {}
            for r, coefficient in q.items():
                basis, sign = period_basis(r, n)
                add_formal(actual_x, {basis: sign * coefficient})
                u, v = label_action((0, r), g, n)
                if u == 0:
                    basis, sign = period_basis(v, n)
                    add_formal(actual_x, {basis: sign * coefficient}, -a)
                    add_formal(actual_y, {basis: sign * coefficient}, -c)
            expected_x, expected_y = formal_l(q, 1, n), {}
            if c % n == 0:
                rotated = formal_l(q, d, n)
                add_formal(expected_x, rotated, -a)
                add_formal(expected_y, rotated, -c)
            assert (actual_x, actual_y) == (expected_x, expected_y)
            count += 1
        rows.append({"N": n, "matrix_identities": count, "status": "PASS"})
    return rows


def main():
    result = {
        "status": "PASS",
        "arithmetic": "Python integers and fractions.Fraction only",
        "purpose": "Finite exact normalization checks, not a proof or numerical test of Milnor B",
        "levels": LEVELS,
        "generator_relations_and_denominators": check_generator_relations_and_denominators(),
        "bernoulli_cusp_matrices": check_cusp_matrices(),
        "rational_function_factorizations": check_rational_function_factorizations(),
        "fourier_mobius_inversion": check_fourier_mobius_inversion(),
        "hecke_fourier_coefficients": check_hecke_coefficients(),
        "framing_boundary_formula": check_framing_boundary_formula(),
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
