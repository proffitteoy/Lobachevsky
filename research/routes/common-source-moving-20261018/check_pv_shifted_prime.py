#!/usr/bin/env python3
"""Independent finite checks of the shifted-prime obstruction, in x itself.

The theorem is symbolic. These exact checks test nonlinear functions and a
fixed inverse-period truncation, where the first few obstructions cancel.
"""
from fractions import Fraction as Q
from math import comb
from pathlib import Path
import json

from check_universal_source import (
    add, scale, mul, inv, compose, theta, lambert, dilate,
    modular_series, reverse_series,
)


def vp(a, p):
    a = Q(a)
    if not a:
        return None
    v = 0
    num, den = a.numerator, a.denominator
    while num % p == 0:
        num //= p
        v += 1
    while den % p == 0:
        den //= p
        v -= 1
    return v


def modp(a, p):
    a = Q(a)
    assert a.denominator % p
    return a.numerator * pow(a.denominator, -1, p) % p


def main():
    nmax = 31
    U = [0, 1, -1]
    Fq, xq = modular_series(nmax)
    qx = reverse_series(xq, nmax)
    F = [Q(comb(2*n, n)**2) for n in range(nmax+1)]
    gq = lambert(U, nmax)
    gs = [compose(dilate(gq, d, nmax), qx, nmax) for d in (1, 2)]
    H = [mul(F, g, nmax) for g in gs]
    Q2 = compose(theta(dilate(gq, 2, nmax)), qx, nmax)
    Bq = add(mul(gq, theta(dilate(gq, 2, nmax)), nmax),
             scale(mul(theta(gq), dilate(gq, 2, nmax), nmax), -1), nmax)
    B = compose(Bq, qx, nmax)
    gauge = inv(F, nmax)[:5]  # fixed polynomial; its response starts at x^5
    gauge_response = mul(gauge, F, nmax)
    assert gauge_response[:5] == [1, 0, 0, 0, 0]
    assert gauge_response[5]
    cases = [
        ("H_1", H[0], F, 1),
        ("theta_H_1", theta(H[0]), theta(F), 1),
        ("B_12", B, Q2, 2),
        ("B_12_squared", mul(B, B, nmax),
         scale(mul(B, Q2, nmax), 2), 5),
        ("inverse_period_polynomial_degree_4", mul(gauge, H[0], nmax),
         gauge_response, 5),
    ]
    checks = []
    for name, f, response, k in cases:
        assert response[k]
        for p in (17, 19, 23):
            index = p + k
            if not modp(response[k], p):
                continue
            assert index % p != 0
            # U(p) is the exact arithmetic Frobenius multiplier here.
            residue = modp(p*p*f[index], p)
            expected = modp(U[p % 3]*response[k], p)
            assert residue == expected and residue
            assert vp(f[index], p) == -2
            for exponent in (1, 2, 7):
                assert vp(index**exponent*f[index], p) == -2
            checks.append({
                "function": name, "prime": p, "shift": k,
                "coefficient_index": index, "valuation": -2,
                "p_squared_residue": residue,
                "predicted_residue": expected,
                "survives_n_powers": [1, 2, 7], "status": "PASS",
            })
    # An exact, nonprimitive zero-period source. This distinguishes the
    # primitive Fourier support in Milnor B from general odd periodic U.
    V = [0, -1, 5, 0, -5, 1]
    gv = lambert(V, nmax)
    assert gv == add(dilate(gq, 2, nmax), scale(gq, -1), nmax)
    checks.append({"name": "nonprimitive_zero_period_source",
                   "period": 6, "values": V,
                   "identity": "g_V(q)=g_chi_minus3(q^2)-g_chi_minus3(q)",
                   "order_checked": nmax, "status": "PASS"})
    result = {
        "status": "PASS", "arithmetic": "exact Fraction in actual x coordinate",
        "checks": checks,
        "limitation": "Finite checks test the symbolic shifted-prime proof; they do not prove Milnor B or a moving-degree analogue.",
    }
    out = Path(__file__).with_name("PV_SHIFTED_PRIME_CHECKS.json")
    out.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"status": "PASS", "checks": len(checks), "output": str(out)}))


if __name__ == "__main__":
    main()
