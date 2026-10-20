"""Finite exact checks and non-interval diagnostics for the volume bridges.

The general claims are proved in REPORT_ZH.md. No tested q is presumed to be
a zero relation. Python >=3.10, SymPy, mpmath; run without -O.
"""
from __future__ import annotations

import argparse
import json
import math
import platform
from pathlib import Path

import mpmath as mp
import sympy as sp


def indices(n):
    return [a for a in range(1, (n + 1) // 2) if math.gcd(a, n) == 1]


def direction(n):
    return [(j + 1) * (-1) ** j for j in range(len(indices(n)))]


def exact_checks():
    x, z, g, ell, theta = sp.symbols("x z G L theta")
    half = sp.Rational(1, 2)
    assert [sp.bernoulli(k, half) for k in (2, 4, 6)] == [
        -sp.Rational(1, 12), sp.Rational(7, 240), -sp.Rational(31, 1344)]
    remainder = (sp.Rational(33, 40320) + sp.Rational(31, 10080)
                 + sp.Rational(1, 63))
    assert remainder == sp.Rational(797, 40320)
    assert 2 * remainder * sp.Rational(17, 16) == sp.Rational(13549, 322560)
    smooth = sp.log(sp.sin(theta * x) / (theta * x))
    assert sp.simplify(sp.diff(smooth, x).subs(x, 1)
                       - (theta * sp.cot(theta) - 1)) == 0
    assert sp.trigsimp(sp.diff(smooth, x, 3).subs(x, 1)
                       - (2 * theta**3 * sp.cot(theta) / sp.sin(theta)**2 - 2)) == 0
    assert 2 * sp.Rational(1, 2) - 1 == 0
    assert sp.Rational(7, 1440) * (2 * sp.Rational(1, 8) - 1) == -sp.Rational(7, 1920)
    c = (1 + z) / (1 - z)
    assert sp.cancel(2 * c - 2 * c**3 + 8 * z * (1 + z) / (1 - z)**3) == 0

    moments = [2 * g, ell]
    for k in range(2, 15):
        moments.append(sp.expand(((k - 1) * moments[k - 2]
                                  - sp.Rational(1, k - 1)) / k))
    for k, value in enumerate(moments):
        assert all(coef.is_Integer for coef in
                   sp.Poly(sp.factorial(k) * value, g, ell).coeffs())
    for j in range(13):
        assert sp.expand((j + 1) * moments[j] - (j + 2) * moments[j + 2]
                         - sp.Rational(1, j + 1)) == 0
    series = sum(value * z**k for k, value in enumerate(moments))
    residual = ((1 - z**2) * sp.diff(series, z) - z * series - ell
                - sp.log(1 - z))
    assert sp.series(residual, z, 0, 14).removeO().expand() == 0
    p = 1 - 3 * x + x**4
    operator = x * (1 - x**2) * sp.diff(p, x) + (1 - 2 * x**2) * p
    w = sp.acosh(1 / x) / sp.sqrt(1 - x**2)
    # Differentiate with the real (0,1) branch through the exact w' formula.
    wprime = (x * w - 1 / x) / (1 - x**2)
    derivative = sp.diff(x * (1 - x**2) * p, x) * w + x * (1 - x**2) * p * wprime
    assert sp.simplify(operator * w - derivative - p) == 0
    assert sp.simplify(operator / sp.sqrt(1 - x**2)
                       - sp.diff(x * sp.sqrt(1 - x**2) * p, x)) == 0
    assert sum(aq * (12 - 2 * a) for a, aq in zip(indices(12), [1, -5])) == 0
    return {
        "scope": "finite exact symbolic checks; general proofs are in the report",
        "bernoulli_orders": [2, 4, 6], "single_product_remainder": str(remainder),
        "moment_factorial_orders": [0, 14], "operator_monomial_orders": [0, 12],
        "ode_coefficient_orders": [0, 13],
        "first_seven_formal_moments": [str(v) for v in moments[:7]],
        "operator_and_reference_identities": True,
        "reference_obstruction_direction": {"N": 12, "q": [1, -5]},
    }


def cyclotomic_checks():
    z = sp.Symbol("z")
    records = []
    for n, m in [(3, 1), (4, 2), (5, 2), (8, 2), (10, 2), (12, 1), (12, 2)]:
        conductor = 2 * n * m
        modulus = sp.Poly(sp.cyclotomic_poly(conductor, z), z, domain=sp.QQ)
        one = sp.Poly(1, z, domain=sp.QQ)
        def multiply(a, b):
            return (a * b).rem(modulus)
        def power(a, k):
            result = one
            while k:
                if k & 1:
                    result = multiply(result, a)
                a = multiply(a, a)
                k //= 2
            return result
        q = direction(n)
        pos = neg = one
        total = sum(a * b for a, b in zip(indices(n), q))
        for a, b in zip(indices(n), q):
            exponent = a * b
            for k in range(1, m + 1):
                t = a * (2 * k - 1)
                delta = sp.Poly(2 - z**(t % conductor)
                                - z**((-t) % conductor), z, domain=sp.QQ).rem(modulus)
                assert not delta.is_zero
                square = multiply(sp.Poly(1 - z**(t % conductor), z, domain=sp.QQ),
                                  sp.Poly(1 - z**((-t) % conductor), z, domain=sp.QQ))
                assert delta == square
                if exponent > 0:
                    pos = multiply(pos, power(delta, exponent))
                else:
                    neg = multiply(neg, power(delta, -exponent))
        numerator = pos.mul_ground(2**max(-total, 0))
        denominator = neg.mul_ground(2**max(total, 0))
        eta = numerator - denominator
        assert all(c.is_Integer for c in eta.all_coeffs())
        alpha = multiply(numerator, sp.invert(denominator, modulus))
        assert multiply(denominator, alpha - one) == eta
        ambient_norm = sp.resultant(modulus.as_expr(), eta.as_expr(), z)
        assert ambient_norm.is_Integer
        assert not eta.is_zero and ambient_norm > 0  # These selected finite examples only.
        # Power-basis coefficients can cancel many digits at this embedding.
        guard = max(len(str(abs(c.p))) for c in alpha.all_coeffs()) + 20
        evaluation_digits = mp.mp.dps + guard
        with mp.workdps(evaluation_digits):
            conjugate_value = mp.e ** (2j * mp.pi / conductor)
            evaluated = sum(mp.mpf(str(c)) * conjugate_value**i
                            for (i,), c in alpha.terms())
            log_direct = log_alpha(n, q, m)
            error = abs(evaluated / mp.exp(log_direct) - 1)
            assert error < mp.mpf("1e-65"), (n, m, mp.nstr(error, 12))
        records.append({
            "N": n, "m": m, "q": q, "conductor": conductor,
            "ambient_cyclotomic_degree": modulus.degree(),
            "ambient_real_degree": modulus.degree() // 2,
            "cleared_integer_norm_in_full_cyclotomic_field": str(ambient_norm),
            "exact_cleared_identity": True,
            "evaluation_decimal_digits": evaluation_digits,
            "evaluation_relative_residual_non_interval": mp.nstr(error, 12),
        })
    return {"scope": "selected exact algebraic examples; full cyclotomic norm, not minimal-field norm",
            "cases": records}


def log_alpha(n, q, m):
    total = -mp.fsum(a * b for a, b in zip(indices(n), q)) * mp.log(2)
    for a, b in zip(indices(n), q):
        theta = mp.pi * a / n
        total += 2 * a * b * mp.fsum(
            mp.log(2 * mp.sin(theta * (mp.mpf(k) - mp.mpf("0.5")) / m))
            for k in range(1, m + 1))
    return total


def numerical_checks():
    records, integral_records = [], []
    for n in (5, 8, 12, 17, 35, 105):
        aa, q = indices(n), direction(n)
        target = mp.fsum(b * mp.im(mp.polylog(2, mp.exp(2j * mp.pi * a / n))) / 2
                         for a, b in zip(aa, q))
        c2 = mp.fsum(a*a*b*mp.cot(mp.pi*a/n) for a, b in zip(aa, q))
        c4 = mp.fsum(a**4*b*mp.cot(mp.pi*a/n)/mp.sin(mp.pi*a/n)**2
                     for a, b in zip(aa, q))
        weight = sum(a * abs(b) for a, b in zip(aa, q))
        for m in (1, 2, 4, 8, 16):
            raw = log_alpha(n, q, m)
            filtered = 2 * log_alpha(n, q, 2*m) - raw
            expected = (-2*n*m*target/mp.pi - mp.pi*c2/(12*n*m)
                        + 7*mp.pi**3*c4/(1440*n**3*m**3))
            expected_filtered = -6*n*m*target/mp.pi - 7*mp.pi**3*c4/(1920*n**3*m**3)
            bound = mp.mpf(797)*weight/(20160*m**5)
            filtered_bound = mp.mpf(13549)*weight/(322560*m**5)
            ratio, filtered_ratio = abs(raw - expected)/bound, abs(filtered - expected_filtered)/filtered_bound
            assert ratio < 1 and filtered_ratio < 1
            records.append({"N": n, "m": m, "q": q,
                            "alpha_error_over_proved_bound": mp.nstr(ratio, 16),
                            "beta_error_over_proved_bound": mp.nstr(filtered_ratio, 16)})
    for n in (5, 8, 12):
        for a in indices(n):
            phi = 2 * mp.pi * a / n
            # u coordinates avoid endpoint singularities of the compact weight.
            compact = mp.sin(phi)/2 * mp.quad(
                lambda u: u*mp.sech(u)/(1-mp.cos(phi)*mp.sech(u)), [0, 1, 4, mp.inf])
            volume = mp.im(mp.polylog(2, mp.exp(1j*phi)))
            reference = mp.quad(lambda t: 1/(1-mp.cos(phi)*mp.sin(t)), [0, mp.pi/2])
            r1 = abs(compact - volume)
            r2 = abs(reference - (mp.pi - phi)/mp.sin(phi))
            assert max(r1, r2) < mp.mpf("1e-65")
            integral_records.append({"N": n, "a": a,
                                     "volume_residual": mp.nstr(r1, 12),
                                     "reference_residual": mp.nstr(r2, 12)})
    return {
        "scope": "non-interval numerical consistency only; no q assumed to be a zero relation",
        "decimal_digits": mp.mp.dps, "expansion_cases": records,
        "max_alpha_error_over_proved_bound": max(float(r["alpha_error_over_proved_bound"]) for r in records),
        "max_beta_error_over_proved_bound": max(float(r["beta_error_over_proved_bound"]) for r in records),
        "compact_integral_cases": integral_records,
    }


def arithmetic_checks():
    """Check the later exact prime-unit and relative-norm identities."""
    z, x = sp.symbols("z x")
    unit_rows, norm_rows = [], []
    for n in (4, 6, 8, 10, 12, 18, 20):
        for m0 in (1, 2):
            p = int(sp.nextprime(n))
            conductor = 2 * n * m0 * p
            central, units = 0, 0
            for a in indices(n):
                recovered = []
                for k in range(1, m0*p + 1):
                    t = a * (2*k - 1)
                    if t % p == 0:
                        recovered.append(t // p)
                        central += 1
                    else:
                        order = conductor // math.gcd(conductor, t)
                        assert order % (2*p) == 0
                        assert sp.cyclotomic_poly(order, z).subs(z, 1) == 1
                        units += 1
                assert recovered == [a*(2*j-1) for j in range(1, m0+1)]
            unit_rows.append({"N": n, "m0": m0, "prime": p,
                              "noncentral_unit_factors": units,
                              "exactly_recovered_base_factors": central})

    for n, p in ((4, 7), (6, 11)):
        conductor = 2*n*p
        modulus = sp.Poly(sp.cyclotomic_poly(conductor, z), z, domain=sp.QQ)
        one = sp.Poly(1, z, domain=sp.QQ)
        def multiply(a, b):
            return (a*b).rem(modulus)
        def power(a, k):
            out = one
            while k:
                if k & 1:
                    out = multiply(out, a)
                a = multiply(a, a)
                k //= 2
            return out
        def delta(t):
            return sp.Poly(2-z**(t % conductor)-z**((-t) % conductor),
                           z, domain=sp.QQ).rem(modulus)
        product = one
        for k in range(1, p+1):
            product = multiply(product, delta(2*k-1))
        base = delta(p)
        unit = multiply(product, sp.invert(base, modulus))
        inverse = sp.invert(unit, modulus)
        assert all(c.is_Integer for c in unit.all_coeffs() + inverse.all_coeffs())
        automorphisms = [b for b in range(1, conductor)
                         if (b-1) % (2*n) == 0 and math.gcd(b, conductor) == 1]
        assert len(automorphisms) == p-1
        norm_unit = one
        for b in automorphisms:
            conjugate = sum((c*z**((i*b) % conductor) for (i,), c in unit.terms()), sp.S.Zero)
            norm_unit = multiply(norm_unit, sp.Poly(conjugate, z, domain=sp.QQ).rem(modulus))
        assert norm_unit == one
        # Exact full-ring equality: N(P)=Delta_base^(p-1).
        norm_product = multiply(norm_unit, power(base, p-1))
        assert norm_product == power(base, p-1)
        base_real_degree = int(sp.totient(2*n)) // 2
        denominator_norm = 2**((base_real_degree-1)*(p-1)) if n & (n-1) == 0 else 2**(base_real_degree*(p-1))
        norm_rows.append({"N": n, "prime": p, "q": [1],
                          "ambient_cyclotomic_degree": modulus.degree(),
                          "unit_and_inverse_integral": True,
                          "relative_automorphisms": automorphisms,
                          "relative_unit_norm_exactly_one": True,
                          "true_denominator_norm_from_proved_ideal_formula": str(denominator_norm)})

    sqrt3 = sp.sqrt(3)
    polynomial = 1+3*sqrt3*x/2-11*x*x/2+3*x**4
    bernstein = [sp.simplify(sum(sp.Poly(polynomial, x).nth(k)*sp.binomial(i, k)/sp.binomial(4, k)
                                for k in range(i+1))) for i in range(5)]
    assert all(b.is_positive for b in bernstein)
    q = 1/(x-2)
    qp = sp.diff(q, x)
    tqp = x*(1-x*x)*sp.diff(qp, x)+(1-2*x*x)*qp
    assert sp.cancel(tqp+(4*x*x-x-2)/(x-2)**3) == 0
    assert q.subs(x, 1)-q.subs(x, 0) == -sp.Rational(1, 2)
    return {"scope": "finite exact verification of the general ideal and operator proofs",
            "prime_unit_cases": unit_rows, "relative_norm_cases": norm_rows,
            "positive_gram_scalar_example": {"N": 12, "q": [1, -2],
                "bernstein_coefficients": [str(b) for b in bernstein],
                "retained_additive_algebraic_cost": 1},
            "rational_derivative_correction_exact": True}


def filter_weights(n):
    """Exact integrated even interpolation; reverse to the t_r node order."""
    y = sp.Symbol("y")
    denominator = int(sp.ilcm(*range(1, 2*n, 2))) * math.factorial(2*n-2) if n > 1 else 1
    values = []
    for k in range(n):
        cardinal = sp.prod((n*n*y*y-h*h)/sp.Integer(k*k-h*h)
                           for h in range(n) if h != k)
        values.append(sp.integrate(sp.expand(cardinal), (y, 0, 1)))
    integers = [sp.cancel(denominator*v) for v in reversed(values)]
    assert all(w.is_Integer for w in integers)
    divisor = math.gcd(*(int(w) for w in integers))
    weights = [int(w)//divisor for w in integers]
    assert sum(values) == 1 and sum(weights) > 0
    return weights, denominator


def log_shifted_alpha(n, q, m, t):
    total = mp.mpf("0")
    for a, coefficient in zip(indices(n), q):
        theta = mp.pi*a/n
        log_factor = mp.fsum(
            mp.log(2*mp.sin(theta*(k+t)/m))
            + mp.log(2*mp.sin(theta*(k+1-t)/m)) for k in range(m))
        log_factor -= mp.log(2*mp.sin(mp.pi*t))
        total += a*coefficient*log_factor
    return total


def filter_checks():
    """Check exact quadrature cancellations and the unconditional uniform bound."""
    exact_rows, numerical_rows = [], []
    for n in range(1, 9):
        weights, denominator = filter_weights(n)
        nodes = [sp.Rational(r, 2*n) for r in range(1, n+1)]
        for ell in range(1, n):
            assert sum(w*sp.bernoulli(2*ell, t) for w, t in zip(weights, nodes)) == 0
        for ell in range(n):
            assert sum(w*(t-sp.Rational(1, 2))**(2*ell) for w, t in zip(weights, nodes)) == sp.Rational(sum(weights), (2*ell+1)*4**ell)
        if n in (2, 3, 4):
            assert weights == {2: [4, -1], 3: [11, -14, 13],
                               4: [920, -1908, 4392, -2459]}[n]
        first_bernoulli = sum(w*sp.bernoulli(2*n, t) for w, t in zip(weights, nodes))
        assert first_bernoulli != 0  # Only these finite rules are checked here.
        exact_rows.append({"n": n, "J": n-1, "weights": weights,
                           "weight_sum": sum(weights), "clearing_integer": str(denominator),
                           "first_unremoved_bernoulli_sum": str(first_bernoulli)})
    for conductor in (5, 8, 12, 17):
        aa, q = indices(conductor), direction(conductor)
        target = mp.fsum(b*mp.im(mp.polylog(2, mp.exp(2j*mp.pi*a/conductor)))/2
                         for a, b in zip(aa, q))
        mass = sum(a*abs(b) for a, b in zip(aa, q))
        for n in (1, 2, 3, 4, 6):
            weights, _ = filter_weights(n)
            for m in (1, 2, 8, 32):
                total = mp.fsum(w*log_shifted_alpha(conductor, q, m, mp.mpf(r)/(2*n))
                                for r, w in enumerate(weights, 1))
                error = abs(total + 2*conductor*m*sum(weights)*target/mp.pi)
                bound = mp.mpf(32)*mass*m*sum(abs(w) for w in weights)/(3*n*(4*m*m)**n)
                ratio = error/bound
                assert ratio < 1, (conductor, n, m, mp.nstr(ratio, 12))
                if n == 1:
                    assert abs(total-log_alpha(conductor, q, m)) < mp.mpf("1e-65")
                numerical_rows.append({"N": conductor, "q": q, "J": n-1, "m": m,
                                       "error_over_proved_bound": mp.nstr(ratio, 16)})
    return {"scope": "exact finite quadrature checks and non-interval diagnostics; no q assumed to be a zero relation",
            "decimal_digits": mp.mp.dps, "exact_weights": exact_rows,
            "uniform_remainder_cases": numerical_rows,
            "max_error_over_proved_bound": max(float(r["error_over_proved_bound"]) for r in numerical_rows)}


def growth_checks():
    """Finite checks of the uniform sign proof and exact shifted valuations."""
    x, j, m, r, lam, small_lam = sp.symbols("x j m r lam small_lam")
    nu = j*lam*m-m+sp.Rational(1, 2)+r
    d = (2*j-1)*m+sp.Rational(1, 2)+r
    assert sp.expand(3*nu-(lam+1)*d-(lam-2)*((j+1)*m-sp.Rational(1, 2)-r)) == 0
    assert sp.expand((small_lam+1)*nu-(lam+1)*nu.subs(lam, small_lam)
                     -(lam-small_lam)*((j+1)*m-sp.Rational(1, 2)-r)) == 0
    quadrature_rows, sign_rows, ideal_rows = [], [], []
    for n in range(1, 9):
        weights, _ = filter_weights(n)
        polynomial = sp.prod(x*x-k*k for k in range(n))
        assert sp.cancel(polynomial.subs(x, x+1)/polynomial
                         -(x+1)*(x+n)/(x*(x-n+1))) == 0
        integrals = [sp.integrate(sp.expand(x**(2*s)*polynomial), (x, 0, n)) for s in range(5)]
        assert all(value > 0 for value in integrals)
        errors = []
        for ell in range(n, n+9):
            error = sum(w*sp.Rational(k-n, 2*n)**(2*ell) for k, w in enumerate(weights, 1))
            error -= sp.Rational(sum(weights), (2*ell+1)*4**ell)
            assert error < 0
            errors.append(error)
        assert -errors[0] == sp.Rational(sum(weights), 4**n*n**(2*n+1))*integrals[0]
        quadrature_rows.append({"n": n, "tested_moment_orders": [n, n+8],
                                "first_error_exact": str(errors[0]),
                                "positive_integral_orders": [0, 4]})
    for conductor, q in ((5, [2, -1]), (8, [3, -1]), (8, [1, -1]),
                         (12, [5, -1]), (12, [1, -5]), (12, [-1, 5])):
        aa = indices(conductor)
        active = [(a, a*b) for a, b in zip(aa, q) if b]
        total, mass = sum(e for _, e in active), sum(abs(e) for _, e in active)
        if total:
            rho = max(sp.Rational(3*a, conductor+a) for a, _ in active)
            coefficient, dominant, expected_sign = mass, abs(total), -sp.sign(total)
        else:
            largest, leading = active[-1]
            rho = max(sp.Rational(a*(conductor+largest), largest*(conductor+a))
                      for a, _ in active[:-1])
            coefficient, dominant, expected_sign = mass-abs(leading), abs(leading), sp.sign(leading)
        threshold = 1
        while coefficient*rho**(2*threshold) > sp.Rational(dominant, 2):
            threshold += 1
        target = mp.fsum(b*mp.im(mp.polylog(2, mp.exp(2j*mp.pi*a/conductor)))/2
                         for a, b in zip(aa, q))
        for n in (threshold, threshold+2):
            weights, _ = filter_weights(n)
            for count in (1, 3, 12):
                value = mp.fsum(w*log_shifted_alpha(conductor, q, count, mp.mpf(k)/(2*n))
                                for k, w in enumerate(weights, 1))
                # Unconditional error: the actual volume term is retained.
                error = value+2*conductor*count*sum(weights)*target/mp.pi
                assert mp.sign(error) == int(expected_sign)
                sign_rows.append({"N": conductor, "q": q, "L0": threshold, "n": n,
                                  "m": count, "unconditional_error_sign": int(mp.sign(error))})

    def prime_cost(order, prime):
        factors = sp.factorint(order)
        return sp.Rational(1, sp.totient(order)) if len(factors) == 1 and prime in factors else sp.S.Zero

    def local_cost(conductor, n, count, q, weights, prime):
        order = 2*n*conductor*count
        cost = sp.S.Zero
        for a, b in zip(indices(conductor), q):
            for node, weight in enumerate(weights, 1):
                term = -prime_cost(2*n//math.gcd(2*n, node), prime)
                for k in range(count):
                    for shift in (node, 2*n-node):
                        exponent = a*(2*n*k+shift)
                        term += prime_cost(order//math.gcd(order, exponent), prime)
                cost += a*b*weight*term
        return cost

    for conductor in (4, 6, 8, 12):
        for n in (2, 4, 8):
            weights, _ = filter_weights(n)
            p = int(sp.nextprime(max(conductor, 2*n)))
            while p % (2*n) not in (1, 2*n-1):
                p = int(sp.nextprime(p))
            q = [1]*len(indices(conductor))
            base = local_cost(conductor, n, 1, q, weights, 2)
            exponent = sp.factorint(conductor)[2]
            odd = conductor//2**exponent
            power = n.bit_length()-1
            b2 = sum(w*sp.Rational(2)**(sp.factorint(node).get(2, 0)-power)
                     *(sp.Rational(int(node % odd == 0)+int((2*n-node) % odd == 0), 2**exponent)-1)
                     for node, w in enumerate(weights, 1))
            assert base == sum(indices(conductor))*b2
            for prime in sp.factorint(2*n*conductor*p):
                actual = local_cost(conductor, n, p, q, weights, prime)
                assert actual == (base if prime == 2 else 0)
            degree = int(sp.totient(2*n*conductor))//2
            norm_exponent = sp.cancel(degree*max(0, -base)*(p-1))
            assert norm_exponent.is_Integer
            ideal_rows.append({"N": conductor, "n": n, "p": p, "q": q,
                               "B2_exact": str(b2), "all_finite_costs_match_base": True,
                               "original_denominator_norm_power_of_2": str(norm_exponent),
                               "integral_after_reciprocal_if_needed": True})
    weights, _ = filter_weights(3)
    counterexample_cost = local_cost(8, 3, 7, [0, 1], weights, 7)
    assert counterexample_cost == -14
    assert int(sp.totient(336))//2*14 == 672
    mixed_base = [local_cost(4, 3, 1, [1], weights, ell) for ell in (2, 3)]
    assert mixed_base == [-sp.Rational(13, 2), 7]
    return {"scope": "finite exact identities and non-interval sign diagnostics; the all-parameter theorem is proved in the report",
            "decimal_digits": mp.mp.dps, "exact_quadrature_sign_cases": quadrature_rows,
            "uniform_sign_diagnostics": sign_rows, "dyadic_prime_ideal_cases": ideal_rows,
            "noncoprime_example": {"N": 8, "n": 3, "p": 7, "q": [0, 1],
                "normalized_7_valuation": str(counterexample_cost), "degree": 48,
                "denominator_norm_power_of_7": 672},
            "mixed_base_costs_N4_n3": [str(value) for value in mixed_base]}


def main():
    if not __debug__:
        raise RuntimeError("Run without -O; assertions are part of verification.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="Save to a NEW file; existing files are never overwritten.")
    selected = parser.add_mutually_exclusive_group()
    selected.add_argument("--arithmetic-only", action="store_true", help="Run only the later prime-unit/relative-norm checks.")
    selected.add_argument("--filter-only", action="store_true", help="Run only the same-conductor shifted-filter checks.")
    selected.add_argument("--growth-only", action="store_true", help="Run only the uniform-sign and shifted-ideal checks.")
    args = parser.parse_args()
    if args.output is not None and args.output.exists():
        parser.error("output exists; choose a new path or omit --output")
    mp.mp.dps = 80
    result = {"status": "finite_checks_passed_general_conjecture_unproved",
              "environment": {"python": platform.python_version(), "sympy": sp.__version__,
                              "mpmath": mp.__version__, "platform": platform.platform()}}
    if args.growth_only:
        result["growth_nonzero_and_ideals"] = growth_checks()
    elif args.filter_only:
        result["same_conductor_filter"] = filter_checks()
    elif args.arithmetic_only:
        result["later_arithmetic"] = arithmetic_checks()
    else:
        result.update(exact_symbolic=exact_checks(), exact_cyclotomic=cyclotomic_checks(),
                      numerical_diagnostics=numerical_checks(), later_arithmetic=arithmetic_checks(),
                      same_conductor_filter=filter_checks(), growth_nonzero_and_ideals=growth_checks())
    payload = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    if args.output is not None:
        with args.output.open("x", encoding="utf-8") as out:
            out.write(payload)
        print(json.dumps({"status": result["status"], "output": str(args.output),
                          "groups": list(result.keys())[2:]}, ensure_ascii=False))
    else:
        print(payload, end="")


if __name__ == "__main__":
    main()

