from fractions import Fraction as F
from math import lcm
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent
ZERO = (F(0), F(0))
ONE = (F(1), F(0))


def add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def mul(x, y):
    return (x[0]*y[0] + 3*x[1]*y[1], x[0]*y[1] + x[1]*y[0])


def ring_mul(a, b):
    out = [ZERO] * 6
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            product = mul(x, y)
            if i+j >= 6:
                product = (-product[0], -product[1])
            out[(i+j) % 6] = add(out[(i+j) % 6], product)
    return out


def ring_pow(a, exponent):
    out = [ONE] + [ZERO]*5
    while exponent:
        if exponent & 1:
            out = ring_mul(out, a)
        a = ring_mul(a, a)
        exponent //= 2
    return out


def scale(a, scalar):
    return [(scalar*x, scalar*y) for x, y in a]


def run():
    one = [ONE] + [ZERO]*5
    t = [ZERO, ONE] + [ZERO]*4
    t_inverse = [ZERO]*5 + [(-F(1), F(0))]
    u = [ONE, (-F(1), F(0))] + [ZERO]*4
    u_inverse = [(F(1, 2), F(0))]*6
    twice_inverse_square = [(F(x), F(0)) for x in (-2, -1, 0, 1, 2, 3)]
    assert ring_mul(t, t_inverse) == one
    assert ring_mul(u, u_inverse) == one
    assert scale(ring_mul(u_inverse, u_inverse), 2) == twice_inverse_square

    # q=(1,-2), after the fixed factor 3 is removed from the integer lift:
    # q_tilde=(-1,4,-7), R_tilde=6sqrt(3)(t+t^3)-24t^2.
    R = [ZERO, (F(0), F(6)), (-F(24), F(0)), (F(0), F(6)), ZERO, ZERO]
    rows = []
    for n in range(17):
        Rnm = ring_mul(R, ring_mul(ring_pow(t_inverse, n), ring_pow(u_inverse, n)))
        recovered = ring_mul(Rnm, ring_mul(ring_pow(t, n), ring_pow(u, n)))
        assert recovered == R
        squared_recovered = ring_mul(ring_mul(Rnm, Rnm),
                                    ring_mul(ring_pow(t, 2*n), ring_pow(u, 2*n)))
        assert squared_recovered == ring_mul(R, R)
        denominator = lcm(*(component.denominator for coefficient in Rnm for component in coefficient))
        expected_upper = 2**((n+1)//2)
        phi4_lower = 2**max(0, (n+1)//2-3)
        assert expected_upper % denominator == 0
        assert denominator % phi4_lower == 0
        assert denominator == phi4_lower
        rows.append({'b': n, 'm': n, 'actual_coefficient_denominator': denominator,
                     'uniform_clearing_factor': expected_upper,
                     'phi4_lower_bound_for_this_fixed_R': phi4_lower})
    output = {'two_exact_inverse_identities_pass': True,
              'sample_normalization': {'original_q': [1, -2], 'half_q': [-1, 4, -7],
                                       'half_period_equals_original_period_times': 2},
              'moving_remainders': rows,
              'all_assertions_passed': True,
              'scope': 'Exact quadratic-ring coefficient checks; no period relation is assumed numerically.'}
    (ROOT/'half_coordinate_checks.json').write_text(json.dumps(output, ensure_ascii=False, indent=2)+'\n')
    print(json.dumps(output, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    run()
