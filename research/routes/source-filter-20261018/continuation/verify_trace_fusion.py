"""Exact relative trace and quadratic Gauss descent checks (stdlib only).

The mathematical asymptotic statements are proved in notes-trace-fusion.md.
No tested direction is assumed to have zero Lobachevsky period.
All cyclotomic ring checks use fractions.Fraction. Decimal diagnostics do
not certify an asymptotic theorem.
"""
from __future__ import annotations

import argparse
from decimal import Decimal, localcontext
from fractions import Fraction as F
import importlib.util
import json
import math
from pathlib import Path
import platform
import sys

sys.dont_write_bytecode = True
sys.set_int_max_str_digits(0)
spec = importlib.util.spec_from_file_location(
    "route8_ring", Path(__file__).with_name("verify_route8.py"))
v = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v)


def chi(a, p):
    value = pow(a % p, (p-1)//2, p)
    return -1 if value == p-1 else value


def substitute(poly, ring, exponent):
    out = [F(0)]
    for j, a in enumerate(poly):
        if a:
            out = v.add(out, v.scale(ring.root(exponent*j), a))
    return ring.reduce(out)


def trace_coeff(poly, base, p):
    c = pow(p, -1, base.M)
    out = [F(0)]
    for j, a in enumerate(poly):
        if not a:
            continue
        out = v.add(out, v.scale(base.root(c*j), -a))
        if j % p == 0:
            out = v.add(out, v.scale(base.root(j//p), p*a))
    return base.reduce(out)


def gauss_coeff(poly, base, p):
    c, d = pow(p, -1, base.M), pow(base.M, -1, p)
    out = [F(0)]
    for j, a in enumerate(poly):
        character = chi(d*j, p)
        if a and character:
            out = v.add(out, v.scale(base.root(c*j), a*character))
    return base.reduce(out)


def real_gauss(raw, base, p):
    return raw if p % 4 == 1 else base.times(base.root(base.M//4), raw)


def direct_sums(poly, ring, base_M, p):
    ordinary, weighted = [F(0)], [F(0)]
    for h in range(1, p):
        b = 1+base_M*(((h-1)*pow(base_M, -1, p)) % p)
        conjugate = substitute(poly, ring, b)
        ordinary = v.add(ordinary, conjugate)
        weighted = v.add(weighted, v.scale(conjugate, chi(h, p)))
    return ordinary, weighted


def integer_coefficients(poly):
    assert all(a.denominator == 1 for a in poly)
    return [str(a.numerator) for a in poly]


def real_norm_abs(poly, base):
    full = v.resultant(base.modulus, poly)
    assert full.denominator == 1 and full >= 0
    root = math.isqrt(full.numerator)
    assert root*root == full.numerator
    return str(root)


def real_embeddings(poly, base, precision=80):
    with localcontext() as ctx:
        ctx.prec = precision
        pi = v.pi_decimal()
        rows = []
        for u in range(1, base.M//2):
            if math.gcd(u, base.M) != 1:
                continue
            ans = Decimal(0)
            for j, a in enumerate(poly):
                exponent = (u*j) % base.M
                if 2*exponent > base.M:
                    exponent -= base.M
                angle = 2*pi*Decimal(exponent)/Decimal(base.M)
                ans += v.decimal_value(a)*v.cos_decimal(angle)
            rows.append({"base_embedding": u, "value": str(+ans)})
        return rows


def construct(N, n, p, q):
    ring = v.CyclotomicRing(2*n*N*p)
    ws = v.weights(n)
    alphas = [ring.alpha(N, n, p, r, q) for r in range(1, n+1)]
    k = 2*n
    denominator = math.lcm(*range(1, k+1))
    B, Gamma = [F(0)], ring.one
    for w, alpha in zip(ws, alphas):
        difference = v.add(alpha, [F(-1)])
        partial = [F(0)]
        power = ring.one
        for j in range(1, k+1):
            power = ring.times(power, difference)
            partial = v.add(partial, v.scale(
                power, F(denominator*(-1)**(j+1), j)))
        B = v.add(B, v.scale(partial, w))
        Gamma = ring.times(Gamma, ring.power(alpha, w))
    # These small n=1,2 examples have the integral orientation epsilon=+1.
    integer_coefficients(B)
    integer_coefficients(Gamma)
    return ring, B, v.add(Gamma, [F(-1)])


def exact_case(N, n, p, q):
    ring, B, Z_minus_one = construct(N, n, p, q)
    base = v.CyclotomicRing(2*n*N)
    tau = [F(0)]
    for h in range(1, p):
        tau = v.add(tau, v.scale(ring.root(base.M*h), chi(h, p)))
    assert ring.times(tau, tau) == [F(chi(-1, p)*p)]
    answer = {
        "N": N, "n": n, "p": p, "q": q,
        "base_conductor": base.M,
        "base_real_degree": (len(base.modulus)-1)//2,
        "ambient_real_degree": (len(ring.modulus)-1)//2,
        "objects": {},
    }
    for name, poly in [("B", B), ("Z_minus_one", Z_minus_one)]:
        ordinary, weighted = direct_sums(poly, ring, base.M, p)
        tr = trace_coeff(poly, base, p)
        raw = gauss_coeff(poly, base, p)
        C = real_gauss(raw, base, p)
        assert substitute(tr, ring, p) == ordinary
        assert ring.times(tau, substitute(raw, ring, p)) == weighted
        assert substitute(tr, base, -1) == tr
        assert substitute(C, base, -1) == C
        answer["objects"][name] = {
            "trace_coefficients": integer_coefficients(tr),
            "gauss_real_coefficients": integer_coefficients(C),
            "gauss_absolute_real_norm": real_norm_abs(C, base),
            "gauss_real_embeddings_decimal": real_embeddings(C, base),
            "direct_relative_trace_identity": "PASS",
            "direct_gauss_identity": "PASS",
            "integer_and_real": "PASS",
        }
    return answer


def log_sin_grid(numerator, denominator, pi):
    residue = numerator % denominator
    assert residue != 0
    residue = min(residue, denominator-residue)
    angle = pi*Decimal(residue)/Decimal(denominator)
    return (2*v.sin_decimal(angle)).ln()


def conjugate_log_alpha(N, n, p, r, q, b, pi):
    M = 2*n*N*p
    den = log_sin_grid(b*r, 2*n, pi)
    out = Decimal(0)
    for a, qa in zip(v.indices(N), q):
        if not qa:
            continue
        partial = -den
        for k in range(p):
            for shift in (r, 2*n-r):
                partial += log_sin_grid(a*b*(2*n*k+shift), M, pi)
        out += Decimal(a*qa)*partial
    return out


def lambda_quarter(pi, terms=20000):
    # Lambda(pi/4)=1/2 sum_{j>=0} (-1)^j/(2j+1)^2.
    # Alternating-series error is at most 1/[2(2*terms+1)^2].
    out = sum((Decimal((-1)**j)/Decimal((2*j+1)**2)
               for j in range(terms)), Decimal(0))/2
    error = Decimal(1)/Decimal(2*(2*terms+1)**2)
    return out, error


def cusp_diagnostics():
    rows = []
    with localcontext() as ctx:
        ctx.prec = 80
        pi = v.pi_decimal()
        volume, volume_error = lambda_quarter(pi)
        # N=4, q=(-1), Xi_3=+Lambda(pi/4). Fix d=3,t=1.
        for n in [1, 2, 4]:
            N, d, c = 4, 3, 3-8*n
            rate = -Decimal(2*N)*volume/(pi*Decimal(c*d))
            ws = v.weights(n)
            for p in [97, 193, 577]:
                assert p % (2*n*N*d) == 1
                b = (2*n*N*p+c)//d
                assert d*b == 2*n*N*p+c and b % (2*n*N) == 1
                logs = [conjugate_log_alpha(N, n, p, r, [-1], b, pi)
                        for r in range(1, n+1)]
                predicted = rate*Decimal(p)
                rows.append({
                    "N": N, "n": n, "p": p, "q": [-1],
                    "d": d, "c": c, "galois_label": b,
                    "log_alpha_by_node": [str(x) for x in logs],
                    "predicted_linear_term": str(predicted),
                    "maximum_scaled_residual":
                        str(max(abs(x-predicted) for x in logs) /
                            Decimal(p).ln()),
                    "log_Gamma":
                        str(sum((Decimal(w)*x for w, x in zip(ws, logs)),
                                Decimal(0))),
                    "Lambda_pi_over_four_truncation_error_bound":
                        str(volume_error),
                })
    return rows


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="trace_fusion_results.json")
    args = parser.parse_args()
    cases = [(4,1,p,[-1]) for p in [3,5,7,11]]
    cases += [(4,2,p,[-1]) for p in [3,5,7]]
    cases += [(8,1,5,[0,-1]), (12,1,7,[-1,0])]
    results = []
    for case in cases:
        results.append(exact_case(*case))
        print("exact PASS", case, flush=True)
    diagnostics = cusp_diagnostics()
    report = {
        "status": "PASS",
        "python": sys.version,
        "platform": platform.platform(),
        "exact_arithmetic": "fractions.Fraction; cyclotomic power basis",
        "decimal_precision": 80,
        "tested_zero_relations": 0,
        "exact_cases": results,
        "cusp_diagnostics": diagnostics,
        "scope": (
            "Finite identities and numerical diagnostics only. "
            "The proofs and fixed-n quantifiers are in notes-trace-fusion.md."),
    }
    Path(args.output).write_text(
        json.dumps(report, ensure_ascii=False, indent=2)+"\n")
    print("PASS:", len(results), "exact cases;",
          len(diagnostics), "cusp diagnostics;", args.output)


if __name__ == "__main__":
    main()

