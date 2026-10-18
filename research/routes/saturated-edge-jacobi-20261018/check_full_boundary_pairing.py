from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import numpy as np

# All NumPy entries are reduced before matrix products.
# Largest possible dot product in this delivered test: 529 terms modulo 3121**2.
assert 529 * (3121**2 - 1)**2 < np.iinfo(np.int64).max

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / 'saturated-carry-20261018'))
from check_actual_local import rank_null


def conv(a, b, modulus):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] = (out[i + j] + x * y) % modulus
    return out


def grams(d, e, weight, modulus):
    out = np.zeros((d * d, e * e), dtype=np.int64)
    for a, coefficient in enumerate(weight):
        c = np.array([[pow(i + j + a + 1, -1, modulus) for j in range(e)]
                      for i in range(d)], dtype=np.int64)
        tensor = np.kron(c, c) % modulus
        out = (out + (coefficient % modulus) * tensor) % modulus
    return out


def hilbert_inverse(d, modulus):
    c = np.array([[((-1) ** (i + j) * (i + j + 1)
                    * math.comb(d + i, d - j - 1)
                    * math.comb(d + j, d - i - 1)
                    * math.comb(i + j, i) ** 2) % modulus
                   for j in range(d)] for i in range(d)], dtype=np.int64)
    return np.kron(c, c) % modulus


def solve_unit(a, rhs, modulus, residue_prime):
    size = len(a)
    a = np.concatenate((a.copy() % modulus, rhs.copy() % modulus), axis=1)
    determinant = 1
    for col in range(size):
        pivot = next(row for row in range(col, size) if int(a[row, col]) % residue_prime)
        if pivot != col:
            a[[col, pivot]] = a[[pivot, col]]
            determinant = -determinant
        lead = int(a[col, col])
        determinant = determinant * lead % modulus
        a[col] = a[col] * pow(lead, -1, modulus) % modulus
        factors = a[:, col].copy()
        factors[col] = 0
        a = (a - factors[:, None] * a[col][None, :]) % modulus
    return a[:, size:], determinant % modulus


def source_columns(d, polynomial, step, modulus):
    answer = np.zeros((d * d, 3), dtype=np.int64)
    for column, (i, j) in enumerate(((0, 0), (step, 0), (0, step))):
        for a, coefficient in enumerate(polynomial):
            answer[(i + a) * d + j + a, column] = coefficient % modulus
    return answer


def direct_tail(d, S, v, projected_Sv, modulus):
    e = d + len(S) - 1
    value = np.zeros((e, e), dtype=np.int64)
    matrix = v.reshape((d, d))
    for a, coefficient in enumerate(S):
        value[a:a + d, a:a + d] = (value[a:a + d, a:a + d]
                                           + (coefficient % modulus) * matrix) % modulus
    value[:d, :d] = (value[:d, :d] - projected_Sv.reshape((d, d))) % modulus
    return e, value.reshape(-1)


def one_layer(modulus, residue_prime, sqrt3, v):
    d = 19
    D = [1, 0, -1, 0, 1]
    R = [-1, 3 * sqrt3, -1]
    S = [5, 3 * sqrt3, -4, -3 * sqrt3, 3]
    W = conv(D, S, modulus)
    Z = conv(R, S, modulus)
    H = grams(d, d, [1], modulus)
    Hinv = hilbert_inverse(d, modulus)
    assert not np.any((Hinv @ H - np.eye(d*d, dtype=np.int64)) % modulus)
    GD = grams(d, d, D, modulus)
    GS = grams(d, d, S, modulus)
    GW = grams(d, d, W, modulus)
    MD = Hinv @ GD % modulus
    MS = Hinv @ GS % modulus
    Q = Hinv @ GW % modulus
    f = source_columns(d, R, 12, modulus)
    F = source_columns(d, Z, 12, modulus)
    assert not np.any((MS @ f - F) % modulus)

    A, determinant_D = solve_unit(MD, f, modulus, residue_prime)

    assert not np.any(Q @ v % modulus)
    Sv = MS @ v % modulus
    e, tail = direct_tail(d, S, v, Sv, modulus)
    assert not np.any(grams(d, e, [1], modulus) @ tail % modulus)
    carry_v = Hinv @ (grams(d, e, D, modulus) @ tail % modulus) % modulus
    assert not np.any((carry_v + MD @ Sv) % modulus)
    # Check the full source row identity, not only its value on the kernel vector.
    multiplication_S = np.zeros((e*e, d*d), dtype=np.int64)
    for i in range(d):
        for j in range(d):
            for a, coefficient in enumerate(S):
                multiplication_S[(i+a)*e+j+a, i*d+j] = coefficient % modulus
    low_rows = [i*e+j for i in range(d) for j in range(d)]
    multiplication_S[low_rows] = (multiplication_S[low_rows] - MS) % modulus
    E = Hinv @ (grams(d, e, D, modulus) @ multiplication_S % modulus) % modulus
    assert not np.any((E - Q + MD @ MS) % modulus)
    full_source_row = F.T @ H % modulus
    eliminated_source_row = A.T @ (H @ ((Q-E) % modulus) % modulus) % modulus
    assert not np.any((full_source_row - eliminated_source_row) % modulus)
    boundary = F.T @ (H @ v % modulus) % modulus
    carry_boundary = -A.T @ (H @ carry_v % modulus) % modulus
    assert not np.any((boundary - carry_boundary) % modulus)
    assert np.any(boundary)
    return {
        'modulus': modulus,
        'sqrt3_residue': sqrt3,
        'det_M_D_modulus': determinant_D,
        'boundary_pairing': [int(x) for x in boundary],
        'negative_carry_pairing': [int(x) for x in carry_boundary],
        'carry_nonzero_coordinates': int(np.count_nonzero(carry_v)),
        'kernel_nonzero_coordinates': int(np.count_nonzero(v)),
        'full_source_row_identity_checked': True,
        'kernel_vector_type': ('primitive_residue_kernel' if modulus == residue_prime
                               else 'p_times_a_lift_of_the_residue_kernel; not_a_primitive_kernel_lift'),
        'all_assertions_passed': True,
    }, A


def run():
    p = 3121
    sqrt3 = 2421
    d = 19
    D = [1, 0, -1, 0, 1]
    S = [5, 3 * sqrt3, -4, -3 * sqrt3, 3]
    GW = grams(d, d, conv(D, S, p), p)
    rank, kernel = rank_null(GW, p)
    assert rank == 360 and len(kernel) == 1
    v = kernel[0]
    result_p, A = one_layer(p, p, sqrt3, v)
    root_lift = (sqrt3 + p * (-(sqrt3 * sqrt3 - 3) // p
                                      * pow(2 * sqrt3, -1, p) % p)) % (p*p)
    assert (root_lift * root_lift - 3) % (p*p) == 0
    result_p2, _ = one_layer(p*p, p, root_lift, p*v)
    assert result_p2['boundary_pairing'] == [p*x for x in result_p['boundary_pairing']]
    output = {
        'original_model': {'N': 12, 'q': [1, -2], 'S_shift': 3, 'n': 1, 'd': 19},
        'rank_G_W_mod_p': rank,
        'layers': [result_p, result_p2],
        'scope': 'Exact full-kernel source/carry identity at the actual original prime ideal, including its square. No asymptotic prime-mass conclusion.',
        'all_assertions_passed': True,
    }
    (ROOT / 'full_boundary_pairing_checks.json').write_text(json.dumps(output, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps(output, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    run()
