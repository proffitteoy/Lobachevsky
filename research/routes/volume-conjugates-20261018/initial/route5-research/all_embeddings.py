"""Full real Galois orbit diagnostics for the dyadic volume product.

All q are actual fixed integer directions. No test assumes Xi(q)=0.
General claims are proved separately; floating point checks are not certificates.
Requires mpmath 1.3.0. The independent weights module uses exact Fractions.
"""
from collections import defaultdict
from fractions import Fraction
from math import gcd
from pathlib import Path
import json
import platform
import sys

import mpmath as mp

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'route5-audit'))
from weights import filter_weights, b2

mp.mp.dps = 100


def mpf(q):
    return mp.mpf(q.numerator) / q.denominator if isinstance(q, Fraction) else mp.mpf(q)


def shrink(t):
    """-log(1-exp(-t)), without rounding tiny contractions to zero."""
    assert t > 0
    return -mp.log1p(-mp.exp(-t)) if t > 1 else -mp.log(-mp.expm1(-t))


def run_case(N, n, p, q, exact_norm=None, exact_y_minus=None, exact_y_plus=None):
    aa = [a for a in range(1, N // 2) if gcd(a, N) == 1]
    assert len(aa) == len(q)
    assert N % 2 == 0 and n >= 2 and n & (n - 1) == 0
    assert gcd(p, 2 * n * N) == 1 and p > max(aa)
    assert p % (2 * n) in [1, 2 * n - 1]
    M = 2 * n * N * p
    weights = filter_weights(n)
    W, R = sum(weights), sum(map(abs, weights))
    A, S = sum(a * abs(c) for a, c in zip(aa, q)), sum(a * c for a, c in zip(aa, q))
    beta = b2(N, n, weights)
    epsilon = -1 if S * beta < 0 else 1
    coeffs = defaultdict(int)
    for r, wr in enumerate(weights, 1):
        for a, qa in zip(aa, q):
            e = a * qa * wr
            for k in range(p):
                coeffs[(a * (2 * n * k + r)) % M] += e
                coeffs[(a * (2 * n * k + 2 * n - r)) % M] += e
            coeffs[N * p * r] -= e
    coeffs = {k: c for k, c in coeffs.items() if c}
    assert not coeffs.get(0, 0)
    log_sines = [None] + [mp.log(2 * mp.sin(mp.pi * t / M)) for t in range(1, M // 2 + 1)]

    def x_at(b):
        return epsilon * mp.fsum(c * log_sines[min(b * t % M, M - b * t % M)] for t, c in coeffs.items())

    embeddings = [b for b in range(1, M // 2) if gcd(b, M) == 1]
    xs = {b: x_at(b) for b in embeddings}
    d = len(xs)
    # Independent integral-period evaluation of the exact finite-product logs.
    xis = {b: mp.fsum(qa * mp.im(mp.polylog(2, mp.exp(2j * mp.pi * a * b / N))) / 2
                     for a, qa in zip(aa, q)) for b in range(1, N) if gcd(b, N) == 1}
    delta = mp.mpf(32) * A * p * R / (3 * n * (4 * p * p) ** n)
    centered = xs[1] / epsilon + 2 * N * W * p / mp.pi * xis[1]
    identity_ratio = abs(centered) / delta
    assert identity_ratio < 1
    error_ratios = []
    for b in range(1, p):
        if gcd(b, N) != 1:
            continue
        main = -2 * N * W * p / (mp.pi * b) * xis[b % N]
        bound = A * R * (2 * b + 3) * mp.log(4 * n * N * p)
        error_ratios.append(abs(xs[b] / epsilon - main) / bound)
    assert max(error_ratios) < 1
    # The full conjugate product of Z has a completely separate finite-place formula.
    norm_Z_log = d * mpf(epsilon * S * beta) * mp.log(2)
    norm_Z_error = abs(mp.fsum(xs.values()) - norm_Z_log)
    assert norm_Z_error < mp.mpf('1e-75') * max(1, abs(norm_Z_log))
    H = mp.fsum(max(0, x) for x in xs.values())
    C = mp.fsum(shrink(abs(x)) for x in xs.values())
    log_norm_Z_minus_1 = H - C
    if exact_norm is not None:
        assert abs(log_norm_Z_minus_1 - mp.log(abs(exact_norm))) < mp.mpf('1e-75')
        assert (-1) ** sum(x < 0 for x in xs.values()) == (1 if exact_norm > 0 else -1)
    # Signs use integer arithmetic, independent of the logarithmic evaluation.
    signs = {}
    for b in embeddings:
        parity = S * ((b * b - 1) // 8 + p * (b - 1) // 2)
        parity += sum(a * qa * sum((b * a * (2 * k - 1)) // (2 * N * p)
                                  for k in range(1, p + 1)) for a, qa in zip(aa, q))
        signs[b] = (-1) ** parity
    negative_count = sum(s < 0 for s in signs.values())
    if N % 4 == 0 and S % 2:
        assert negative_count * 2 == d
    positive_shrink = mp.fsum(shrink(abs(xs[b]) / 2) for b in embeddings if signs[b] > 0)
    negative_shrink = mp.fsum(shrink(abs(xs[b]) / 2) for b in embeddings if signs[b] < 0)
    positive_extra = mp.fsum(mp.log1p(mp.exp(-abs(xs[b]) / 2)) for b in embeddings if signs[b] > 0)
    negative_extra = mp.fsum(mp.log1p(mp.exp(-abs(xs[b]) / 2)) for b in embeddings if signs[b] < 0)
    log_y_minus = H / 2 - positive_shrink + negative_extra
    log_y_plus = H / 2 - negative_shrink + positive_extra
    assert abs(log_y_minus + log_y_plus - log_norm_Z_minus_1) < mp.mpf('1e-75') * max(1, H)
    if exact_y_minus is not None:
        assert abs(log_y_minus - mp.log(abs(exact_y_minus))) < mp.mpf('1e-75')
        negative_factors = sum(signs[b] < 0 or xs[b] < 0 for b in embeddings)
        assert (-1) ** negative_factors == (1 if exact_y_minus > 0 else -1)
    if exact_y_plus is not None:
        assert abs(log_y_plus - mp.log(abs(exact_y_plus))) < mp.mpf('1e-75')
        negative_factors = sum(signs[b] < 0 and xs[b] > 0 for b in embeddings)
        assert (-1) ** negative_factors == (1 if exact_y_plus > 0 else -1)
    fmt = lambda x: mp.nstr(x, 32)
    return {
        'N': N, 'n': n, 'p': p, 'q': q, 'degree': d, 'weights': weights,
        'W': W, 'R': R, 'epsilon': epsilon, 'B2': str(beta),
        'Xi_actual': fmt(xis[1]), 'H': fmt(H), 'C': fmt(C),
        'log_abs_norm_Z_minus_1': fmt(log_norm_Z_minus_1),
        'exact_norm_Z_minus_1_if_computed_independently': exact_norm,
        'Y_negative_conjugate_count_exact': negative_count,
        'log_abs_norm_Y_minus_1': fmt(log_y_minus),
        'log_abs_norm_Y_plus_1': fmt(log_y_plus),
        'Y_positive_branch_contraction': fmt(positive_shrink),
        'Y_negative_branch_extra_cost': fmt(negative_extra),
        'exact_norm_Y_minus_1_if_computed_independently': exact_y_minus,
        'exact_norm_Y_plus_1_if_computed_independently': exact_y_plus,
        'normalised_H': fmt(H / (W * p * mp.log(p))),
        'asymptotic_lower_coefficient_T_over_pi': fmt(mp.fsum(abs(xis[a]) for a in aa) / mp.pi),
        'principal_unconditional_error_ratio': fmt(identity_ratio),
        'uniform_conjugate_bound_max_ratio': fmt(max(error_ratios)),
        'finite_place_norm_log_error': fmt(norm_Z_error),
        'minimum_abs_log_conjugate': fmt(min(abs(x) for x in xs.values())),
        'noninterval_diagnostic': True,
    }


def main():
    cases = [
        (4, 2, 3, [1], -34847 * 97, -34847, 97),
        (6, 2, 5, [1], 89662370121 * -2930393976599, 89662370121, -2930393976599),
        (10, 2, 7, [1, -1], None),
        (14, 4, 17, [1, -2, 1], None),
        (18, 2, 11, [1, -1, 1], None),
        (30, 4, 17, [1, -1, 1, -1], None),
        (10, 8, 17, [1, -1], None),
    ]
    data = {'python': platform.python_version(), 'mpmath': mp.__version__, 'dps': mp.mp.dps,
            'status': 'Unconditional numerical diagnostics; not proof of a zero relation.',
            'results': [run_case(*case) for case in cases]}
    output = Path(__file__).with_name('all-embeddings-results.json')
    if output.exists():
        raise SystemExit('Refusing to overwrite existing evidence: ' + str(output))
    output.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({'cases': len(data['results']), 'output': str(output),
                      'max_conjugate_ratio': max(float(r['uniform_conjugate_bound_max_ratio']) for r in data['results']),
                      'max_principal_ratio': max(float(r['principal_unconditional_error_ratio']) for r in data['results'])}))


if __name__ == '__main__':
    main()
