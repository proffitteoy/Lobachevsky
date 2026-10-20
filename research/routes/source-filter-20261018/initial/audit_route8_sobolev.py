"""Exact audit of the route-8 fixed-field Sobolev/Jacobi construction.

Only the Python standard library is required.  Finite checks do not establish
the asymptotic arithmetic theorem, nonvanishing, or Milnor's conjecture.
Run: python audit_route8_sobolev.py --max-n 32 --output route8_sobolev_results.json
"""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as F
from math import comb, factorial, sqrt, log


def trim(p):
    while len(p) > 1 and not p[-1]:
        p.pop()
    return p


def add(p, q):
    return trim([(p[i] if i < len(p) else F(0)) +
                 (q[i] if i < len(q) else F(0))
                 for i in range(max(len(p), len(q)))])


def scale(p, c):
    return trim([a * c for a in p])


def mul(p, q):
    r = [F(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a * b
    return trim(r)


def divmodp(p, q):
    r = p[:]
    out = [F(0)] * max(1, len(p) - len(q) + 1)
    while len(r) >= len(q) and r != [0]:
        j = len(r) - len(q)
        a = r[-1] / q[-1]
        out[j] += a
        r = add(r, scale([F(0)] * j + q, -a))
    return trim(out), trim(r)


def adjoint(p):
    r = [F(0)] * (len(p) + 2)
    for j, a in enumerate(p):
        r[j] -= j * a
        r[j + 2] += (j + 1) * a
    return trim(r)


def reduce_adjoint(p):
    r = p[:]
    out = [F(0)] * max(1, len(p) - 2)
    while len(r) >= 3:
        j = len(r) - 3
        a = r[-1] / (j + 1)
        out[j] += a
        r = add(r, scale(adjoint([F(0)] * j + [F(1)]), -a))
    return trim(out), r


def dot(a, b):
    return sum((x * y for x, y in zip(a, b)), F(0))


def transpose(a):
    return list(map(list, zip(*a)))


def mm(a, b):
    return [[dot(row, col) for col in transpose(b)] for row in a]


def mv(a, b):
    return [dot(row, b) for row in a]


def inv(a):
    n = len(a)
    z = [r[:] + [F(i == j) for j in range(n)] for i, r in enumerate(a)]
    for i in range(n):
        k = next(k for k in range(i, n) if z[k][i])
        z[i], z[k] = z[k], z[i]
        t = z[i][i]
        z[i] = [u / t for u in z[i]]
        for k in range(n):
            if k != i:
                t = z[k][i]
                z[k] = [u - t * v for u, v in zip(z[k], z[i])]
    return [r[n:] for r in z]


def moment(k):
    return F(2 ** (2 * k + 1) * factorial(k) ** 2, factorial(2 * k + 1))


def ip(p, q):
    return sum((a * moment(i) for i, a in enumerate(mul(p, q))), F(0))


def integral_product(p, q):
    return sum((a / (i + 1) for i, a in enumerate(mul(p, q))), F(0))


def jacobi(n):
    """P_n^(-1/2,0)(2*x-1), in the monomial basis."""
    out = [F(0)]
    halfbinom = F(1)
    for m in range(n + 1):
        if m:
            halfbinom *= (F(2 * n - 1, 2) - m + 1) / m
        a = halfbinom * comb(n, m)
        p = [F(0)] * m + [F(comb(n - m, j) * (-1) ** (n - m - j))
                              for j in range(n - m + 1)]
        out = add(out, scale(p, a))
    return out


def beta_direct(D, U, n):
    gs = [adjoint([F(0)] * j + D) for j in range(n)]
    H = [[ip(p, q) for q in gs] for p in gs]
    u = [ip(p, [F(1)]) for p in gs]
    coeff = mv(inv(H), u)
    return tuple(dot(coeff, [integral_product(uk, [F(0)] * j + [F(1)])
                            for j in range(n)]) for uk in U)


def constraint_and_ell(D, U, max_d):
    t = len(D) - 1
    cols, ell = [], []
    for j in range(max_d + 1):
        p, rem = reduce_adjoint([F(0)] * j + [F(1)])
        h, s = divmodp(p, D)
        rem += [F(0)] * (2 - len(rem))
        s += [F(0)] * (t - len(s))
        if not t:
            assert s == [0]
            s = []
        assert rem[0] == int(j == 0)
        expected = F(comb(j - 1, (j - 1) // 2), 4 ** ((j - 1) // 2)) if j % 2 else F(0)
        assert rem[1] == expected
        cols.append(rem + s)
        ell.append(tuple(integral_product(uk, h) for uk in U))
    return cols, ell


def audit(N, D, U, radicand, max_n):
    t = len(D) - 1
    k = t + 2
    max_d = max_n + t + 1
    cols, ell = constraint_and_ell(D, U, max_d)
    K = [[F(0)] * k for _ in range(k)]
    cross = [[F(0)] * k for _ in U]
    records = []
    for d in range(max_d + 1):
        c = jacobi(d)
        assert ip(c, c) == F(2, 4 * d + 1)
        assert c[0] == (-1) ** d
        cc = [sum((c[j] * cols[j][a] for j in range(d + 1)), F(0)) for a in range(k)]
        ee = [sum((c[j] * ell[j][a] for j in range(d + 1)), F(0)) for a in range(len(U))]
        factor = F(4 * d + 1, 2)
        for i in range(k):
            for j in range(k):
                K[i][j] += factor * cc[i] * cc[j]
        for a in range(len(U)):
            for i in range(k):
                cross[a][i] += factor * ee[a] * cc[i]
        n = d - t - 1
        if n < 1:
            continue
        z = mv(inv(K), [F(1)] + [F(0)] * (k - 1))
        beta = tuple(-dot(row, z) for row in cross)
        residual = z[0]
        lower = F(2, (d + 1) * (2 * d + 1))
        assert residual >= lower
        if n <= 4:
            assert beta_direct(D, U, n) == beta
            J = [[moment(i + j) for j in range(d + 1)] for i in range(d + 1)]
            C = transpose(cols[:d + 1])
            Ji = inv(J)
            assert mm(mm(C, Ji), transpose(C)) == K
            rc = mv(mm(Ji, transpose(C)), z)
            assert mv(C, rc) == [F(1)] + [F(0)] * (k - 1)
            assert dot(rc, mv(J, rc)) == residual
        primitive_d = 1
        from math import gcd
        for a in beta:
            primitive_d = primitive_d // gcd(primitive_d, a.denominator) * a.denominator
        value = float(beta[0]) + (sqrt(radicand) * float(beta[1]) if len(beta) > 1 else 0)
        records.append({"n": n, "d": d, "beta_coefficients": list(map(str, beta)),
                        "beta_float_diagnostic": value,
                        "residual_squared": str(residual),
                        "residual_float_diagnostic": float(residual),
                        "christoffel_lower_bound": str(lower),
                        "rational_common_denominator_log": log(primitive_d),
                        "compressed_dimension": k,
                        "exact_direct_and_compressed": n <= 4})
    return {"N": N, "q": [1, -2], "D": list(map(str, D)),
            "U_coefficients": [list(map(str, uk)) for uk in U],
            "coefficient_field": f"Q(sqrt({radicand}))", "records": records}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-n", type=int, default=32)
    parser.add_argument("--output")
    args = parser.parse_args()
    examples = [
        (8, [F(1), F(0), F(-1, 2)], [[F(-1, 2)], [F(0), F(3, 4)]], 2),
        (10, [F(1), F(-1, 2), F(-1, 4)], [[F(0), F(5, 8)], [F(-1, 2), F(3, 8)]], 5),
        (12, [F(1), F(0), F(-3, 4)], [[F(-1, 2)], [F(0), F(3, 4)]], 3),
    ]
    results = [audit(*example, args.max_n) for example in examples]
    payload = {"status": "exact finite audits passed", "max_n": args.max_n,
               "note": "No tested q is assumed to be a zero relation. Floats are diagnostics, not bounds.",
               "examples": results}
    data = json.dumps(payload, ensure_ascii=False, indent=2) + "\n"
    if args.output:
        with open(args.output, "w", encoding="utf-8") as stream:
            stream.write(data)
    for example in results:
        last = example["records"][-1]
        print(f"N={example['N']}, n={last['n']}, fixed matrix={last['compressed_dimension']}, "
              f"beta~{last['beta_float_diagnostic']:.12g}, "
              f"residual^2~{last['residual_float_diagnostic']:.4g}, exact checks PASS")


if __name__ == "__main__":
    main()
