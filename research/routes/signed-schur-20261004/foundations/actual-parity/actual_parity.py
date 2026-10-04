#!/usr/bin/env python3
"""Actual additive-density half-step parity Mellin construction.

All coefficients use the frozen real-cyclotomic Field and its genuine O_K
power basis. The finite A0 is constructed without asserting any period
relation. No remote writes, numerical periods, or asymptotic claims.
"""
from __future__ import annotations
from fractions import Fraction
from hashlib import sha256
import importlib.util
from math import ceil, lcm, prod
from pathlib import Path
import sys

sys.dont_write_bytecode = True
import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form

DEFAULT_CORE = Path(__file__).resolve().with_name('cyclotomic_core.py')


def load_field_class(core_path: str | Path = DEFAULT_CORE):
    """Import the fixed arithmetic source read-only; do not write its pycache."""
    path = Path(core_path).resolve()
    name = '_actual_parity_frozen_core_' + sha256(str(path).encode()).hexdigest()[:16]
    if name not in sys.modules:
        spec = importlib.util.spec_from_file_location(name, path)
        if spec is None or spec.loader is None:
            raise ImportError(f'Cannot load Field from {path}')
        module = importlib.util.module_from_spec(spec)
        sys.modules[name] = module
        spec.loader.exec_module(module)
    return sys.modules[name].Field


def source_provenance(core_path: str | Path = DEFAULT_CORE):
    path = Path(core_path).resolve()
    return {'path': str(path), 'sha256': sha256(path.read_bytes()).hexdigest()}


def parity_basis(k: int):
    """Rows give the integer XY+1 basis in the ordered monomial basis.

    Each chain replacement is monic triangular; hence this is unimodular
    for every k. The small verifier separately computes its determinant.
    """
    if not isinstance(k, int) or k < 1:
        raise ValueError('k must be a positive integer')
    n = 2*k
    indices = [(i, j) for i in range(n+1) for j in range(n+1) if (i+j) % 2 == 0]
    boundary = [(0, 0)] + [(2*j, 0) for j in range(1, k+1)] + [(0, 2*j) for j in range(1, k+1)]
    internal = [(i, j) for i in range(n) for j in range(n) if (i+j) % 2 == 0]
    position = {ij: p for p, ij in enumerate(indices)}
    rows = [{position[ij]: 1} for ij in boundary]
    rows += [{position[(i, j)]: 1, position[(i+1, j+1)]: 1} for i, j in internal]
    N = len(indices)
    assert N == 2*k*k + 2*k + 1
    assert len(boundary) == 2*k+1 and len(internal) == 2*k*k
    assert len(rows) == N
    T = sp.zeros(N)
    for a, row in enumerate(rows):
        for b, value in row.items():
            T[a, b] = value
    return indices, boundary, internal, rows, T


def sparse_congruence(field, matrix, rows):
    return [[sum((field.rat(a*b)*matrix[i][j]
                  for i, a in row.items() for j, b in col.items()), field.z)
             for col in rows] for row in rows]


def direct_internal_from_weight(field, coefficients, internal_indices):
    """Independent polynomial-W moment assembly, with h-step exponents."""
    h = field.h
    return [[sum((w / field.rat((a+1+h*(i+u))*(a+1+h*(j+v)))
                  for a, w in enumerate(coefficients) if w != field.z), field.z)
             for u, v in internal_indices] for i, j in internal_indices]


def build_actual_parity(M: int, q, k: int, *, field=None,
                        core_path: str | Path = DEFAULT_CORE,
                        compute_determinants: bool = True):
    """Build the actual finite A0 and XY+1 decomposition for arbitrary M,q,k.

    rho=C+G_q, C=1+ceil(sum_v Field.bound(U_q(v))), lambda=1.
    True Gram = A0 + xi_q E; only a hypothetical xi_q=0 makes A0
    positive. Internal D is unconditionally totally positive.
    The exact displayed denominator cutoff is 2*M*k+1.
    """
    if field is None:
        field = load_field_class(core_path)(M)
    if field.M != M:
        raise ValueError('Field conductor differs from M')
    q = tuple(q)
    if len(q) != field.r or any(not isinstance(v, int) for v in q) or not any(q):
        raise ValueError('q must be a nonzero integer tuple indexed by Field.I')
    indices, boundary, internal, rows, T = parity_basis(k)
    h, zero = field.h, field.z
    period = [field.U(q, v) for v in range(M)]
    assert all(period[(v+h) % M] == -period[v] for v in range(M))
    assert period[0] == zero and period[h] == zero
    P = [field.U(q, v) for v in range(1, h)]
    B = sum((field.bound(u) for u in P), Fraction(0))
    density_constant = 1 + ceil(B)
    C = field.rat(density_constant)
    cutoff = 2*M*k + 1
    partial1, partial2 = [zero], [zero]
    for v in range(1, cutoff):
        u = field.U(q, v)
        partial1.append(partial1[-1] + u/field.rat(v))
        partial2.append(partial2[-1] + u/field.rat(v*v))

    def finite_moment(u, v):
        if u % h or v % h or (u//h-v//h) % 2:
            raise ValueError('Off-parity moment would introduce a weight-one period')
        epsilon = (-1)**(u//h)
        if u == v:
            finite = -field.rat(epsilon)*partial2[u]
            period_coefficient = epsilon
        else:
            finite = field.rat(epsilon)*(partial1[v]-partial1[u])/field.rat(v-u)
            period_coefficient = 0
        return finite + C/field.rat((u+1)*(v+1)), period_coefficient

    N, s = len(indices), len(boundary)
    A0 = [[zero for _ in range(N)] for _ in range(N)]
    E = sp.zeros(N)
    for i, (a, b) in enumerate(indices):
        for j, (c, d) in enumerate(indices):
            A0[i][j], E[i, j] = finite_moment(h*(a+c), h*(b+d))
    A0_new = sparse_congruence(field, A0, rows)
    interior = [row[s:] for row in A0_new[s:]]

    # W(t)=(1+t^h)P(t)+C(1+t^h)^2, t here is the original xy.
    W = [zero for _ in range(2*h+1)]
    for a, u in enumerate(P):
        W[a] += u
        W[a+h] += u
    W[0] += C
    W[h] += 2*C
    W[2*h] += C
    assert all(x.denominator == 1 for w in W for x in field.cs(w))
    result = {
        'field': field, 'M': M, 'h': h, 'q': q, 'k': k,
        'C': density_constant, 'lambda': 1, 'density_lower': 1,
        'density_upper': 2*density_constant-1,
        'U_bound_sum': B, 'cutoff': cutoff,
        'indices': indices, 'boundary_indices': boundary,
        'internal_indices': internal, 'basis_rows': rows,
        'T_integer': T, 'A0': A0, 'E_period': E,
        'A0_hyperbola': A0_new, 'interior': interior,
        'P_coefficients': P, 'W_coefficients': W,
        'relation_assumed': False,
    }
    if compute_determinants:
        gamma, delta = field.det(A0), field.det(interior)
        if delta == zero:
            raise ArithmeticError('Internal determinant zero contradicts proven positive density')
        result.update(Gamma=gamma, Delta=delta, quotient=gamma/delta)
    return result


def joint_ideal_denominator(field, gamma, delta):
    """Exact HNF of (Gamma,Delta), retaining every prime and branch."""
    if delta == field.z:
        raise ValueError('delta must be nonzero')
    scalar_clear = lcm(*(x.denominator for z in (gamma, delta) for x in field.cs(z)))
    pair = field.mulmat(gamma*field.rat(scalar_clear)).row_join(
        field.mulmat(delta*field.rat(scalar_clear)))
    assert all(x.q == 1 for x in pair)
    integral_pair = pair.applyfunc(int)
    H = hermite_normal_form(integral_pair)
    index = abs(int(H.det()))
    joint_norm = Fraction(index, scalar_clear**field.r)
    norm_delta = abs(Fraction(field.mulmat(delta).det()))
    denominator_norm = norm_delta/joint_norm
    assert denominator_norm.denominator == 1 and denominator_norm >= 1
    return {
        'common_scalar_clearer': scalar_clear,
        'joint_integer_hnf': [[int(x) for x in row] for row in H.tolist()],
        'joint_integer_index': index, 'joint_fractional_ideal_norm': joint_norm,
        'abs_norm_delta': norm_delta,
        'quotient_denominator_ideal_norm': denominator_norm.numerator,
    }


def conjugate_quadratic(field, element):
    if field.r != 2:
        raise ValueError('This exact helper is only for quadratic fields')
    a, b = field.cs(element)
    trace = -int(field.psi.nth(1))
    return field.rat(a+b*trace)-field.rat(b)*field.t


def exact_quadratic_positive_definite(field, matrix):
    """Sylvester at both real embeddings; no floating period evaluation."""
    if field.r != 2:
        raise ValueError('Exact helper is restricted to r=2')
    records = []
    for n in range(1, len(matrix)+1):
        minor = field.det([row[:n] for row in matrix[:n]])
        conjugate = conjugate_quadratic(field, minor)
        signs = [field.sign(minor), field.sign(conjugate)]
        if signs != [1, 1]:
            raise AssertionError(f'Not positive in both embeddings at leading size {n}')
        records.append({'size': n, 'minor_coefficients': field.serial(minor),
                        'conjugate_coefficients': field.serial(conjugate),
                        'embedding_signs': signs})
    return records


def serialize_matrix(field, matrix):
    return [[field.serial(x) for x in row] for row in matrix]
