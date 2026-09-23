#!/usr/bin/env python3
"""Exact, reproducible checks for the accompanying N=12 blocker-B proofs.

Python >= 3.10; symbolic checks additionally require sympy.
No floating-point arithmetic is used in assertions. Numerical log displays are
explicitly separated. Finite tests are regression checks, not the all-order proof.
"""
from __future__ import annotations

import argparse
from fractions import Fraction
from functools import reduce
from math import comb, factorial, gcd, lcm, log
from pathlib import Path
import json
import platform
import sys
import time

PARAMETERS = (
    ((288, -168), (7, 3), (2, 1)),
    ((14310, -8262), (81, 51), (27, 16)),
)
BASELINE_COMMIT = "083866755dcbbbb4349e9176fa38ba22f3182edc"


def primes_up_to(bound: int) -> list[int]:
    if bound < 2:
        return []
    sieve = bytearray(b"\x01") * (bound + 1)
    sieve[:2] = b"\x00\x00"
    for k in range(2, int(bound ** 0.5) + 1):
        if sieve[k]:
            sieve[k*k:bound+1:k] = b"\x00" * ((bound-k*k)//k + 1)
    return [k for k in range(2, bound+1) if sieve[k]]


def C(k: int) -> int:
    return comb(2*k, k)**2 * comb(3*k, k)


def vp_nonzero(n: int, p: int) -> int:
    if n == 0:
        raise ValueError("v_p(0) must be handled by an explicit truncation")
    n = abs(n)
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def mul(a: tuple[int, int], b: tuple[int, int], modulus: int | None = None) -> tuple[int, int]:
    c = (a[0]*b[0] + 3*a[1]*b[1], a[0]*b[1] + a[1]*b[0])
    return c if modulus is None else (c[0] % modulus, c[1] % modulus)


def power(a: tuple[int, int], exponent: int, modulus: int) -> tuple[int, int]:
    result = (1, 0)
    while exponent:
        if exponent & 1:
            result = mul(result, a, modulus)
        a = mul(a, a, modulus)
        exponent //= 2
    return result


def inverse(a: tuple[int, int], modulus: int) -> tuple[int, int]:
    norm_inverse = pow((a[0]*a[0] - 3*a[1]*a[1]) % modulus, -1, modulus)
    return (a[0]*norm_inverse % modulus, -a[1]*norm_inverse % modulus)


def primitive_q(n: int) -> tuple[list[int], int]:
    # Descending coefficients, independently constructed from the original formula.
    raw = [(-1)**j * comb(3*n, j) * C(n+j) * comb(n+j, j)**3
           for j in range(3*n+1)]
    content = reduce(gcd, raw)
    assert content == C(n), ("content", n, content, C(n))
    q = [x // content for x in raw]
    assert q[0] == 1
    return q, content


def verify_hp(max_n: int, polynomial_n: int) -> dict:
    h = [1] + [k**3*C(k) for k in range(1, 4*max(max_n, polynomial_n)+1)]
    term_checks = coefficient_checks = vanishing_checks = 0
    for n in range(1, max_n+1):
        q, _ = primitive_q(n)
        L = lcm(*range(1, 3*n+1))
        for j in range(1, 3*n+1):
            numerator = L**3 * q[j]
            for k in range(1, j+1):
                assert numerator % h[k] == 0, ("HP term", n, j, k)
                term_checks += 1
        if n <= polynomial_n:
            # Independent rational convolutions, including the known vanishing range.
            for ell in range(3):
                for r in range(1, 4*n+1):
                    val = sum((Fraction(q[j] * (r-3*n+j)**ell, h[r-3*n+j])
                               for j in range(max(0, 3*n-r+1), 3*n+1)), Fraction(0))
                    if r <= 3*n:
                        assert L**3 % val.denominator == 0, ("HP coefficient", n, ell, r)
                        coefficient_checks += 1
                    else:
                        assert val == 0, ("HP vanishing", n, ell, r)
                        vanishing_checks += 1
        if n == 1:
            assert q == [1, -1080, 226800, -12936000]
    return {"n_max": max_n, "content_checks": max_n,
            "termwise_integrality_checks": term_checks,
            "independent_polynomial_n_max": min(max_n, polynomial_n),
            "coefficient_checks": coefficient_checks,
            "known_vanishing_checks": vanishing_checks, "failures": []}


def weighted_prefix(p: int, index: int) -> list[tuple[int, int]]:
    """Prefix sums of (A*j+B) C_j x^(-j), j=0,...,floor(p/3)."""
    x, A, B = PARAMETERS[index]
    ix = inverse(x, p)
    c = 1
    w = (1, 0)
    pref = [(0, 0)]
    for j in range(p//3+1):
        z = mul((A[0]*j+B[0], A[1]*j+B[1]), w, p)
        pref.append(((pref[-1][0] + c*z[0]) % p, (pref[-1][1] + c*z[1]) % p))
        c = c*6*(2*j+1)*(3*j+1)*(3*j+2)*pow((j+1)**3, -1, p) % p
        w = mul(w, ix, p)
    return pref


def verify_modular(max_p: int) -> dict:
    count = 0
    for p in primes_up_to(max_p):
        if p <= 3:
            continue
        for i in range(2):
            assert weighted_prefix(p, i)[-1] == (0, 0), ("weighted Hasse", i+1, p)
            count += 1
    return {"prime_max": max_p, "parameter_prime_checks": count, "failures": []}


def scaled_fraction_mod_p(q: Fraction, p: int, scale: int = 3) -> int:
    e = vp_nonzero(q.denominator, p)
    assert e <= scale
    if e < scale:
        return 0
    return q.numerator * pow(q.denominator // p**e, -1, p) % p


def exact_local_denominator(index: int, n: int, p: int, h: list[int]) -> int:
    """All-prime exact valuation by unit-stripped modular arithmetic (not a pattern claim)."""
    es = [vp_nonzero(h[k], p) for k in range(1, n+1)]
    E = max(es, default=0)
    if E == 0:
        return 0
    modulus = p**E
    x, A, B = PARAMETERS[index]
    w = (1, 0)
    residue = (0, 0)
    for k, e in enumerate(es, 1):
        w = mul(w, x, modulus)
        z = mul((A[0]*k-B[0], A[1]*k-B[1]), w, modulus)
        coefficient = p**(E-e) * pow(h[k] // p**e, -1, modulus) % modulus
        residue = ((residue[0]+coefficient*z[0]) % modulus,
                   (residue[1]+coefficient*z[1]) % modulus)
    truncated_v = min([E] + [vp_nonzero(x, p) for x in residue if x != 0])
    return E-truncated_v


def verify_raw(max_n: int, block_n: int, local_n: int) -> dict:
    primes = primes_up_to(3*max_n)
    h = [1] + [k**3*C(k) for k in range(1, max_n+1)]
    minimum_checks = block_checks = exact_local_checks = 0
    large_prime_checks = 0
    extra = []
    sample = []
    denominators: dict[tuple[int, int], int] = {}
    prefixes = {(i, p): weighted_prefix(p, i) for i in range(2)
                for p in primes if p > 3 and p <= 3*block_n}
    for i, (x, A, B) in enumerate(PARAMETERS):
        w = (1, 0)
        T = (Fraction(0), Fraction(0))
        for n in range(1, max_n+1):
            w = mul(w, x)
            numerator = mul((A[0]*n-B[0], A[1]*n-B[1]), w)
            T = (T[0]+Fraction(numerator[0], h[n]), T[1]+Fraction(numerator[1], h[n]))
            D = lcm(T[0].denominator, T[1].denominator)
            denominators[(i, n)] = D
            if n in {8, 14, 15, 16, 50, 100, 200, 300, 500, 1000, max_n}:
                sample.append({"i": i+1, "n": n, "log_D_over_n_display_only": log(D)/n})
            for p in primes:
                if p > 3*n:
                    break
                actual = vp_nonzero(D, p)
                if n <= local_n:
                    assert exact_local_denominator(i, n, p, h) == actual, ("local exact", i+1, n, p)
                    exact_local_checks += 1
                if p <= 3 or p*p <= 3*n:
                    continue
                large_prime_checks += 1
                M, r = divmod(n, p)
                maximal = 3 if 2*p <= 3*n else (2 if p <= 2*n else 1)
                minimum_event = p <= n and 3*r < 2*p
                predicted_upper = maximal-int(minimum_event)
                assert actual <= predicted_upper, ("raw bound", i+1, n, p, actual, predicted_upper)
                if minimum_event:
                    minimum_checks += 1
                if actual < predicted_upper:
                    extra.append({"i": i+1, "n": n, "p": p,
                                  "actual": actual, "basic_upper": predicted_upper})
                if n <= block_n:
                    observed = tuple(scaled_fraction_mod_p(coord, p) for coord in T)
                    expected = (0, 0)
                    if 3*r >= 2*p:
                        # Complete blocks vanish; the surviving tail is explicitly known.
                        assert 3*M+2 < p
                        pref = prefixes[(i, p)]
                        tail = ((pref[-1][0]-pref[p-r][0]) % p,
                                (pref[-1][1]-pref[p-r][1]) % p)
                        em = factorial(M)**5 * pow(factorial(2*M+1)*factorial(3*M+2), -1, p) % p
                        fac = -em * pow(6, -1, p) % p
                        zz = mul(power(x, (M+1)*p, p), tail, p)
                        expected = (fac*zz[0] % p, fac*zz[1] % p)
                    assert observed == expected, ("block formula", i+1, n, p, observed, expected)
                    block_checks += 1
    # Independent, previously published regression targets.
    regressions = [(1, 8, 19, 0), (2, 14, 7, 1), (2, 15, 7, 1), (2, 16, 7, 1),
                   (1, 374, 67, 1)]
    for i, n, p, expected in regressions:
        if n <= max_n:
            assert vp_nonzero(denominators[(i-1, n)], p) == expected, ("regression", i, n, p)
    return {"n_max": max_n, "exact_partial_sums": 2*max_n,
            "large_prime_bound_checks": large_prime_checks,
            "minimum_cancellation_checks": minimum_checks,
            "block_formula_n_max": min(block_n, max_n), "block_formula_checks": block_checks,
            "all_prime_local_formula_n_max": min(local_n, max_n), "exact_local_formula_checks": exact_local_checks,
            "extra_cancellations_in_this_finite_range": extra,
            "samples_display_only": sample, "failures": []}


def verify_symbolic() -> dict:
    import sympy as S
    X, t, z, u = S.symbols("X t z u")
    a = lambda v: 12*v-15
    b = lambda v: 4*v*v-28*v+22
    f = X**3+a(t)*X+b(t)
    g = (S.Rational(4, 9)*X**4+(S.Rational(8, 3)*t-S.Rational(28, 3))*X**2
         +(-S.Rational(8, 9)*t*t-S.Rational(88, 9)*t+S.Rational(136, 9))*X
         +S.Rational(8, 3)*(t+1)**2)
    rhs = ((1-t*t)*(S.Rational(3, 4)*S.diff(f,t)**2-S.Rational(1, 2)*f*S.diff(f,t,2))
           +t*f*S.diff(f,t)-S.Rational(2, 9)*f*f)
    assert S.expand(S.diff(g,X)*f-S.Rational(3,2)*g*S.diff(f,X)-rhs) == 0
    tz = (z**3+3*z*z-2)/2
    wz = (3*z*z+6*z-1)/(z+1)**3
    c = z+1
    e = 3-z*z
    assert S.factor(e**3+a(tz)*e+b(tz)) == 0
    assert S.factor(-15*e**2-4*a(tz)-c**4*a(wz)) == 0
    assert S.factor(-22*e**3-8*a(tz)*e-c**6*b(wz)) == 0
    q, s = S.sqrt(2), S.sqrt(3)
    simp = lambda v: S.simplify(S.expand(v))
    t1 = (7+3*s)/2
    t0 = q/2
    t2 = q*(17+9*s)/2
    za, zb = -1-q, -1+(q-q*s)/2
    gamma = 1/((z+1)*S.diff(tz,z))
    wt = S.diff(wz,z)/S.diff(tz,z)
    for zz, tt, ww, gg, dd in [
        (za, t0, -t0, -q/3, 1),
        (zb, t0, t2, (q*s+2*q)/3, -71-41*s),
    ]:
        for left, right in [(tz.subs(z,zz),tt), (wz.subs(z,zz),ww),
                            (gamma.subs(z,zz),gg), (wt.subs(z,zz),dd)]:
            assert simp(left-right) == 0, ("isogeny evaluation", left, right)
    r2 = q*(109-63*s)/12
    assert simp((q/6+(q*s+2*q)/3)-(-71-41*s)*r2) == 0
    assert simp(b(t1)) == 0
    assert simp((2+s)*(4*t1-5)-2*(t1*t1-1)) == 0
    assert simp(3*q*s*(t2*t2-1)*r2+(27+16*s)) == 0
    assert simp(t1*t1-(1-108/(288-168*s))) == 0
    assert simp(t2*t2-(1-108/(14310-8262*s))) == 0
    assert simp(3*q*s*t2-(81+51*s)) == 0
    # Exact classical finite Clausen identity, independently checked for these degrees.
    for d in range(25):
        cl = sum(S.rf(-d,k)*S.rf(d+1,k)*S.rf(S.Rational(1,2),k)
                 /(S.factorial(k)**3)*(1-t*t)**k for k in range(d+1))
        assert S.expand(cl-S.legendre(d,t)**2) == 0, ("Clausen", d)
    # Hasse/Legendre and the general quadratic coefficient identity at small primes.
    hasse_checks = quadratic_checks = 0
    for p in primes_up_to(97):
        if p <= 3:
            continue
        m, d = (p-1)//2, p//3
        hp = 0
        for k in range((m+1)//2, (2*m)//3+1):
            ell, hh = 2*m-3*k, 2*k-m
            hp += factorial(m)//(factorial(k)*factorial(ell)*factorial(hh))*a(t)**ell*b(t)**hh
        diff = S.Poly(S.expand(hp-(-3)**m*S.legendre(d,t)),t)
        for cc in diff.all_coeffs():
            num, den = S.fraction(cc)
            assert int(num) % p == 0 and int(den) % p != 0, ("Hasse Legendre", p)
        hasse_checks += 1
        # Coefficients of B^k with A=1; homogeneity then determines the full identity.
        left = [factorial(m)//(factorial(k)**2*factorial(m-2*k)) for k in range(m//2+1)]
        right = [0]*(m//2+1)
        for j, cc in enumerate(left):
            for k in range(j+1):
                right[k] += cc*(-2)**(m-2*j)*comb(j,k)*(-4)**k
        assert all((l-r) % p == 0 for l,r in zip(left,right)), ("quadratic", p)
        quadratic_checks += 1
    return {"sympy_version": S.__version__, "differential_certificate": "exact zero",
            "isogeny_and_parameter_identities": "exact zero",
            "finite_Clausen_degrees": "0..24",
            "Hasse_Legendre_prime_checks": hasse_checks,
            "quadratic_coefficient_prime_checks": quadratic_checks, "failures": []}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=["symbolic","hp","modular","raw","all"], default="all")
    parser.add_argument("--hp-n", type=int, default=120)
    parser.add_argument("--polynomial-n", type=int, default=40)
    parser.add_argument("--prime-max", type=int, default=10000)
    parser.add_argument("--raw-n", type=int, default=1000)
    parser.add_argument("--block-n", type=int, default=400)
    parser.add_argument("--local-n", type=int, default=60)
    parser.add_argument("--output", type=Path, default=Path(__file__).parent/"results"/"verification.json")
    args = parser.parse_args()
    if min(args.hp_n,args.polynomial_n,args.prime_max,args.raw_n,args.block_n,args.local_n) < 1:
        parser.error("All bounds must be positive")
    started = time.time()
    result = {"baseline_commit": BASELINE_COMMIT, "python": sys.version,
              "platform": platform.platform(), "mode": args.mode,
              "arithmetic": "Exact integer/rational/modular assertions; logs display-only",
              "scope": "Finite regression tests; universal proofs are in the accompanying report"}
    tasks = {"symbolic": lambda: verify_symbolic(),
             "hp": lambda: verify_hp(args.hp_n,args.polynomial_n),
             "modular": lambda: verify_modular(args.prime_max),
             "raw": lambda: verify_raw(args.raw_n,args.block_n,args.local_n)}
    for name, action in tasks.items():
        if args.mode in {name,"all"}:
            before = time.time()
            result[name] = action()
            result[name]["elapsed_seconds"] = time.time()-before
            print(name, "PASS", round(time.time()-before,3), "seconds", flush=True)
    result["elapsed_seconds"] = time.time()-started
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    print(args.output)

if __name__ == "__main__":
    main()
