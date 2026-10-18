"""Exact checks for REPORT_ZH.md; no prime scans or claim of full proof."""
from __future__ import annotations

import argparse
from fractions import Fraction as F
from itertools import combinations
from math import comb, factorial
from pathlib import Path
import json
import platform

import sympy as sp


def add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def mul(x, y):
    return (x[0] * y[0] + 3 * x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def scale(c, x):
    return (c * x[0], c * x[1])


def residue(x, p, root):
    def red(t):
        assert t.denominator % p
        return t.numerator * pow(t.denominator, -1, p) % p
    return (red(x[0]) + root * red(x[1])) % p


def serial(x):
    return [str(t) for t in x]


def main(output):
    assert __debug__, "Assertions are required"
    target = Path(output)
    if target.exists():
        raise FileExistsError("Refusing to overwrite an existing result")

    # A complete small rational-function identity, not just residues.
    t = sp.Symbol("t")
    L, a, b, s = 6, 4, 1, 2
    f = (-1) ** (s * b) * L**a * factorial(a) * sp.prod(t-i for i in range(1, b+1))**s
    f /= factorial(b)**s * sp.prod(t+L*j for j in range(a+1))
    weights = [comb(a, j) * comb(L*j+b, b)**s for j in range(a+1)]
    rhs = sum((-1)**j * weights[j] / (t+L*j) for j in range(a+1))
    assert sp.cancel(f-rhs) == 0
    for P in (sp.Integer(1), t, t*t):
        partial = sum((-1)**j * weights[j] * P.subs(t, -L*j) / (t+L*j) for j in range(a+1))
        assert sp.cancel(f*P-partial) == 0
        assert sp.cancel(sp.diff(f*P, t) + sum((-1)**j * weights[j] * P.subs(t, -L*j) / (t+L*j)**2 for j in range(a+1))) == 0

    # N12, q=(1,0), actual p=37,n=2 matrix from finite H2 tails.
    # Each pair stores x+y*sqrt(3). Both residue branches are checked.
    L, a, b, d, p = 6, 8, 2, 2, 37
    period = [(0, 0), (1, 0), (0, 1), (2, 0), (0, 1), (1, 0),
              (0, 0), (-1, 0), (0, -1), (-2, 0), (0, -1), (-1, 0)]
    tails = [(F(0), F(0))]
    running = tails[0]
    for k in range(1, L*a+1):
        running = add(running, scale(F(1, k*k), period[k % 12]))
        if k % L == 0:
            tails.append(running)
    weights = [comb(a, j) * comb(L*j+b, b)**2 for j in range(a+1)]
    moments = []
    for h in range(2*d-1):
        total = (F(0), F(0))
        for j in range(a+1):
            total = add(total, scale(weights[j] * (-L*j)**h, tails[j]))
        moments.append(total)
    determinant = add(mul(moments[0], moments[2]), scale(-1, mul(moments[1], moments[1])))
    cb = (F(0), F(0))
    for i, j in combinations(range(1, a+1), d):
        cb = add(cb, scale(weights[i] * weights[j] * L*L*(j-i)**2, mul(tails[i], tails[j])))
    assert determinant == cb

    roots = [15, 22]
    reductions = {}
    for root in roots:
        assert root*root % p == 3
        scaled = [residue(scale(p*p, moment), p, root) for moment in moments]
        expected = [sum(weights[j] * (-L*j)**h for j in (7, 8)) % p for h in range(3)]
        assert scaled == expected
        det_residue = (scaled[0]*scaled[2]-scaled[1]*scaled[1]) % p
        assert det_residue != 0
        assert residue(scale(p**4, determinant), p, root) == det_residue
        reductions[str(root)] = {"scaled_hankel_moments": scaled, "p4_det_residue": det_residue, "valuation": -4}

    # Fixed direct half-grid coefficient identity and Cauchy rank.
    m = 7
    C = sp.Matrix(m, m, lambda i, j: 0 if i == j else sp.Rational((-1)**i-(-1)**j, L*(j-i)))
    even, odd = list(range(0, m, 2)), list(range(1, m, 2))
    X = C.extract(even, odd)
    assert C.extract(even, even).is_zero_matrix
    assert C.extract(odd, odd).is_zero_matrix
    assert X.rank() == len(odd)
    assert C.rank() == 2*len(odd)
    for i in range(m):
        for j in range(i+1, m):
            # 1/[(k+Li)(k+Lj)] partial fractions give exactly this eta coefficient.
            assert C[i, j] == sp.Rational((-1)**i, L*(j-i))-sp.Rational((-1)**j, L*(j-i))

    exp_partial = sum(F(4**k, factorial(k)) for k in range(8))
    rational_margin = exp_partial-F(3125, 64)
    assert rational_margin > 0
    assert F(32, 27)-F(9, 8) == F(13, 216)

    result = {
        "scope": "Exact finite checks only; all-parameter proofs are in REPORT_ZH.md",
        "python": platform.python_version(), "sympy": sp.__version__,
        "partial_fraction_polynomial_degrees_checked": [0, 1, 2],
        "nonzero_example": {"M": 12, "q": [1, 0], "A_B_C_s": [4, 1, 1, 2], "p": p, "n": 2,
                            "active_nodes": [7, 8], "moments": [serial(x) for x in moments],
                            "determinant": serial(determinant), "cauchy_binet_exact": True, "branches": reductions},
        "half_grid": {"m": m, "cross_block_rank": X.rank(), "full_coefficient_rank": C.rank(), "max_isotropic_dimension": 4},
        "rational_exponential_margin": str(rational_margin), "N12_eta_zero_contradiction_margin": "13/216",
    }
    target.write_text(json.dumps(result, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    print(json.dumps({"passed": True, "output": str(target), "p37_branches": reductions, "rational_margin": str(rational_margin)}, ensure_ascii=False))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    main(args.output)
