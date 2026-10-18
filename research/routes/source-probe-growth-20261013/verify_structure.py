"""Exact transcription checks; does not evaluate any connection seed."""

from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from math import comb
from pathlib import Path
import argparse
import json
import platform

import sympy as sp


def spectrum(roots):
    """Group affine exponents a*xi+b modulo integer constants, generically."""
    result = Counter()
    for a, b, multiplicity in roots:
        result[(F(a), F(b) % 1)] += multiplicity
    return result


def direct_sum(*blocks):
    return Counter({key: max(block[key] for block in blocks)
                    for key in set().union(*(set(b) for b in blocks))})


def frobenius_prefix(entries, residue_entries, dimension, active_rows, count=27):
    """Four exact E seeds via the actual connection's polynomial clearing."""
    z, t = sp.symbols("z t")
    cubic = 1 - 385277200*z + 707092545536*z**2 - 17592186044416*z**3
    clearing = z*(1 - 16*z)*cubic
    q_poly = sp.Poly((1 - t)*cubic.subs(z, (1 - t)/16), t)
    q = [F(q_poly.nth(j)) for j in range(5)]
    q0 = q[0]
    q = [value/q0 for value in q]
    blocks = [{} for _ in range(5)]
    for row, column, value in entries:
        # d/dt = -(1/16)d/dz; t*q(t)*A_t = -clearing(z)*A_z.
        polynomial = sp.Poly(sp.cancel(-clearing*value), z)
        if polynomial.degree() > 4:
            raise AssertionError("actual polynomial clearing degree exceeds four")
        coefficients = [F(0) for _ in range(5)]
        for (power,), coefficient in polynomial.terms():
            scale = F(coefficient)/(16**power*q0)
            for j in range(power + 1):
                coefficients[j] += scale*comb(power, j)*(-1)**j
        for j, coefficient in enumerate(coefficients):
            if coefficient:
                blocks[j][row, column] = coefficient
    residue = {key: F(value) for key, value in residue_entries.items()}
    if blocks[0] != residue:
        raise AssertionError("cleared constant matrix differs from the residue")
    sparse_blocks = [[(row, column, value) for (row, column), value in block.items()]
                     for block in blocks]
    width = len(active_rows)
    seed = [[F(int(row == index)) for index in active_rows]
            for row in range(dimension)]
    coefficients = [seed]
    exponent = F(-33, 2)
    for n in range(1, count):
        rhs = [[F(0) for _ in range(width)] for _ in range(dimension)]
        for j in range(1, min(4, n) + 1):
            previous = coefficients[n-j]
            for row, column, value in sparse_blocks[j]:
                for index in range(width):
                    rhs[row][index] += value*previous[column][index]
            factor = (exponent + n - j)*q[j]
            for row in range(dimension):
                for index in range(width):
                    rhs[row][index] -= factor*previous[row][index]
        current = [[value/(exponent+n) for value in row] for row in rhs]
        for row, column, value in sparse_blocks[0]:
            factor = value/(n*(exponent+n))
            for index in range(width):
                current[row][index] += factor*rhs[column][index]
        coefficients.append(current)
    # Keep the original -M^(2d) factor: M=3,d=2 gives -81*state[12].
    scalar = [[-81*value for value in coefficient[12]] for coefficient in coefficients]
    return scalar, q, [len(block) for block in blocks]


def run():
    x, v, xi, t, w = sp.symbols("x v xi t w")
    root = Path(__file__).resolve().parents[3]
    checks = []

    def check(name, condition):
        if not condition:
            raise AssertionError(name)
        checks.append(name)

    source_q = (x + 1)**12 * (x + 2)**4 * (
        (2*x + 1)**2 - xi**2) * ((2*x + 2)**2 - xi**2)
    source_indicial = v**12 * (v + 1)**4 * (
        2*v - xi) * (2*v + xi) * (2*v - xi - 1) * (2*v + xi - 1)
    check("source_indicial_identity", sp.expand(
        source_q.subs(x, v - 1) - source_indicial) == 0)
    moment_q = x**2 * (x + 1)**12 * (x + 2)**5 * (4*x + 7) * (4*x + 9) / 16
    moment_indicial = v**12 * (v - 1)**2 * (v + 1)**5 * (4*v + 3) * (4*v + 5) / 16
    check("moment_indicial_identity", sp.expand(
        moment_q.subs(x, v - 1) - moment_indicial) == 0)

    locations = [(F(1), F(0)), (F(-1), F(1))]
    source_blocks = []
    for a, b in locations:
        roots = [(0, 0, 12), (0, -1, 4)]
        for sign in (-1, 1):
            roots.extend([(sign*a/2, sign*b/2, 1),
                          (sign*a/2, (1 + sign*b)/2, 1)])
        product = sp.prod((v - sp.Rational(aa.numerator, aa.denominator)*xi
                           - sp.Rational(bb.numerator, bb.denominator))**m
                          for aa, bb, m in [(F(aa), F(bb), m) for aa, bb, m in roots])
        eta = sp.Rational(a.numerator, a.denominator)*xi + sp.Rational(b.numerator, b.denominator)
        check(f"source_roots_{a}_{b}", sp.expand(
            16*product - source_indicial.subs(xi, eta)) == 0)
        source_blocks.append(Counter({key: 2*n for key, n in spectrum(roots).items()}))
    source = direct_sum(*source_blocks, Counter({(F(0), F(0)): 1}))

    euler_roots = [(0, 0, 6), (0, -1, 26), (0, -2, 4),
                   (0, F(-1, 2), 1), (0, -1, 1)]
    euler_roots += [(0, -F(4+n, 4), 1) for n in range(6)]
    q_star = x**6 * (x + 1)**26 * (x + 2)**4 * (2*x + 1) * (2*x + 2)
    q_star *= sp.prod(4*x + 4 + n for n in range(6))
    for a, b in locations:
        eta = sp.Rational(a.numerator, a.denominator)*xi + sp.Rational(b.numerator, b.denominator)
        q_star *= ((2*x + 1)**2 - eta**2)**2 * ((2*x + 2)**2 - eta**2)**2
        for offset in (1, 2):
            for sign in (-1, 1):
                euler_roots.append((sign*a/2, (-offset + sign*b)/2, 2))
    euler_product = sp.prod((x - sp.Rational(F(a).numerator, F(a).denominator)*xi
                             - sp.Rational(F(b).numerator, F(b).denominator))**m
                            for a, b, m in euler_roots)
    check("euler_factor_identity", sp.cancel(q_star / euler_product) == 2**30)
    check("euler_degree_60", sum(m for _, _, m in euler_roots) == 60)
    euler = spectrum(euler_roots)
    moment = spectrum([(0, 1, 6), (0, 0, 36), (0, -1, 15),
                       (0, F(-3, 4), 3), (0, F(-5, 4), 3)])
    # The three successive invariant layers add upper bounds on Jordan lengths.
    b_bound = source + euler + moment
    expected = {(F(0), F(0)): 128, (F(0), F(1, 2)): 2,
                (F(0), F(1, 4)): 4, (F(0), F(3, 4)): 5}
    expected.update({(F(a, 2), F(b, 2)): 6 for a in (-1, 1) for b in (0, 1)})
    check("generic_B_Jordan_bounds", b_bound == Counter(expected))
    b2_bound = Counter()
    for (a, b), n in b_bound.items():
        key = (2*a, 2*b % 1)
        b2_bound[key] = max(b2_bound[key], n)
    check("B_squared_bounds", b2_bound == Counter({(F(0), F(0)): 128,
          (F(0), F(1, 2)): 5, (F(1), F(0)): 6, (F(-1), F(0)): 6}))
    check("realization_dimension_865", 2*2*20 + 2 + 12*60 + 3*21 == 865)
    check("recurrence_degree_145", sum(b2_bound.values()) == 145)

    recurrence = (x - 1)**128 * (x + 1)**5 * (x - w)**6 * (x - 1/w)**6
    denominator = (1 - t)**128 * (1 + t)**5 * (1 - w*t)**6 * (1 - t/w)**6
    check("reversed_polynomial", sp.cancel(t**145 * recurrence.subs(x, 1/t) / denominator) == 1)
    check("recurrence_constant_one", sp.simplify(recurrence.subs(x, 0)) == 1)
    # Independent coefficient expansion of the inverse denominator through t^12.
    for m in range(13):
        coeffs = Counter()
        for j in range(m + 1):
            fixed = sum((-1)**ell * comb(ell + 4, 4) * comb(j - ell + 127, 127)
                        for ell in range(j + 1))
            for b in range(m - j + 1):
                c = m - j - b
                coeffs[b-c] += fixed * comb(b+5, 5) * comb(c+5, 5)
        coeffs = {n: value for n, value in coeffs.items() if value}
        check(f"support_and_top_m_{m}", min(coeffs) >= -m and max(coeffs) <= m
              and coeffs[m] == comb(m+5, 5) and coeffs[-m] == comb(m+5, 5))

    # Raw-source asymptotic Vandermonde leading coefficients, a separate check.
    X, u = sp.symbols("X u")
    polynomials = [sp.Integer(1)]
    logarithms = [sp.Integer(0)]
    for n in range(1, 9):
        bernoulli = sp.expand(sp.bernoulli(n+1, 1+u) + sp.bernoulli(n+1, 1-u)
                              - 2*sp.bernoulli(n+1, 1))
        logarithms.append(sp.expand((-1)**(n+1)*(6-sp.Rational(1, 2)**n)
                                    * bernoulli / (n*(n+1))).subs(u**2, X))
        polynomials.append(sp.expand(sum(j*logarithms[j]*polynomials[n-j]
                                         for j in range(1, n+1))/n))
        check(f"raw_asymptotic_leading_{n}", sp.Poly(polynomials[n], X).degree() == n
              and sp.Poly(polynomials[n], X).LC() == sp.Rational(11, 2)**n/sp.factorial(n))

    # Read the existing actual 188-dimensional full connection without rewriting it.
    export = "research/structural-period/global-transport-20261002/lobachevsky-full-source-closure-20261002/full-companion-M3-d2.json"
    data = json.loads((root/export).read_text(encoding="utf-8"))
    z = sp.Symbol("z")
    residue_entries = {}
    connection_entries = []
    for row, column, value in data["nonzero_entries"]:
        expression = sp.sympify(value, locals={"z": z})
        connection_entries.append((row, column, expression))
        numerator, divisor = sp.fraction(expression)
        if divisor.subs(z, sp.Rational(1, 16)) == 0:
            derivative = sp.diff(divisor, z).subs(z, sp.Rational(1, 16))
            if derivative == 0:
                raise AssertionError("export has a nonsimple displayed 1/16 pole")
            entry = numerator.subs(z, sp.Rational(1, 16)) / derivative
            if entry:
                residue_entries[(row, column)] = entry
    dimension = data["metadata"]["total_dimension"]
    residue = sp.SparseMatrix(dimension, dimension, residue_entries)
    active_rows = sorted({row for row, _ in residue_entries})
    check("actual_export_dimension_188", dimension == 188)
    check("actual_16_residue_four_rows", len(active_rows) == 4)
    check("actual_16_residue_square", residue*residue == -sp.Rational(33, 2)*residue)
    check("actual_16_residue_rank_four", residue.extract(active_rows, active_rows)
          == -sp.Rational(33, 2)*sp.eye(4))

    companion_path = "research/structural-period/global-transport-20261002/lobachevsky-actual-saddle-transport-20261002/companion_d2.json"
    companion = json.loads((root/companion_path).read_text(encoding="utf-8"))
    q_shift = sum(sp.Rational(value)*x**j
                  for j, value in enumerate(companion["q_coefficients"]))
    check("actual_moment_origin_indicial", sp.expand(q_shift - moment_indicial.subs(v, x)) == 0)
    p_matrix = sum((sp.Matrix([[sp.Rational(value) for value in row] for row in block])*x**j
                    for j, block in enumerate(companion["P_coefficients"])), sp.zeros(3))
    expected_determinant = 256*x**18*(x+1)**17*(x+2)**2*(2*x+1)**2*(2*x+3)**14
    expected_determinant *= (4*x+3)**3*(4*x+5)**3*(4*x+7)**2*(4*x+9)**2
    check("actual_moment_infinity_indicial", sp.expand(p_matrix.det(method="domain-ge")
                                                     - expected_determinant) == 0)
    euler_alphas = sorted({F(chain["alpha"]) for chain in data["metadata"]["Euler_chains"]})
    check("actual_euler_exponents", euler_alphas == [F(-1), F(-5, 6), F(-2, 3),
                                                   F(-1, 3), F(-1, 6), F(0)])
    transfer_path = "research/structural-period/global-transport-20261002/lobachevsky-actual-saddle-transport-20261002/exact_transfer.json"
    transfer = json.loads((root/transfer_path).read_text(encoding="utf-8"))
    q8_shift = (x-1)**2*(x+1)**17*(4*x+3)*(4*x+5)/16
    check("actual_d8_d2_moment_Q_intertwiner",
          sp.expand(q_shift*(x+1)**12 - x**12*q8_shift) == 0)
    a0 = sp.Matrix([[sp.sympify(value, locals={"k": x}) for value in row]
                     for row in transfer["A0"]])
    p8 = a0*((x+1)/(x+2))**16*q8_shift.subs(x, x+1)
    check("actual_d8_d2_moment_P_same", all(sp.cancel(value) == 0 for value in p8-p_matrix))
    def source_polynomials(d):
        q = (x+1)**12*(x+2)**(2*d)*((2*x+1)**2-xi**2)*((2*x+2)**2-xi**2)
        p = sp.prod(4*x+j for j in range(2, 6))*(x+1)**(2*d)*((x+1)**2-xi**2)**6
        return q, p
    qs2, ps2 = source_polynomials(2)
    qs8, ps8 = source_polynomials(8)
    check("d8_d2_source_right_factor", sp.expand(qs8-qs2*(x+2)**12) == 0
          and sp.expand(ps8-ps2*(x+1)**12) == 0)
    leading_factor = sp.prod(sp.Rational(29, 2)-j for j in range(12))
    check("d8_d2_half_integer_leading_factor", leading_factor == sp.Rational(412685556908625, 4096))
    # Maximize the proven Wronskian bound for all 1 <= e <= min(r,4), r <= 188.
    # It is enough to compare constant, L and s coefficients on both branches.
    for r in range(1, 189):
        for e in range(1, min(r, 4) + 1):
            for branch in (0, 1):
                constant = F(5*r, 4) + 3*branch*(r-3) + e*(r-e-F(3, 2)) - 1
                if not (r <= 188 and 3*branch+e <= 7 and constant <= 1519):
                    raise AssertionError("Wronskian uniform bound")
    check("finite_zero_bound_188L_7s_1519", True)
    scalar, q_coefficients, block_sizes = frobenius_prefix(
        connection_entries, residue_entries, dimension, active_rows)
    check("actual_scalar_no_half_terms_below_5_over_2",
          all(value == 0 for row in scalar[:19] for value in row))
    scalar_matrix = sp.Matrix(scalar[19:])
    _, independent_rows = scalar_matrix.T.rref()
    scalar_rank = len(independent_rows)
    # This records only a certified lower bound; it makes no minimal-operator claim.
    check("actual_scalar_E_seed_nonzero", scalar_rank > 0)
    inputs = [
        "research/routes/source-probe-growth-20261013/verify_structure.py",
        "research/structural-period/global-transport-20261002/lobachevsky-full-source-closure-20261002/ACTUAL_FULL_SOURCE_CLOSURE.md",
        "research/structural-period/source-retraction-20261004/PROOF_ZH.md",
        "research/routes/source-probe-growth-20261013/PROOF_DRAFT_ZH.md",
        "research/routes/source-origin-repair-20261013/PROOF_DRAFT_ZH.md",
        export,
        companion_path,
        transfer_path,
    ]
    return {"status": "passed", "python": platform.python_version(), "sympy": sp.__version__,
            "checks": checks, "check_count": len(checks), "realization_dimension": 865,
            "recurrence_order": 145, "edge_polynomial_degree_bound": 5,
            "source_sha256": {p: sha256((root/p).read_bytes()).hexdigest() for p in inputs},
            "actual_export_residue": {"dimension": dimension, "rank": 4,
                                      "eigenvalue": "-33/2",
                                      "nonzero_entries": len(residue_entries),
                                      "trace": str(sp.trace(residue)),
                                      "active_rows_zero_based": active_rows},
            "actual_local_frobenius": {"state_exponent": "-33/2", "state_terms": len(scalar),
                                        "scalar_output": "-81*state[12] = -M^4 theta^4 U_2 (M=3)",
                                        "scalar_start_exponent": "5/2",
                                        "seed_rows_zero_based": active_rows,
                                        "q_coefficients_constant_one": [str(value) for value in q_coefficients],
                                        "polynomial_matrix_nonzero_counts": block_sizes,
                                        "scalar_prefix_rank_lower_bound": scalar_rank,
                                        "independent_scalar_indices_from_5_over_2": list(independent_rows),
                                        "scalar_coefficients_from_5_over_2": [[str(value) for value in row]
                                                                              for row in scalar[19:]]},
            "finite_zero_test": {"M": 3, "d": 2, "last_scalar_index": "188*L + 7*s + 1519",
                                 "last_state_index": "188*L + 7*s + 1538",
                                 "scope": "Checks the arithmetic inputs and bound; the all-order implication uses PROOF_DRAFT_ZH.md section 6.3."},
            "d8_d2_intertwiner": {"operator": "(theta+1)^12",
                                   "scalar_leading_factor": str(leading_factor),
                                   "scope": "Exact source and moment identities. Pure-half-integer normalization and full forcing are proved in PROOF_DRAFT_ZH.md section 6.4; no B pairing is evaluated."},
            "scope": "Exact factors, generic Jordan upper bounds, recurrence transcription, finite coefficient checks, actual M=3,d=2 residues and local Frobenius seeds, and arithmetic inputs to a finite zero test. No full 865x865 matrix, global connection pairing, period-preserving annihilator, arithmetic budget or conjecture proof is certified."}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = run()
    if args.output:
        if args.output.exists():
            raise SystemExit(f"Refusing to overwrite existing evidence: {args.output}")
        args.output.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({key: result[key] for key in ("status", "check_count", "recurrence_order", "edge_polynomial_degree_bound")}, ensure_ascii=False))
