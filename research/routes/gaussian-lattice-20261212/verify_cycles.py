"""Exact checks for cycles.md. Python 3.12, no third-party packages."""
import json
from math import ceil, factorial, gcd, isqrt, lcm, pi, sqrt

from verify import Q, counts, prime, vp
from verify_smooth import reference


def weight(d, shift):
    """Return integer coefficients of P(1-y), in powers of y, and their sum."""
    z = pi*sqrt(d)/3
    cap = ceil(2*z)
    a = int(z*z) - shift
    # Rational enclosure of pi. It must give the same floor and ceil.
    lo = Q(314159265358979323846, 10**20)
    hi = lo + Q(1, 10**20)
    assert a+shift <= lo**2*d/9 < hi**2*d/9 < a+shift+1
    assert (cap-1)**2 < 4*lo**2*d/9 < 4*hi**2*d/9 < cap**2
    assert a > 0 and a % d and prime(d) and d > 2*(cap+9)+1
    common = 4**cap * factorial(cap) * factorial(cap+8) * lcm(*range(1, cap+9))
    poly = [0]*(cap+10)
    total = 0
    for k in range(cap+1):
        v = k+8
        h, rem = divmod(common, 4**k * factorial(k) * v * factorial(v))
        assert not rem
        w = a**k * h
        total += w
        poly[v-1] += (v+v*v)*w
        poly[v] -= (v-1+2*v*v)*w
        poly[v+1] += v*v*w
    assert sum(poly) == total and sum(j*x for j, x in enumerate(poly)) == 0
    g = gcd(*poly)
    return [x//g for x in poly], total//g


def evaluate(r, d, shift, a, b, cycles=False):
    poly, total = weight(d, shift)
    degree = len(poly)-1
    den = total * d**degree
    coefs = [v*d**i for i, v in enumerate(reversed(poly))]

    def numerator(n):
        y = d-2*n
        out = 0
        for v in coefs:
            out = out*y+v
        return out

    # Keep n=1 until the end. Pick a simultaneous numerator unit for (a,b).
    x = y = 0
    parts = {}
    for n in range(2, d//2+1):
        if not r[n] or n % 12 not in (1, 5):
            continue
        k = (d+2*n-1)//(2*n)
        assert d < 2*k*n < 2*d
        outside = numerator(k*n)
        value, rem = divmod(numerator(n)-outside, n*n)
        assert not rem
        if n % 12 == 1:
            x += r[n]*value
        else:
            y += r[n]*value
        if cycles:
            for p in range(isqrt(d//2)+1, n+1):
                if n % p == 0 and prime(p):
                    g = r[n]*(a if n % 12 == 1 else b)
                    parts[p] = parts.get(p, Q(0)) + Q(g*outside, den*n*n)
                    break

    for offset in range(degree+1):
        first = numerator(1)-numerator((d+1)//2+offset)
        if (a*(x+first)+b*y) % d:
            x += first
            break
    else:
        raise AssertionError("no unit found")
    sigma = Q(a*x+b*y, den)
    assert vp(sigma.denominator, d) == degree+vp(total, d)
    assert (total*d**degree) % sigma.denominator == 0
    row = {"shift": shift, "degree": degree, "offset": offset,
           "den_bits": sigma.denominator.bit_length(),
           "minus_v_d": vp(sigma.denominator, d)}
    if cycles:
        row["local"] = check_cycles(d, total, sigma, parts)
    return row, Q(x, y)


def residue(x, mod):
    return x.numerator * pow(x.denominator, -1, mod) % mod


def det_mod(rows, mod):
    """Eliminate with unit pivots until just the last entry is left."""
    ans = 1
    for j in range(len(rows)-1):
        i = next(i for i in range(j, len(rows)) if gcd(rows[i][j], mod) == 1)
        if i != j:
            rows[j], rows[i] = rows[i], rows[j]
            ans = -ans
        pivot = rows[j][j]
        ans = ans*pivot % mod
        inv = pow(pivot, -1, mod)
        tail = rows[j][j+1:]
        for i in range(j+1, len(rows)):
            factor = rows[i][j]*inv % mod
            if factor:
                rows[i][j+1:] = [(x-factor*y) % mod
                                  for x, y in zip(rows[i][j+1:], tail)]
    return ans*rows[-1][-1] % mod


def check_cycles(d, total, sigma, parts):
    """Check the full matrix modulo a power above the predicted order."""
    scalar = sigma+sum(parts.values())
    checked = []
    for p in sorted(parts):
        if total % p == 0 or vp(scalar.denominator, p) != 2:
            continue
        gain = 3+vp(sigma.numerator, p)
        mod = p**(gain+1)
        c = residue(p*p*scalar, mod)
        rows = [[0]*d for _ in range(d)]
        for i in range(d):
            rows[i][i] = c
        for q, mass in parts.items():
            step = residue(p*p*mass, mod)
            for i in range(d):
                j = (i+d) % q
                rows[i][j] = (rows[i][j]-step) % mod
        assert all(sum(row) % mod == residue(p*p*sigma, mod) for row in rows)
        val = det_mod(rows, mod)
        assert val and vp(val, p) == gain
        checked.append([p, gain])
    return checked


def main():
    if not __debug__:
        raise RuntimeError("Assertions require Python without -O.")
    r = counts(12801)
    low, high, _ = reference()
    result = []
    for d in (157, 163, 173, 179, 401, 1601, 6421, 25523):
        assert prime(d), d
        b = -10 if d == 163 else -2
        pairs = [evaluate(r, d, j, 1, b, d < 200) for j in (0, 169)]
        pos, neg = (v for _, v in pairs)
        if d == 163:
            assert all(row["offset"] == 1 for row, _ in pairs)
        if d == 179:
            assert [53, 4] in pairs[0][0]["local"]
        if d == 173:
            assert neg > high and pos > high
        if d >= 401:
            assert neg < low < high < pos
        result.append({"d": d, "direction": [1, b], "bracket": neg < low < high < pos,
                       "positive_gap": format(float(pos-high), ".9e"),
                       "negative_gap": format(float(low-neg), ".9e"),
                       "weights": [row for row, _ in pairs]})
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
