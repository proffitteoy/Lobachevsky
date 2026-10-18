#!/usr/bin/env python3
"""Exact bounded checks for the route-2 analytic refinements.

Python standard library only. Finite checks do not prove the all-order estimates.
The Catalan/pi/log(2) enclosure and exponential comparisons use rational
arithmetic; no floating-point predicate determines a PASS.
"""
from fractions import Fraction as F
from math import comb, factorial, ceil
from pathlib import Path
import argparse
import json
import platform


def determinant(matrix):
    a = [list(map(F, row)) for row in matrix]
    result = F(1)
    for k in range(len(a)):
        pivot = next((i for i in range(k, len(a)) if a[i][k]), None)
        if pivot is None:
            return F(0)
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            result = -result
        value = a[k][k]
        result *= value
        for i in range(k + 1, len(a)):
            multiple = a[i][k] / value
            for j in range(k + 1, len(a)):
                a[i][j] -= multiple * a[k][j]
            a[i][k] = F(0)
    return result


def solve(matrix, right):
    n = len(matrix)
    width = len(right[0])
    a = [list(map(F, matrix[i])) + list(map(F, right[i])) for i in range(n)]
    for k in range(n):
        pivot = next(i for i in range(k, n) if a[i][k])
        a[k], a[pivot] = a[pivot], a[k]
        value = a[k][k]
        a[k] = [v / value for v in a[k]]
        for i in range(n):
            if i != k:
                multiple = a[i][k]
                a[i] = [u - multiple * v for u, v in zip(a[i], a[k])]
    return [row[n:n + width] for row in a]


def poly_add(a, b):
    return [(a[i] if i < len(a) else F(0))
            + (b[i] if i < len(b) else F(0))
            for i in range(max(len(a), len(b)))]


def poly_multiply(a, b):
    c = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i + j] += x * y
    return c


def poly_eval(a, x):
    result = F(0)
    for coefficient in reversed(a):
        result = result * x + coefficient
    return result


def atan_bounds(x, terms):
    partial = sum(((-1) ** k * x ** (2*k + 1) / (2*k + 1)
                   for k in range(terms)), F(0))
    following = partial + (-1) ** terms * x ** (2*terms + 1) / (2*terms + 1)
    return min(partial, following), max(partial, following)


def constant_enclosure():
    a0, a1 = atan_bounds(F(1, 5), 24)
    b0, b1 = atan_bounds(F(1, 239), 8)
    pi_lower, pi_upper = 16*a0 - 4*b1, 16*a1 - 4*b0
    count = 1025
    g0 = sum((F((-1) ** k, (2*k + 1) ** 2) for k in range(count)), F(0))
    g1 = g0 + F((-1) ** count, (2*count + 1) ** 2)
    g_lower, g_upper = min(g0, g1), max(g0, g1)
    x, terms = F(1, 3), 24
    log_lower = 2*sum((x ** (2*k + 1)/(2*k + 1) for k in range(terms)), F(0))
    log_upper = log_lower + 2*x**(2*terms + 1)/((2*terms + 1)*(1 - x*x))
    lower = 4*log_lower + 16*g_lower/pi_upper
    upper = 4*log_upper + 16*g_upper/pi_lower
    decimal_lower, decimal_upper = F(743755, 100000), F(743757, 100000)
    assert decimal_lower < lower < upper < decimal_upper
    return decimal_lower, decimal_upper


def exponential_upper(x):
    assert x >= 0
    degree = max(60, ceil(2*x) + 60)
    term = total = F(1)
    for k in range(1, degree + 1):
        term *= x/k
        total += term
    next_term = term*x/(degree + 1)
    assert x/(degree + 2) < 1
    return total + next_term/(1 - x/(degree + 2))


def check_chebyshev():
    shifted_previous, shifted = [F(1)], [F(-1), F(2)]
    reverse_previous, reverse_current = [F(1)], [F(1), F(-1, 2)]
    cases = []
    for n in range(1, 9):
        if n > 1:
            following = poly_add(poly_multiply([F(-2), F(4)], shifted),
                                 [-v for v in shifted_previous])
            shifted_previous, shifted = shifted, following
            beta = F(1, 8) if n == 2 else F(1, 16)
            following_reverse = poly_add(
                poly_multiply([F(1), F(-1, 2)], reverse_current),
                poly_multiply([F(0), F(0), -beta], reverse_previous))
            reverse_previous, reverse_current = reverse_current, following_reverse
        reverse_chebyshev = list(reversed([v/F(2**(2*n - 1)) for v in shifted]))
        assert reverse_chebyshev == reverse_current
        for u in (F(2), F(3), F(5, 2)):
            x = 4*u/(u + 1)**2
            assert poly_eval(reverse_current, x) == (u**(2*n) + 1)/(u + 1)**(2*n)
        cases.append({"n": n, "reversed_chebyshev_identity": True,
                      "hyperbolic_product_rational_specializations": 3})
    return cases


def arcsine_moment(k):
    return F(comb(2*k, k), 4**k)


def check_arcsine(c_upper):
    cases = []
    for n in range(1, 5):
        indices = [(i, j) for i in range(n) for j in range(n)]
        internal = [[sum((coefficient * arcsine_moment(i+k+a) *
                         arcsine_moment(j+l+a)
                         for a, coefficient in enumerate((1, -2, 1))), F(0))
                     for k, l in indices] for i, j in indices]
        delta = determinant(internal)
        assert delta > 0
        full = F(2**n, 16**(n*(n + 1)//2))**(2*(n + 1))
        schur = full/delta
        assert schur*exponential_upper(c_upper*n*n) < 1
        cases.append({"n": n, "schur_determinant": str(schur),
                      "det_S_omega_less_than_exp_minus_C_n_squared": True,
                      "comparison_uses_C_upper": str(c_upper)})
    return cases


def inner(p, q, moment):
    return sum((a*b*moment(i+k, j+l) for (i, j), a in p.items()
                for (k, l), b in q.items()), F(0))


def check_reference():
    cases = []
    for M in (4, 8, 12):
        for n in (1, 2, 3):
            s = 2*n + 1
            moment = lambda i, j: F(1, (1 + M*i)*(1 + M*j))
            boundary = [{(0, 0): 1}]
            boundary += [{(j, 0): 1} for j in range(1, n + 1)]
            boundary += [{(0, j): 1} for j in range(1, n + 1)]
            internal = [{(i + 1, j + 1): 1, (i, j): -1}
                        for i in range(n) for j in range(n)]
            B = [[inner(p, q, moment) for q in boundary] for p in boundary]
            E = [[inner(p, q, moment) for q in internal] for p in boundary]
            D = [[inner(p, q, moment) for q in internal] for p in internal]
            solution = solve(D, list(map(list, zip(*E))))
            S = [[B[i][j] - sum((E[i][k]*solution[k][j] for k in range(n*n)), F(0))
                  for j in range(s)] for i in range(s)]
            C = [[F(1, 1 + M*(i+j)) for j in range(n + 1)]
                 for i in range(n + 1)]
            assert determinant(S)*determinant(D) == determinant(C)**(2*(n + 1))
            tau = F(1, 2*M*n + 1)*(F(1, 2*M*n + 1)
                  + 2*sum((F(1, 2*M*k + 1) for k in range(n)), F(0)))
            trace = sum((S[i][i] for i in range(s)), F(0))
            assert 0 < trace <= tau
            A, c0 = F(3, 2), F(5, 3)
            exact_bound = determinant([[A*S[i][j] + (c0 if i == j else 0)
                                       for j in range(s)] for i in range(s)])
            cheap_bound = (c0 + A*tau/s)**s
            assert c0**s < exact_bound <= cheap_bound
            cases.append({"M": M, "n": n, "schur_identity": True,
                          "trace": str(trace), "trace_upper": str(tau),
                          "exact_bound_below_rational_AMGM_bound": True})
    return cases


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    c_lower, c_upper = constant_enclosure()
    output = {
        "python_version": platform.python_version(),
        "arithmetic": "exact fractions; no floating-point PASS decisions",
        "scope": "bounded identity checks, not an all-order denominator theorem",
        "C_enclosure": {"lower": str(c_lower), "upper": str(c_upper),
                        "Catalan_terms": 1025, "Machin_atan_terms": [24, 8],
                        "log2_terms": 24},
        "chebyshev": check_chebyshev(),
        "arcsine": check_arcsine(c_upper),
        "reference": check_reference(),
    }
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(output, ensure_ascii=False, indent=2) + "\n",
                               encoding="utf-8")
    print(json.dumps({"passed": True, "chebyshev_orders": 8,
                      "rational_product_specializations": 24,
                      "arcsine_orders": 4, "reference_cases": 9,
                      "C_enclosure": [str(c_lower), str(c_upper)]},
                     ensure_ascii=False))


if __name__ == "__main__":
    main()
