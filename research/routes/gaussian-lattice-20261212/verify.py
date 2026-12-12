"""Reproduce the rational reduction, Gaussian lattice sums and Hankel tests.

Run with Python 3.12, standard library only. JSON goes to stdout.
"""
from decimal import Decimal, localcontext
from fractions import Fraction as Q
from math import gcd, isqrt, lcm
import json


def reduction(n):
    """Eliminate nonprimitive symbols first by fraction-free row operations."""
    units = [j for j in range(1, (n + 1) // 2) if gcd(j, n) == 1]
    others = [j for j in range(1, (n + 1) // 2) if gcd(j, n) != 1]
    index = {a: i for i, a in enumerate(others + units)}
    divs = [d for d in range(1, n + 1) if n % d == 0]
    mu = {}
    for d in divs:
        mu[d] = 1 if d == 1 else -sum(mu[e] for e in mu if d % e == 0)

    def add(row, k, value):
        r = k % n
        if r and 2 * r != n:
            row[index[min(r, n - r)]] += value if 2 * r < n else -value

    pivots = {}

    def eliminate(row, stop, den=1):
        for i in range(stop):
            if not row[i]:
                continue
            if i not in pivots:
                pivots[i] = row
                return None
            p = pivots[i]
            den *= p[i]
            row = [p[i] * x - row[i] * y for x, y in zip(row, p)]
            g = gcd(den, *row)
            row, den = [x // g for x in row], den // g
        return row, den

    for d in divs[1:]:
        for a in range(n // d):
            row = [0] * len(index)
            add(row, d * a, 1)
            for j in range(d):
                add(row, a + j * (n // d), -d)
            eliminate(row, len(index))
    assert set(pivots) == set(range(len(others)))

    matrix = []
    for a in units:
        row = [0] * len(index)
        for j in range(n):
            r = a * j % n
            v = min(r, n - r)
            g = min(2 * v, n - 2 * v) * (1 if 2 * r <= n else -1)  # 4n g(aj/n)
            for d in divs:
                add(row, j * d, g * mu[d] * (n // d) ** 2)
        row, den = eliminate(row, len(others), n**4)
        matrix.append([Q(x, den) for x in row[len(others):]])
        assert eliminate(row, len(index)) is None
    assert len(pivots) == len(index)
    return matrix


def counts(limit):
    """Jacobi's r_2/4 by divisors, cross-checked on two rectangular lattices."""
    r = [0] * (limit + 1)
    for d in range(1, limit + 1, 2):
        for k in range(d, limit + 1, d):
            r[k] += 1 if d % 4 == 1 else -1
    square, rect = [0] * 1601, [0] * 1601
    for x in range(-40, 41):
        for y in range(-40, 41):
            if x*x + y*y <= 1600:
                square[x*x + y*y] += 1
            if x*x + 9*y*y <= 1600:
                rect[x*x + 9*y*y] += 1
    for n in range(1, 1601):
        assert square[n] == 4 * r[n]
        twist = 4 * rect[n] - square[n] - (3 * square[n // 9] if n % 9 == 0 else 0)
        assert twist == (0, 1, -1)[n % 3] * square[n]
    return r


def poisson(r):
    """Diagnostic only. No interval or rounding claim."""
    with localcontext() as ctx:
        ctx.prec = 90
        pi = Decimal("3.141592653589793238462643383279502884197169399375105820974944592307816406286208998628")

        def f(t):
            z = (-t).exp()
            return sum((1 if n % 12 == 1 else -2) * Decimal(r[n]) / n**2 * z**n
                       for n in range(1, len(r), 4) if r[n] and n % 12 in (1, 5))

        def h(t):
            return f(4*t) - 4*f(2*t) + 4*f(t)

        rows = []
        for t in map(Decimal, ("0.02", "0.01", "0.005")):
            lead = Decimal(1152) * 4 / pi**3 * t**3 * (-pi**2 / (72*t)).exp()
            ratio = (h(t) - h(t/2)) / lead
            rows.append({"t": str(t), "ratio": str(+ratio)[:17],
                         "abs_difference_from_1": str(abs(ratio - 1))[:17]})
        return rows


def det(rows):
    """Bareiss determinant with row pivoting, exact division checked."""
    a = [row[:] for row in rows]
    sign = prev = 1
    for k in range(len(a) - 1):
        if not a[k][k]:
            j = next((i for i in range(k+1, len(a)) if a[i][k]), None)
            if j is None:
                return 0
            a[k], a[j] = a[j], a[k]
            sign = -sign
        for i in range(k + 1, len(a)):
            for j in range(k + 1, len(a)):
                a[i][j], remainder = divmod(a[k][k]*a[i][j] - a[i][k]*a[k][j], prev)
                assert not remainder
            a[i][k] = 0
        prev = a[k][k]
    return sign * a[-1][-1]


def prime(n):
    return n >= 2 and all(n % j for j in range(2, isqrt(n) + 1))


def vp(n, p):
    assert n
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v

def filtered(r, d, k, a, b):
    """Integer group-ring numerators for the two classes 1 and 5."""
    L = k + 1
    inverse = [(0, 0)] * (k + 1)
    inverse[1] = (1, 0)
    for n in range(2, k + 1):
        x = y = 0
        for j in range(2, n + 1):
            if n % j == 0 and j % 12 in (1, 5):
                u, v = inverse[n // j]
                if j % 12 == 5:
                    u, v = v, u
                x -= r[j] * u
                y -= r[j] * v
        inverse[n] = (x, y)
    weights = [(Q(x, j*j), Q(y, j*j)) for j, (x, y) in enumerate(inverse[1:], 1)]
    weights.append((1 - sum(x for x, _ in weights), -sum(y for _, y in weights)))
    f = [Q(0)] * (2*d)
    for m, (x, y) in enumerate(weights, 1):
        for j in range(1, (2*d - 1)//m + 1, 4):
            if j % 12 in (1, 5) and r[j]:
                z = x*a+y*b if j % 12 == 1 else x*b+y*a
                f[m*j] += z * Q(r[j], j*j)
    h = [Q(0)] * (2*d)
    for n in range(1, 2*d):
        h[n] = (L*L*f[n] - (2*L*f[n//L] if n % L == 0 else 0)
                + (f[n//(L*L)] if n % (L*L) == 0 else 0)) / (k*k)
    assert h[1] == Q(L*L*a, k*k) and not any(h[2:k+1])
    return h


def defects(h, S, d, p):
    """Numbers of Smith exponents >= 1 and >= 2 on the complementary block."""
    indices = [i for i in range(d) if not 0 <= p-1-i < d]
    mod = p*p

    def residue(x):
        return x.numerator * pow(x.denominator, -1, mod) % mod

    rows = [[residue(h[i+j+1] + (S if i+j == d-1 else 0))
             for j in indices] for i in indices]
    losses = []
    for precision in (p*p, p):
        while rows:
            pos = next(((i, j) for i, row in enumerate(rows)
                        for j, x in enumerate(row) if x % p), None)
            if pos is None:
                break
            i, j = pos
            pivot = rows.pop(i)
            inv = pow(pivot.pop(j), -1, precision)
            for row in rows:
                factor = row.pop(j) * inv % precision
                if factor:
                    row[:] = [(x-factor*y) % precision for x, y in zip(row, pivot)]
        losses.append(len(rows))
        rows = [[x // p for x in row] for row in rows]
    return losses


def test_hankel(r, d, a, b):
    k = d.bit_length() - 1
    L, X = k + 1, (2*d - 1) // (k + 1)
    assert X >= max(L, isqrt(2*d - 1)) and d > X
    assert prime(d) and d % 4 == 1 and (a*b) % d
    h = filtered(r, d, k, a, b)
    S = sum(h[1:X+1])
    den = lcm(*(c.denominator for c in h))
    A = [[int(den*(h[i+j+1] + (S if i+j == d-1 else 0)))
          for j in range(d)] for i in range(d)]
    J = Q(det(A), den**d)
    assert J and vp(J.denominator, d) == 2*d
    # Small primes can occur to powers above X, up to the last index 2*d-1.
    small = 1
    for p in range(2, X+1):
        if prime(p):
            power = p
            while power*p < 2*d:
                power *= p
            small *= power
    budget = (k*lcm(*range(1, k+1))*small)**(2*d)
    if (d, a, b) == (13, 1, -2):
        assert vp(J.denominator, 5) == 28
    tight, drops, second = [], [], {}
    for p in range(X+1, 2*d):
        if not prime(p):
            continue
        c = Q(2*L*L*(a if p % 12 == 1 else b), k*k) if p % 4 == 1 else Q(0)
        assert h[p]*p*p == c
        assert not any(h[2*p::p])
        if p % 4 == 1:
            cost = 2*min(p, 2*d-p)
            budget *= p**cost
            if (a*b) % p:
                loss, loss2 = defects(h, S, d, p)
                gain = cost + vp(J.numerator, p) - vp(J.denominator, p)
                assert gain >= loss and (gain == 0) == (loss == 0)
                assert gain >= loss + loss2 and (loss2 or gain == loss)
                if gain:
                    drops.append([p, loss, gain])
                    second[p] = loss2
                else:
                    tight.append(p)
    assert budget % J.denominator == 0
    return {"d": d, "direction": [a,b], "K": k, "X": X,
            "v_d": -2*d, "sign": 1 if J > 0 else -1,
            "denominator_bits": J.denominator.bit_length(),
            "bound_bits": budget.bit_length(),
            "quotient_bits": (budget // J.denominator).bit_length(),
            "tight_primes": tight, "drops_p_nullity_gain": drops,
            "second_layer_nullity": second,
            "exact_J": str(J) if d <= 13 else None}


def main():
    if not __debug__:
        raise RuntimeError("Assertions are required. Run without -O.")
    matrices = {}
    for n in range(3, 81):
        m = reduction(n)
        if n in (5, 8, 12, 24):
            matrices[n] = [[str(x) for x in row] for row in m]
        if n == 12:
            assert m == [[Q(5,18), -Q(5,54)], [-Q(5,54), Q(5,18)]]
        l = lcm(4, n)
        u = [j for j in range(1, n) if gcd(j, n) == 1]
        v = [j for j in range(1, l) if gcd(j, l) == 1]
        assert (Q(sum((j*j + (1 if j%4 == 1 else -1)) % n == 0 for j in v), len(v))
                == Q(sum(j*j % n in (1, n-1) for j in u), 2*len(u)))
    r = counts(36000)
    cases = [test_hankel(r, d, a, b)
             for d in (5, 13, 17, 29, 37, 41, 53, 61, 73, 89, 97)
             for a, b in ((1, -2), (2, -21))]
    print(json.dumps({"full_rank_and_density_N": [3, 80], "matrices": matrices,
                      "lattice_last_n": 1600, "poisson": poisson(r), "hankel": cases},
                     indent=2))


if __name__ == "__main__":
    main()
