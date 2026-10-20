#!/usr/bin/env python3
"""Exact regressions for the continued route-7 multicusp calculations.

Only fractions and integer arithmetic are used.  These finite regressions audit
the formulas; the all-parameter proofs are in the companion Markdown report.
"""
from fractions import Fraction as Q
from functools import lru_cache
from math import gcd, lcm
import json
from pathlib import Path


def primitive_half(n):
    return tuple(b for b in range(1, (n + 1) // 2) if gcd(b, n) == 1)


def frac(x):
    return x - x.numerator // x.denominator


def b2(x):
    x = frac(Q(x))
    return x*x - x + Q(1, 6)


def b3(x):
    x = frac(Q(x))
    return x*x*x - Q(3, 2)*x*x + Q(1, 2)*x


@lru_cache(None)
def j_integer(n, c, a, b):
    assert c > 0 and gcd(a, c) == 1
    ans = 0
    for j in range(1, (c + 1)//2):
        r = (a*j) % c
        eps, k = (1, r) if 2*r < c else (-1, c-r)
        weight = 1 if c % 2 else c-2*j
        ans += (-1)**(j+1)*weight*eps*(min(b*c, k*n)-2*b*k)
    return ans


def alpha_min(n, c, a, b):
    if c < 0:
        c, a = -c, -a
    a %= c
    return Q(j_integer(n, c, a, b), n*c*(1 if c % 2 else c))


def alpha_bernoulli(n, c, a, b):
    """Independent un-folded B2 formula; no min or signed residue reduction."""
    ans = Q(0)
    for j in range(1, (c + 1)//2):
        weight = Q(1) if c % 2 else 1-Q(2*j, c)
        ans += Q((-1)**(j+1), 2)*weight*(
            b2(Q(b, n)-Q(a*j, c))-b2(Q(b, n)+Q(a*j, c)))
    return ans


def mm(g, h):
    a, b, c, d = g
    A, B, C, D = h
    return (a*A+b*C, a*B+b*D, c*A+d*C, c*B+d*D)


def inv(g):
    a, b, c, d = g
    return (d, -b, -c, a)


def det(g):
    a, b, c, d = g
    return a*d-b*c


def poly_slash(p, g):
    u, v = p
    a, b, c, d = g
    return (u*a+v*c, u*b+v*d)


def padd(p, q):
    return tuple(a+b for a, b in zip(p, q))


def pscale(k, p):
    return tuple(k*a for a in p)


def source_character(n, g):
    a, b, c, d = g
    assert n % 2 == 0 and (a-1) % n == (d-1) % n == c % n == 0
    return (-1)**((c//n) % 2)


def cocycle(n, g, basis_b, character=1):
    a, b, c, d = g
    assert det(g) == 1
    if c == 0:
        assert a == d == 1
        return (Q(0), Q(0))
    u = alpha_min(n, c, a, basis_b)
    v = alpha_min(n, c, d, basis_b)
    return (c*u, d*u+character*v)


def main():
    counters = {}
    checks = 0
    for n in (3, 4, 5, 6, 8, 9, 10, 12, 16):
        cs = {1, 3, 5, 7, 9, 11, 2*n, 4*n, 6*n}
        if n % 2 == 0:
            cs.add(n)
        for c in sorted(cs):
            for a in range(1, c+1):
                if gcd(a, c) != 1:
                    continue
                for b in primitive_half(n):
                    x = alpha_min(n, c, a, b)
                    assert x == alpha_bernoulli(n, c, a, b), (n, c, a, b)
                    assert alpha_min(n, c, -a, b) == -x
                    assert alpha_min(n, c, a+c, b) == x
                    checks += 1
    counters['integer_J_vs_independent_Bernoulli'] = checks

    # Exact Bernoulli distribution producing the quadratic cusp coefficient.
    checks = 0
    for n in range(3, 19):
        for c in range(2, 4*n+1, 2):
            for b in primitive_half(n):
                left = sum(((-1)**j)*b3(Q(b, n)+Q(j, c)) for j in range(c))
                right = Q(4, c*c)*(b3(Q(c*b, 2*n))-b3(Q(c*b, 2*n)+Q(1, 2)))
                assert left == right, (n, c, b)
                checks += 1
    counters['quadratic_B3_distribution'] = checks

    # General additive cocycle on the original safe group Gamma_1(M).
    checks = 0
    t = (1, 1, 0, 1)
    for n in (3, 4, 5, 8, 12):
        m = lcm(4, 2*n)
        u = (1, 0, m, 1)
        a = 1+m
        c = m*(m+2)
        v = (a, 1, c, a)
        gs = [t, inv(t), u, inv(u), v, inv(v), mm(t, u)]
        for g in gs:
            for h in gs:
                gh = mm(g, h)
                for b in primitive_half(n):
                    expected = padd(poly_slash(cocycle(n, g, b), h), cocycle(n, h, b))
                    assert cocycle(n, gh, b) == expected, (n, g, h, b)
                    checks += 1
    counters['full_additive_cocycle_compositions'] = checks

    # Twisted half-level formula, proved separately through the lattice source.
    checks = 0
    for n in (4, 6, 8, 10, 12, 16):
        u = (1, 0, n, 1)
        gs = [t, inv(t), u, inv(u), mm(t, u), mm(u, t), mm(mm(u, t), u)]
        for b in primitive_half(n):
            assert alpha_min(n, n, 1, b) == Q(n-2*b, 2*n*n)
            assert cocycle(n, u, b, -1) == (Q(n-2*b, 2*n), Q(0))
        for g in gs:
            cg = source_character(n, g)
            for h in gs:
                ch = source_character(n, h)
                gh = mm(g, h)
                assert source_character(n, gh) == cg*ch
                for b in primitive_half(n):
                    expected = padd(poly_slash(cocycle(n, g, b, cg), h),
                                    pscale(cg, cocycle(n, h, b, ch)))
                    assert cocycle(n, gh, b, cg*ch) == expected, (n, g, h, b)
                    checks += 1
    counters['half_level_twisted_cocycle_compositions'] = checks

    # All-direction same-level neutral repair when N has an odd factor.
    neutral_examples = []
    checks = 0
    for n_total in (12, 20, 24, 28, 36, 40, 44, 48, 52, 56, 60, 72, 80, 84):
        n = n_total & -n_total
        d = n_total//n
        assert n >= 4 and d > 1 and d % 2 == 1
        w = {b: 0 for b in range(1, n_total//2, 2)}
        def add_frequency(a, coeff):
            a %= n_total
            if a > n_total//2:
                a, coeff = n_total-a, -coeff
            assert 0 < a < n_total//2 and a % 2 == 1
            w[a] += coeff
        for r in range(d):
            add_frequency(1+n*r, d)
        add_frequency(d, -1)
        delta = d*(n-2)*(d-1)
        ell = sum((n_total-2*b)*v for b, v in w.items())
        assert ell == delta
        assert w[d] == d*(int(d % n == 1)-int(d % n == n-1))-1
        assert w[d] != 0 and gcd(d, n_total) > 1
        alpha_w = sum(v*alpha_min(n_total, n_total, 1, b) for b, v in w.items())
        assert alpha_w == Q(delta, 2*n_total*n_total)
        for b0 in primitive_half(n_total):
            ell_c = n_total-2*b0
            cstar = {b: delta*int(b == b0)-ell_c*v for b, v in w.items()}
            assert sum((n_total-2*b)*v for b, v in cstar.items()) == 0
            assert sum(v*alpha_min(n_total, n_total, 1, b) for b, v in cstar.items()) == 0
            assert cstar[d] != 0
            checks += 1
        neutral_examples.append({'N': n_total, 'n': n, 'd': d, 'Delta': delta,
                                 'nonprimitive_frequency': d, 'its_coefficient': w[d]})
    counters['same_level_neutral_repair_primitive_directions'] = checks

    # Direction-specific real matrices and exact Ford tangencies.
    gamma = (241, 220, 264, 241)
    u12, u24 = (1, 0, 12, 1), (1, 0, 24, 1)
    gamma0 = mm(mm(inv(t), gamma), inv(t))
    pnew = mm(gamma0, u24)
    qnew = mm(mm(inv(u12), t), u12)
    assert gamma0 == (-23, 2, 264, -23)
    assert pnew == (25, 2, -288, -23)
    assert qnew == (13, 1, -144, -11)
    assert pnew == mm(qnew, qnew)
    assert det(gamma) == det(gamma0) == det(pnew) == det(qnew) == 1
    assert Q(23, 264)-Q(1, 264) == Q(1, 12)
    assert Q(1, 24)+Q(1, 24) == Q(1, 12)
    assert Q(-1, 2) < Q(-23, 264) < Q(-1, 12)
    for g in (gamma, gamma0, pnew, qnew):
        a, b, c, d = g
        assert c % 24 == (a-1) % 12 == (d-1) % 12 == 0
        p1, p5 = cocycle(12, g, 1), cocycle(12, g, 5)
        assert padd(p1, pscale(-5, p5)) == (0, 0)
    basis_alpha = [str(alpha_min(12, 264, 241, b)) for b in (1, 5)]
    assert basis_alpha == ['-5/132', '-1/132']
    evidence = {
        'status': 'PASS',
        'method': 'exact integer and Fraction arithmetic; finite regression, not a replacement for proof',
        'counts': counters,
        'N12_direction': [1, -5],
        'gamma': gamma,
        'gamma0': gamma0,
        'new_parabolic_width_2': pnew,
        'new_parabolic_width_1': qnew,
        'alpha_gamma_basis': basis_alpha,
        'alpha_half_level_basis': [str(alpha_min(12, 12, 1, b)) for b in (1, 5)],
        'J_gamma_basis': [j_integer(12, 264, 241, b) for b in (1, 5)],
        'new_cusp': '-1/12',
        'new_cusp_branch_under_relation': '-H',
        'all_direction_neutral_repairs': neutral_examples,
    }
    path = Path(__file__).with_name('MULTICUSP_EXACT_CHECKS.json')
    path.write_text(json.dumps(evidence, ensure_ascii=False, indent=2)+'\n')
    print(json.dumps(evidence, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
