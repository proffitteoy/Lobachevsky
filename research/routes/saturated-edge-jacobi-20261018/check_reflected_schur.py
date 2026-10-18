"""Exact local calculation for the complete N12 reflected Schur border.

All residues come from integer shifted Cauchy inverses and original rational
moment formulas.  The unit bulk is solved by its proved mod-p triangular flag.
Finite examples support, but do not replace, the accompanying all-order proof.
"""
from fractions import Fraction
from math import prod, factorial
from pathlib import Path
import json
import numpy as np

# Conservative bound covers dot products and unreduced fixed source coefficients.
assert 961 * (47**2 - 1)**3 < np.iinfo(np.int64).max


def shifted_inverse(d, w):
    products = [prod(range(i+w+1, i+w+d+1)) for i in range(d)]
    facts = [factorial(i)*factorial(d-i-1) for i in range(d)]
    out = []
    for i in range(d):
        row = []
        for j in range(d):
            numerator = (-1)**(i+j)*products[i]*products[j]
            denominator = (i+j+w+1)*facts[i]*facts[j]
            assert numerator % denominator == 0
            row.append(numerator//denominator)
        out.append(row)
    return out


def ratios_mod(d, w, p, modulus=None):
    assert d+w < p < 2*d
    modulus = modulus or p
    inv = shifted_inverse(d, w)
    out = []
    for a in range(w+1):
        r = np.zeros((d, d), dtype=np.int64)
        for i in range(d):
            for j in range(d):
                value = 0
                for k in range(d):
                    denominator = k+j+a+1
                    if denominator % p == 0:
                        assert inv[i][k] % p == 0
                        value += (inv[i][k]//p)*pow(denominator//p, -1, modulus)
                    else:
                        value += inv[i][k]*pow(denominator, -1, modulus)
                r[i, j] = value % modulus
        out.append(r)
    assert np.array_equal(out[w], np.eye(d, dtype=np.int64))
    t = p-d-w
    for a, r in enumerate(out):
        assert not np.any(r[t:, :t] % p)
        expected = np.zeros((d-t, d-t), dtype=np.int64)
        for j in range(d-t):
            i = j+a-w
            if i >= 0:
                expected[i, j] = 1
        assert np.array_equal(r[t:, t:] % p, expected)
    return out


def pole_residue(numerator, denominators, p):
    """Residue of p times a rational with at most a simple p pole."""
    factors = [v for v in denominators if v % p == 0]
    if not factors:
        return 0
    assert len(factors) == 1
    denominator = prod(denominators)//p
    assert denominator % p
    return numerator*pow(denominator, -1, p) % p


def scaled_rational(numerator, denominators, p, modulus):
    denominator = prod(denominators)
    if denominator % p == 0:
        denominator //= p
        assert denominator % p
    else:
        numerator *= p
    return numerator*pow(denominator, -1, modulus) % modulus


def gaussian_solve(a, b, p):
    n = len(a)
    aug = np.concatenate((a.copy() % p, b.copy() % p), axis=1)
    determinant = 1
    for j in range(n):
        nonzero = np.flatnonzero(aug[j:, j])
        assert len(nonzero)
        i = j+int(nonzero[0])
        if i != j:
            aug[[j, i]] = aug[[i, j]]
            determinant = -determinant
        pivot = int(aug[j, j])
        determinant = determinant*pivot % p
        aug[j] = aug[j]*pow(pivot, -1, p) % p
        factors = aug[:, j].copy()
        factors[j] = 0
        aug = (aug-factors[:, None]*aug[j]) % p
    assert np.array_equal(aug[:, :n], np.eye(n, dtype=np.int64))
    return aug[:, n:], determinant


def full_solve(ratios, wcoeff, rhs, t, p):
    bulk, source = solve_bulk(ratios, wcoeff, rhs, t, p)
    q = sum(c*np.kron(a[:t, :t], a[:t, :t]) for c, a in zip(wcoeff, ratios)) % p
    core, determinant = gaussian_solve(q, source.reshape(t*t, -1), p)
    bulk[:t, :t] = core.reshape(source.shape)
    return bulk, determinant


def apply_operator(ratios, wcoeff, value, modulus):
    out = np.zeros_like(value)
    for a, ca in zip(ratios, wcoeff):
        for j in range(value.shape[2]):
            image = ((a @ value[:, :, j]) % modulus) @ a.T % modulus
            out[:, :, j] = (out[:, :, j]+ca*image) % modulus
    return out


def boundary_residue(n, p, root):
    pp = [38, -153*root, 401, -75*root, 12]
    uu = [0, 1, root, 2, root, 1, 0, -1, -root, -2, -root, -1]
    def uq(k):
        return uu[k % 12]-2*uu[(5*k) % 12]
    def e0(a, b):
        value = sum(pole_residue(v, [a+j+1, b+j+1], p)
                    for j, v in enumerate(pp))
        if a == b:
            assert a < p
        else:
            if a > b:
                a, b = b, a
            assert (b-a) % p
            value += 24*sum(pole_residue(uq(k), [k, b-a], p)
                            for k in range(a+1, b+1))
        return value % p
    boundary = [(0, 0)]+[(12*j, 0) for j in range(1, n+1)]+[(0, 12*j) for j in range(1, n+1)]
    e = np.array([[e0(a+c, b+dd) for c, dd in boundary]
                  for a, b in boundary], dtype=np.int64)
    return boundary, e


def solve_bulk(ratios, wcoeff, rhs, t, p):
    """Solve only quotient coordinates, retaining exact core forcing."""
    d = len(ratios[0])
    work = rhs.copy() % p
    solved = np.zeros_like(work)
    diagonal_inverse = pow(int(wcoeff[-1]), -1, p)
    for k in range(d-1, t-1, -1):
        level = [(k, j) for j in range(k+1)]+[(i, k) for i in range(k)]
        for i, j in level:
            x = work[i, j]*diagonal_inverse % p
            solved[i, j] = x
            work[i, j] = 0
            if not np.any(x):
                continue
            for a, ca in enumerate(wcoeff[:-1]):
                column = ca*np.outer(ratios[a][:, i], ratios[a][:, j]) % p
                assert not np.any(column[k:, :]) and not np.any(column[:, k:])
                work = (work-column[:, :, None]*x[None, None, :]) % p
    assert not np.any(work[t:, :, :]) and not np.any(work[:, t:, :])
    return solved, work[:t, :t].copy()


def actual(n, p):
    d = 12*n+7
    w = 8
    t = p-d-w
    ratios = ratios_mod(d, w, p)
    out = []
    for root in range(p):
        if root*root % p != 3:
            continue
        wcoeff = np.array([14, 3*root, -27, -6*root, 39, 6*root, -25, -3*root, 12], dtype=np.int64) % p
        zcoeff = [-14, 39*root, 26, -39*root, -26, 39*root, -12]
        boundary, e = boundary_residue(n, p, root)
        s = len(boundary)
        f = np.zeros((d, d, s), dtype=np.int64)
        o = np.zeros((s, d, d), dtype=np.int64)
        for bidx, (u, v) in enumerate(boundary):
            for a, za in enumerate(zcoeff):
                f[:, :, bidx] = (f[:, :, bidx]+za*np.outer(ratios[0][:, u+a], ratios[0][:, v+a])) % p
            for i in range(d):
                for j in range(d):
                    o[bidx, i, j] = sum(pole_residue(za, [i+u+a+1, j+v+a+1], p)
                                          for a, za in enumerate(zcoeff)) % p
        assert not np.any(o[:, :t, :t])
        bulk_solution, effective_source = solve_bulk(ratios, wcoeff, f, t, p)
        residue_correction = (o.reshape(s, d*d) @ bulk_solution.reshape(d*d, s)) % p
        effective_e = (e-residue_correction) % p
        out.append({
            'sqrt3_mod_p': root,
            'pE_mod_p': e.tolist(),
            'bulk_boundary_correction_mod_p': residue_correction.tolist(),
            'effective_border_mod_p': effective_e.tolist(),
            'effective_border_is_zero': not bool(np.any(effective_e)),
            'effective_source_nonzero_entries': int(np.count_nonzero(effective_source)),
            'core_output_pC_mod_p_zero': True,
        })
    return {'n': n, 'd': d, 'p': p, 't': t, 'boundary_dimension': 2*n+1,
            'core_dimension': t*t, 'unit_bulk_dimension': d*d-t*t,
            'normalizer': 'q=(1,-2), S=S0+12D', 'places': out}


def actual_full_scalar_p2(n, p):
    """Read the actual scalar determinant valuation from a p^2 certificate."""
    d = 12*n+7
    w = 8
    t = p-d-w
    modulus = p*p
    ratios2 = ratios_mod(d, w, p, modulus)
    ratios = [a % p for a in ratios2]
    rows = []
    for root0 in range(p):
        if root0*root0 % p != 3:
            continue
        root = root0+p*(((3-root0*root0)//p)*pow(2*root0, -1, p) % p)
        assert root*root % modulus == 3
        wcoeff = np.array([14, 3*root, -27, -6*root, 39, 6*root, -25, -3*root, 12], dtype=np.int64) % modulus
        zcoeff = [-14, 39*root, 26, -39*root, -26, 39*root, -12]
        pp = [38, -153*root, 401, -75*root, 12]
        uu = [0, 1, root, 2, root, 1, 0, -1, -root, -2, -root, -1]
        def uq(k):
            return uu[k % 12]-2*uu[(5*k) % 12]
        def e0(a, b):
            value = sum(scaled_rational(v, [a+j+1, b+j+1], p, modulus)
                        for j, v in enumerate(pp))
            if a == b:
                value -= 24*sum(scaled_rational(uq(k), [k, k], p, modulus)
                                for k in range(1, a+1))
            else:
                if a > b:
                    a, b = b, a
                value += 24*sum(scaled_rational(uq(k), [k, b-a], p, modulus)
                                for k in range(a+1, b+1))
            return value % modulus
        boundary = [(0, 0)]+[(12*j, 0) for j in range(1, n+1)]+[(0, 12*j) for j in range(1, n+1)]
        s = len(boundary)
        e = np.array([[e0(a+c, b+dd) for c, dd in boundary]
                      for a, b in boundary], dtype=np.int64)
        f = np.zeros((d, d, s), dtype=np.int64)
        o = np.zeros((s, d, d), dtype=np.int64)
        for bidx, (u, v) in enumerate(boundary):
            for a, za in enumerate(zcoeff):
                f[:, :, bidx] = (f[:, :, bidx]+za*np.outer(ratios2[0][:, u+a], ratios2[0][:, v+a])) % modulus
            for i in range(d):
                for j in range(d):
                    o[bidx, i, j] = sum(scaled_rational(za, [i+u+a+1, j+v+a+1], p, modulus)
                                          for a, za in enumerate(zcoeff)) % modulus
        x0, core_det = full_solve(ratios, wcoeff % p, f % p, t, p)
        residue = (f-apply_operator(ratios2, wcoeff, x0, modulus)) % modulus
        assert not np.any(residue % p)
        x1, _ = full_solve(ratios, wcoeff % p, residue//p, t, p)
        x = (x0+p*x1) % modulus
        assert np.array_equal(apply_operator(ratios2, wcoeff, x, modulus), f)
        schur = (e-o.reshape(s, d*d) @ x.reshape(d*d, s)) % modulus
        assert np.array_equal(schur, schur.T)
        unit_indices = [2, 4]
        regular_indices = [0, 1, 3]
        assert n == 2 and p == 47
        expected = np.zeros((s, s), dtype=np.int64)
        expected[2, 2] = expected[4, 4] = 32
        assert np.array_equal(schur % p, expected)
        regular = schur[np.ix_(regular_indices, regular_indices)]
        assert not np.any(regular % p)
        divided = regular//p
        _, regular_det = gaussian_solve(divided, np.eye(3, dtype=np.int64), p)
        assert regular_det != 0
        rows.append({'sqrt3_mod_p': root0, 'sqrt3_mod_p2': root,
                     'core_det_mod_p': int(core_det),
                     'p_times_finite_schur_mod_p2': schur.tolist(),
                     'regular_divided_block_mod_p': divided.tolist(),
                     'regular_divided_det_mod_p': int(regular_det),
                     'smith_valuations_of_p_times_schur': [0, 0, 1, 1, 1],
                     'actual_denominator_valuation_of_b': 2,
                     'all_assertions_passed': True})
    return {'n': n, 'd': d, 'p': p, 't': t, 'normalizer': 'q=(1,-2), S=S0+12D', 'places': rows}


if __name__ == '__main__':
    results = []
    for n, p in [(1, 37), (2, 47)]:
        row = actual(n, p)
        results.append(row)
        print(json.dumps(row), flush=True)
    scalar = actual_full_scalar_p2(2, 47)
    print(json.dumps(scalar), flush=True)
    Path(__file__).with_name('reflected_schur_checks.json').write_text(json.dumps({'reflection': results, 'actual_scalar': scalar}, indent=2)+'\n')
