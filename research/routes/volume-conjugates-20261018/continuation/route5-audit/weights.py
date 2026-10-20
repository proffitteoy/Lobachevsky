"""Independent exact filter weights using Python's standard library only."""
from fractions import Fraction
from math import gcd, lcm


def multiply(left, right):
    out = [Fraction(0)] * (len(left) + len(right) - 1)
    for j, a in enumerate(left):
        for k, b in enumerate(right):
            out[j + k] += a * b
    return out


def filter_weights(n):
    values = []
    for k in range(n):
        cardinal = [Fraction(1)]
        for h in range(n):
            if h != k:
                denominator = k * k - h * h
                cardinal = multiply(cardinal, [Fraction(-h * h, denominator), Fraction(n * n, denominator)])
        values.append(sum((coefficient / (2 * j + 1) for j, coefficient in enumerate(cardinal)), Fraction(0)))
    scale = lcm(*(v.denominator for v in values))
    weights = [int(v * scale) for v in reversed(values)]
    common = gcd(*weights)
    weights = [w // common for w in weights]
    assert sum(values) == 1
    assert sum(weights) > 0
    return weights


def valuation2(n):
    assert n
    n = abs(n)
    return (n & -n).bit_length() - 1


def b2(N, n, weights):
    s = valuation2(n)
    e = valuation2(N)
    u = N // 2 ** e
    return sum((w * Fraction(2) ** (valuation2(r) - s)
                * (Fraction(int(r % u == 0) + int((2 * n - r) % u == 0), 2 ** e) - 1)
                for r, w in enumerate(weights, 1)), Fraction(0))


if __name__ == '__main__':
    for n in [1, 2, 4, 8, 16, 32]:
        w = filter_weights(n)
        print({'n': n, 'W': sum(w), 'parity': [a % 2 for a in w],
               'valuations': [valuation2(a) if a else None for a in w],
               'B2': {N: str(b2(N, n, w)) for N in [4, 6, 8, 10, 12, 14, 18, 30]}})
