"""Exact finite audits for notes-moving-arithmetic.md (standard library only).

Run: python audit_route8_moving.py --output route8_moving_results.json
These checks verify identities and complete integer clearers; they neither
assume a tested direction is a zero period relation nor prove a norm win.
"""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as F
from math import comb, gcd, lcm, log

from audit_route8_sobolev import (
    add, adjoint, beta_direct, constraint_and_ell, divmodp, dot, integral_product,
    inv, ip, jacobi, moment, mul, mv, reduce_adjoint, scale, trim,
)


def L(k):
    out = 1
    for j in range(1, k + 1):
        out = lcm(out, j)
    return out


def den_lcm(values):
    out = 1
    for value in values:
        out = lcm(out, value.denominator)
    return out


def pad(p, n):
    return p[:n] + [F(0)] * max(0, n - len(p))


def translate_one_minus(p):
    out = [F(0)]
    for j, a in enumerate(p):
        out = add(out, [a * comb(j, k) * (-1) ** k for k in range(j + 1)])
    return trim(out)


def series_div(p, q, n):
    out = [F(0)] * n
    for j in range(n):
        out[j] = ((p[j] if j < len(p) else F(0)) -
                  sum((q[k] * out[j-k] for k in range(1, min(j+1, len(q)))), F(0))) / q[0]
    return out


def series_mul(p, q, n):
    return pad(mul(p, q), n)


def source_coeffs(D, uk, n):
    rs = series_div(uk, D, n)
    ps = [F(0)] * n
    for j in range(n):
        ps[j] = (rs[j] + (j * ps[j-2] if j >= 2 else 0)) / (j+1)
    sq = [F(1)]
    for j in range(1, n):
        sq.append(sq[-1] * F(2*j-3, 2*j))
    alpha = series_mul(ps, sq, n)
    r1 = series_div(translate_one_minus(uk), translate_one_minus(D), n)
    hs = [F(comb(2*j, j), 8**j) for j in range(n)]
    inside = series_mul(r1, hs, n)
    outer = [sum(hs[:j+1], F(0)) for j in range(n)]
    bs = [-sum((outer[j-m] * inside[m] / (2*m+1) for m in range(j+1)), F(0))
          for j in range(n)]
    assert bs[0] == -r1[0]
    if n > 1:
        assert bs[1] == (-r1[1] - 4*r1[0]) / 3
    return alpha, bs


def window(S, m):
    """The paper's W_{S,m+1}, in increasing monomial order."""
    total = S + m
    out = [F(0)]
    for k in range(m+1):
        term = [F(0)] * (total-k) + [F(comb(total, k)*comb(k, j)*(-1)**j)
                                             for j in range(k+1)]
        out = add(out, term)
    assert len(out)-1 <= total
    assert all(a.denominator == 1 for a in out)
    assert not any(pad(out, S)[:S])
    complement_at_one = translate_one_minus(add([F(1)], scale(out, -1)))
    assert not any(pad(complement_at_one, m+1)[:m+1])
    assert sum(abs(a) for a in out) <= 3**total
    return out


def quadratic_integral(pair, radicand):
    a, b = pair
    if radicand % 4 == 1:
        aa, bb = 2*a, 2*b
        return aa.denominator == bb.denominator == 1 and (aa.numerator-bb.numerator) % 2 == 0
    return a.denominator == b.denominator == 1


def projection(D, n):
    d = n + len(D)
    cols, _ = constraint_and_ell(D, [[F(0)]], d)
    k = len(D) + 1
    B = [[F(0)] * k for _ in range(k)]
    modes = []
    for j in range(d+1):
        p = jacobi(j)
        cp = [sum((p[i] * cols[i][a] for i in range(j+1)), F(0)) for a in range(k)]
        factor = F(4*j+1, 2)
        for a in range(k):
            for b in range(k):
                B[a][b] += factor * cp[a] * cp[b]
        modes.append((p, cp, factor))
    z = mv(inv(B), [F(1)] + [F(0)]*(k-1))
    residual = [F(0)]
    for p, cp, factor in modes:
        residual = add(residual, scale(p, factor * dot(cp, z)))
    assert len(residual)-1 <= d and residual[0] == 1
    target = add([F(1)], scale(residual, -1))
    preimage, rem = reduce_adjoint(target)
    assert not any(rem)
    hn, rem = divmodp(preimage, D)
    assert not any(rem) and len(hn) <= n
    assert adjoint(mul(D, hn)) == target
    eta = [sum((a * moment(j+i) for i, a in enumerate(residual)), F(0)) for j in range(d+1)]
    assert eta[0] == z[0] == ip(residual, residual)
    assert all(ip(residual, adjoint([F(0)]*j + D)) == 0 for j in range(n))
    hclear = den_lcm(residual + hn + eta)
    return d, residual, hn, eta, hclear, B


def audit_example(N, D, U, radicand):
    r, a0 = 2, 4
    D0 = scale(D, a0)
    a1 = sum(D0)
    assert a1.denominator == 1
    a1 = int(a1)
    coeffs = [source_coeffs(D, uk, 15) for uk in U]
    for length in range(1, 15):
        fclear = a0**length * 4**length * L(2*length)**2
        for j in range(length):
            assert quadratic_integral(tuple(fclear * pair[0][j] for pair in coeffs), radicand)
        m = length - 1
        bclear = a1**(m+1) * 8**m * L(2*m+1)
        for j in range(m+1):
            assert quadratic_integral(tuple(bclear * pair[1][j] for pair in coeffs), radicand)

    records = []
    for n in (1, 2, 4):
        d, residual, hn, eta, hclear, Bmat = projection(D, n)
        beta = tuple(integral_product(uk, hn) for uk in U)
        assert beta == beta_direct(D, U, n)
        baseclear = hclear * a0 * L(d)
        assert quadratic_integral(tuple(baseclear * a for a in beta), radicand)
        for m in (0, 1, n+1):
            bclear = a1**(m+1) * 8**m * L(2*m+1)
            vc = [mul(window(1, m), translate_one_minus(pair[1][:m+1])) for pair in coeffs]
            moving = tuple(beta[k] + coeffs[k][0][0] * eta[0] + integral_product(vc[k], residual)
                           for k in range(2))
            fullclear = hclear * a0 * bclear * L(d+2*m+2)
            assert all(len(v)-1 <= 2*m+1 for v in vc)
            assert quadratic_integral(tuple(fullclear * a for a in moving), radicand)
            exact_extra = a1**(m+1) * 8**m * L(2*m+1) * (L(d+2*m+2)//L(d))
            assert fullclear == baseclear * exact_extra
            records.append({
                "n": n, "M": m, "d": d,
                "beta_star_coefficients": list(map(str, moving)),
                "actual_coefficient_denominator_log": log(den_lcm(moving)),
                "certificate_log": log(fullclear),
                "added_certificate_log": log(exact_extra),
                "exact_full_clearer_pass": True,
            })

        # A distinct double-endpoint correction checks moments beyond degree d.
        length, m, S, R = n+1, n+1, n+2, n+3
        tv = [mul(translate_one_minus(window(R, length-1)), pair[0][:length]) for pair in coeffs]
        vv = [mul(window(S, m), translate_one_minus(pair[1][:m+1])) for pair in coeffs]
        for k in range(2):
            assert len(tv[k])-1 <= R+2*length-2
            assert len(vv[k])-1 <= S+2*m
            sqrt_series = [F(1)]
            for j in range(1, length):
                sqrt_series.append(sqrt_series[-1] * F(2*j-3, 2*j))
            tail_at_zero = add(add(coeffs[k][0][:length], scale(pad(tv[k], length), -1)),
                               scale(series_mul(sqrt_series, vv[k], length), -1))
            assert not any(tail_at_zero)
            endpoint_difference = add(translate_one_minus(vv[k]), scale(coeffs[k][1][:m+1], -1))
            assert not any(pad(endpoint_difference, m+1)[:m+1])
        fs = a0**length * 4**length * L(2*length)**2
        bs = a1**(m+1) * 8**m * L(2*m+1)
        ell_t, ell_v = R+2*length-2, S+2*m
        coarse = hclear*a0*fs*bs*L(2*(d+ell_t)+1)**2*L(d+ell_v+1)
        double_beta = tuple(beta[k] + ip(tv[k], residual) + integral_product(vv[k], residual)
                            for k in range(2))
        assert quadratic_integral(tuple(coarse * a for a in double_beta), radicand)
    return {"N": N, "q": [1, -2], "D0": list(map(str, D0)), "a0": a0, "a1": a1,
            "source_orders_checked": 14, "moving_records": records,
            "double_endpoint_jets_and_new_moments_pass": True}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output")
    args = parser.parse_args()
    examples = [
        (8, [F(1), F(0), F(-1,2)], [[F(-1,2)], [F(0), F(3,4)]], 2),
        (10, [F(1), F(-1,2), F(-1,4)], [[F(0), F(5,8)], [F(-1,2), F(3,8)]], 5),
        (12, [F(1), F(0), F(-3,4)], [[F(-1,2)], [F(0), F(3,4)]], 3),
    ]
    results = [audit_example(*example) for example in examples]
    payload = {"status": "all exact moving arithmetic audits passed", "examples": results,
               "note": "No tested direction is a zero relation. Exact certificates are upper clearers, not minimal denominator ideals."}
    if args.output:
        with open(args.output, "w", encoding="utf-8") as out:
            json.dump(payload, out, ensure_ascii=False, indent=2)
            out.write("\n")
    for result in results:
        print(f"N={result['N']}: source clearers through order 13, moving scalar clearers, integer window jets and new moments PASS")


if __name__ == "__main__":
    main()
