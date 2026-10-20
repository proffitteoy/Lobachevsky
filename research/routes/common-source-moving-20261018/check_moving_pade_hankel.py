#!/usr/bin/env python3
"""Exact checks for the route-7 one-LCM moving Gauss-Pade Hankel.

The analytic cycle, residue packet, and asymptotic bounds are proved in the
companion report. This script independently computes rational finite jets,
the positive Jacobi data, and actual nonzero Hankel determinants.
"""

from fractions import Fraction as Q
from math import comb, prod
from pathlib import Path
import json

from check_universal_source import (
    lambert, dilate, theta, modular_series, reverse_series, power, mul, compose,
)
from check_adelic_acceleration import (
    valuation, reduce_integral, determinant_mod, lcm_upto, prime_divisors,
)


def trim(a):
    a = list(a)
    while len(a) > 1 and not a[-1]:
        a.pop()
    return a


def padd(a, b):
    n = max(len(a), len(b))
    return trim([(a[i] if i < len(a) else 0) +
                 (b[i] if i < len(b) else 0) for i in range(n)])


def pscale(a, c):
    return trim([c*x for x in a])


def pmul(a, b):
    return trim(mul(a, b, len(a)+len(b)-2))


def peval(a, x):
    result = Q(0)
    for value in reversed(a):
        result = result*x + value
    return result


def inner(a, b, moments, shift=0):
    return sum(ai*bj*moments[i+j+shift]
               for i, ai in enumerate(a) for j, bj in enumerate(b))


def determinant_fraction(matrix):
    a = [list(row) for row in matrix]
    n = len(a)
    result = Q(1)
    for j in range(n):
        pivot = next((k for k in range(j, n) if a[k][j]), None)
        if pivot is None:
            return Q(0)
        if pivot != j:
            a[j], a[pivot] = a[pivot], a[j]
            result = -result
        value = a[j][j]
        result *= value
        for k in range(j+1, n):
            if not a[k][j]:
                continue
            factor = a[k][j]/value
            for i in range(j+1, n):
                a[k][i] -= factor*a[j][i]
            a[k][j] = Q(0)
    return result


def gauss_pade(order, degree):
    moments = [Q(comb(2*n, n)**2) for n in range(max(2*order, degree)+1)]
    polynomials = [[Q(1)]]
    norms = [Q(1)]
    alphas, betas = [], [Q(0)]
    previous = [Q(0)]
    current = [Q(1)]
    for j in range(order):
        norm = norms[j]
        alpha = inner(current, current, moments, 1)/norm
        beta = Q(0) if j == 0 else norm/norms[j-1]
        alphas.append(alpha)
        if j:
            betas.append(beta)
            assert beta > 0
        following = padd(
            padd([Q(0)]+current, pscale(current, -alpha)),
            pscale(previous, -beta),
        )
        assert following[-1] == 1
        for old in polynomials:
            assert inner(following, old, moments) == 0
        new_norm = inner(following, following, moments)
        assert new_norm > 0
        # Sylvester determinants for T_j and 16 I - T_j are positive.
        assert (-1)**(j+1)*peval(following, 0) > 0
        assert peval(following, 16) > 0
        polynomials.append(following)
        norms.append(new_norm)
        previous, current = current, following

    assert alphas[0] == 4
    if order > 1:
        assert betas[1] == 20

    # Q_s(x) = x^s P_s(1/x), N_{s-1} = [Q_s F]_{<s}.
    qpoly = list(reversed(polynomials[order]))
    npoly = trim(mul(qpoly, moments, order-1))
    assert qpoly[0] == npoly[0] == 1
    assert len(qpoly) == order+1
    assert len(npoly) == order

    # Independently construct the Jacobi continued fraction for 1/F_s.
    cf_num = [Q(1), -alphas[-1]]
    cf_den = [Q(1)]
    for j in range(order-2, -1, -1):
        next_num = padd(
            pmul([Q(1), -alphas[j]], cf_num),
            [Q(0), Q(0)]+pscale(cf_den, -betas[j+1]),
        )
        cf_num, cf_den = next_num, cf_num
    assert pmul(qpoly, cf_den) == pmul(npoly, cf_num)

    inverse_period = power(moments, -1, degree)
    rseries = mul(qpoly, power(npoly, -1, degree), degree)
    assert rseries[:2*order] == inverse_period[:2*order]
    for n in range(1, degree+1):
        b = -inverse_period[n]
        assert b > 0 and b.denominator == 1
        assert b <= 16**n
        if n >= 2:
            assert b >= Q(16**(n-1), n*(n-1)*(2*n-3)**2)

    return moments, inverse_period, rseries, {
        'order': order,
        'numerator_degree': len(qpoly)-1,
        'denominator_degree': len(npoly)-1,
        'matched_inverse_period_jets': 2*order,
        'alpha_zero': str(alphas[0]),
        'beta_one': str(betas[1]) if order > 1 else None,
        'positive_jacobi_data': True,
        'spectrum_strictly_between_zero_and_sixteen': True,
        'continued_fraction_matches_pade': True,
    }


def fixed_bad_constant(N, first):
    result = 1
    for p in prime_divisors(N):
        exponent, value = 0, 1
        while value < first:
            value *= p
            exponent += 1
        result *= p**exponent
    return result


def one_case(name, U, d0, p):
    N = len(U)
    assert N % 2 == 0 and (N*d0) % 4 == 0
    first = next(m for m in range(1, N) if U[m])
    t = first*d0
    pivot, size = t*p, t*p+1
    degree = 2*size+first*d0+2
    assert degree < t*p*p

    Fx, inverse_period, rseries, pade = gauss_pade(size, degree)
    Fq, xq = modular_series(degree)
    qx = reverse_series(xq, degree)
    assert compose(Fq, qx, degree) == Fx[:degree+1]
    gq = lambert(U, degree)
    g_large = dilate(gq, 3*d0, degree)
    g_small = dilate(gq, d0, degree)
    gj = compose([g_large[n]-3*g_small[n] for n in range(degree+1)],
                 qx, degree)
    J = mul(Fx, gj, degree)
    k = mul([Q(1), Q(-16)], theta(gj), degree)
    moving_k = mul([Q(1), Q(-16)],
                   theta(mul(rseries, J, degree)), degree)

    assert moving_k[:2*size-1] == k[:2*size-1]
    first_difference = next(
        (n for n in range(degree+1) if moving_k[n] != k[n]), None)
    assert first_difference is None or first_difference >= 2*size+t

    # Independently verify the nome derivative identity.
    dq_j = theta([g_large[n]-3*g_small[n] for n in range(degree+1)])
    k_from_q = compose(
        mul(power(Fq, -2, degree), dq_j, degree), qx, degree)
    assert k_from_q == k

    # The actual x coefficient sequence has a first p^-1 pivot.
    window = k[:2*size-1]
    vals = [valuation(value, p) for value in window]
    assert min(vals) == -1
    assert next(n for n, value in enumerate(vals) if value == -1) == pivot
    expected_pivot = Q(-3*d0*U[(p*first) % N], first)
    assert reduce_integral(p*k[pivot], p) == reduce_integral(expected_pivot, p)
    residue = [reduce_integral(p*value, p) for value in window]
    matrix_mod = [[residue[i+j] for j in range(size)] for i in range(size)]
    det_mod = determinant_mod(matrix_mod, p)
    expected_det = (-1)**(size*(size-1)//2)*pow(residue[pivot], size, p) % p
    assert det_mod == expected_det and det_mod

    C = fixed_bad_constant(N, first)
    for n, value in enumerate(window):
        assert (C*lcm_upto(n//t)*value).denominator == 1
    row_cleaner = C**size*prod(
        lcm_upto((i+size-1)//t) for i in range(size))
    actual = determinant_fraction(
        [[window[i+j] for j in range(size)] for i in range(size)])
    assert actual and valuation(actual, p) == -size
    assert (row_cleaner*actual).denominator == 1

    return {
        'name': name, 'period': N, 'd0': d0, 'first_nonzero': first,
        'source_normalization': (
            'Original N=12 direction (1,-1) divided by the fixed scalar 2*sqrt(3);'
            ' the original Hankel is multiplied by (2*sqrt(3))^s, a 7-adic unit.'
            if N == 12 else 'Original integral primitive direction.'
        ),
        'prime': p, 't': t, 'hankel_size': size,
        'first_p_minus_one_index': pivot,
        'scaled_hankel_determinant_mod_p': det_mod,
        'actual_hankel_p_valuation': -size,
        'actual_hankel_numerator_bits': actual.numerator.bit_length(),
        'actual_hankel_denominator_bits': actual.denominator.bit_length(),
        'one_lcm_coefficients_verified': True,
        'row_cleaner_integrality_verified': True,
        'moving_rational_jets_match_actual_x_hankel': True,
        'first_moving_jet_difference': first_difference,
        'pade': pade, 'status': 'PASS',
    }


def main():
    checks = [
        one_case('level_four_one_lcm', [0, 1, 0, -1], 1, 7),
        one_case('level_six_even_reduction', [0, 1, 1, 0, -1, -1], 2, 7),
        one_case('level_twelve_first_index_two',
                 [0, 0, 1, 0, 1, 0, 0, 0, -1, 0, -1, 0], 1, 7),
    ]
    result = {
        'status': 'PASS',
        'arithmetic': 'exact Fraction, integer and prime-field arithmetic',
        'checks': checks,
        'limitations': [
            'No numerical period relation is assumed or recognized.',
            'Finite jets do not prove the infinite trace identity or geometry.',
            'All-prime assertions and analytic cycle identities are proved in the report.',
            'The required negative full-norm rate has not been proved.',
        ],
    }
    output = Path(__file__).with_name('MOVING_PADE_HANKEL_CHECKS.json')
    output.write_text(json.dumps(result, ensure_ascii=False, indent=2)+'\n',
                      encoding='utf-8')
    print(json.dumps({'status': 'PASS', 'groups': len(checks),
                      'output': str(output)}, ensure_ascii=False))


if __name__ == '__main__':
    main()
