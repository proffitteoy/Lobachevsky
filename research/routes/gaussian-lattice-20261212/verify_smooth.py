"""Exact rational checks for smooth.md. Run with Python 3.12 without -O."""
import json
from math import acos, cos, e, floor, isqrt, lcm, pi, sqrt

from verify import Q, counts, det, prime, vp


def reference():
    """Enclose T1/T5 by positive Euler transforms, independent of the filter."""
    terms = 240

    def alternating(step, shifts):
        row = [sum(Q(1, (step*j+s)**2) for s in shifts) for j in range(terms)]
        error = row[0] / 2**terms
        lower = Q(0)
        for i in range(terms):
            lower += row[0] / 2**(i+1)
            row = [a-b for a, b in zip(row, row[1:])]
        return lower, lower + error

    g0, g1 = alternating(2, (1,))
    k0, k1 = (x * Q(2, 3) for x in alternating(3, (1, 2)))
    scale = 10**80
    root = isqrt(3 * scale**2)
    v0 = 9 * Q(root, scale) * k0 / (16 * g1)
    v1 = 9 * Q(root+1, scale) * k1 / (16 * g0)
    assert 0 < v0 < v1 < 1
    low, high = (1+v0)/(1-v0), (1+v1)/(1-v1)
    assert low > 10 and high-low < Q(1, 10**68)
    return low, high, float(g0)


def values(r, d):
    """All six pairs of smoothed sums with a shared denominator per degree."""
    n = d // 2
    indices = [j for j in range(1, n+1, 4) if j % 12 != 9 and r[j]]
    den = lcm(*indices)**2
    data = [(j, r[j] * (den // (j*j))) for j in indices]
    start = int(pi*sqrt(d)/6)
    result = {}
    for m in range(start, start+6):
        s = [0, 0]
        for j, g in data:
            s[j % 12 == 5] += g * (d-2*j)**m * (d*d+2*m*j*d+4*(m+1)**2*j*j)
        result[m] = tuple(Q(x, den*d**(m+2)) for x in s)
    return result


def bracket(r, d, ref):
    low, high, g = ref
    ratios = {m: a/b for m, (a, b) in values(r, d).items()}
    left, right = min(ratios, key=ratios.get), max(ratios, key=ratios.get)
    assert ratios[left] < low < high < ratios[right]
    # Only this diagnostic (including the phase) uses floating point.
    z = pi*sqrt(d)/3
    t5 = 10*pi*pi*g/(81*(1+float(low)))
    deviations = []
    for m, ratio in ratios.items():
        nu = m+1
        w = sqrt((z/nu)**2 - 1)
        theta = nu*(w-acos(nu/z))-pi/4
        scale = pi*nu*(2+float(low))/(9*(d/2)*sqrt(w)*t5) * (2*nu/(e*z))**nu
        deviations.append(abs(float(ratio-low)/scale - cos(theta)))
    return {"d": d, "m_min": left, "m_max": right,
            "gap_lower": format(float(low-ratios[left]), ".8e"),
            "gap_upper": format(float(ratios[right]-high), ".8e"),
            "max_abs_normalized_deviation": format(max(deviations), ".6g")}


def parity(r, n, a, b):
    total = sum(r[j]*(a if j % 12 == 1 else b)
                for j in range(1, n+1, 4) if j % 12 != 9)
    scale = 1 if a % 2 else 2
    assert total % scale == 0
    return total // scale % 2


def matrix(r, n, a, b):
    assert parity(r, n, a, b) != parity(r, n-1, a, b)
    d = 2*n + (1 if parity(r, n, a, b) else -1)
    scale = 1 if a % 2 else 2
    sums = {m: (a*x+b*y)/scale for m, (x, y) in values(r, d).items()}
    assert all(s.numerator % 2 and s.denominator % 2 for s in sums.values())
    z = 2*d+1
    rows = []
    for m in (min(sums, key=sums.get), max(sums, key=sums.get)):
        s = sums[m]
        # Direct evaluation in the direction (a,b), before clearing denominators.
        g = [r[j]*{1: a, 5: b}.get(j % 12, 0) for j in range(2*d)]
        assert s == sum(Q(g[j], j*j*scale) * (1-Q(2*j, d))**m *
                        (1+m*Q(2*j, d)+(m+1)**2*Q(2*j, d)**2)
                        for j in range(1, d//2+1))
        zh = z**(3*m)
        h = [2*g[j]*(z-j)**(3*m) for j in range(2*d)]
        den = lcm(s.denominator, zh)
        entries = [x*(den//zh) for x in h]
        entries[d] += s.numerator*(den//s.denominator)
        jdet = Q(det([entries[i+1:i+d+1] for i in range(d)]), den**d)
        assert jdet.numerator % 2 and jdet.denominator % 2
        assert den**d % jdet.denominator == 0
        # All denominator factors of s away from z survive to the full power.
        part = s.denominator
        for p in range(3, z+1, 2):
            if z % p == 0 and prime(p):
                part //= p**vp(part, p)
        assert jdet.denominator % part**d == 0
        assert (den//part)**d % (jdet.denominator//part**d) == 0
        rows.append({"m": m, "v2": 0, "sign": 1 if jdet > 0 else -1,
                     "den_bits": jdet.denominator.bit_length(),
                     "forced_part_bits": (part**d).bit_length()})
    return {"direction": [a, b], "n": n, "d": d, "extrema": rows}


def layers(r, d, a, b):
    table = values(r, d)
    tests = zeros = 0
    for p in range(isqrt(d//2)+1, d//2+1):
        if p % 4 != 1 or d % p == 0 or not prime(p):
            continue
        k = d//(2*p)
        x, y = (a, b) if p % 12 == 1 else (b, a)
        coeff = sum(Q(r[j]*{1: x, 5: y}.get(j % 12, 0), j*j)
                    for j in range(1, k+1))
        for s1, s5 in table.values():
            diff = p*p*(a*s1+b*s5) - 2*coeff
            assert diff.denominator % p and diff.numerator % (p*p) == 0
            tests += 1
            zeros += coeff == 0
    if (d, a, b) == (137, 2, -25):
        assert zeros and all((a*x+b*y).denominator % 13 for x, y in table.values())
    return {"direction": [a, b], "d": d, "checks": tests, "zero_coefficients": zeros}


def main():
    if not __debug__:
        raise RuntimeError("Assertions require Python without -O.")
    r = counts(12801)
    ref = reference()
    cuts = [201, 401, 1601, 6401, 25601]
    cases = [(25, 1, -2), (17, 2, -21), (17, 2, -25)]
    print(json.dumps({
        "ratio_bounds_times_10_pow_60": [str(floor(ref[0]*10**60)), str(-floor(-ref[1]*10**60))],
        "euler_terms": 240,
        "brackets": [bracket(r, d, ref) for d in cuts],
        "layers": [layers(r, d, a, b) for d in (137, 1601, 6401)
                   for _, a, b in cases],
        "matrices": [matrix(r, n, a, b) for n, a, b in cases],
    }, indent=2))


if __name__ == "__main__":
    main()
