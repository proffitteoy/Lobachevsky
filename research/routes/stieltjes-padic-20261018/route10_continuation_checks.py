"""Exact, bounded checks for the continuation theorems, using only stdlib.

Finite checks verify the stated certificates and do not prove the conjecture.
General parameter proofs are in the accompanying Markdown notes.
"""
from fractions import Fraction as F
import json

from route10_orbit_detectors import ResidueRing, check


def determinant_mod(matrix, p):
    a = [list(row) for row in matrix]
    determinant = 1
    for j in range(len(a)):
        i = next((i for i in range(j, len(a)) if a[i][j] % p), None)
        if i is None:
            return 0
        if i != j:
            a[i], a[j] = a[j], a[i]
            determinant = -determinant
        pivot = a[j][j] % p
        determinant = determinant * pivot % p
        inverse = pow(pivot, -1, p)
        for i in range(j + 1, len(a)):
            ratio = a[i][j] * inverse % p
            a[i] = [(v - ratio * w) % p for v, w in zip(a[i], a[j])]
    return determinant % p


def multiply_linear(poly, constant):
    ans = [F(0)] * (len(poly) + 1)
    for i, c in enumerate(poly):
        ans[i] += constant * c
        ans[i + 1] += c
    return ans


def stieltjes_numerator(nodes, coefficients):
    ts = [x * (1 - x) for x in nodes]
    ws = [t * (F(1, 2) - x) for x, t in zip(nodes, ts)]
    answer = [F(0)] * len(nodes)
    for j, (q, w) in enumerate(zip(coefficients, ws)):
        term = [q * w]
        for k, t in enumerate(ts):
            if k != j:
                term = multiply_linear(term, t)
        answer = [a + b for a, b in zip(answer, term)]
    return answer


def main():
    three_power_ranks = []
    for n in [3, 9, 27, 81]:
        result = check(n, 5)
        assert result['residual_rank'] == result['dimension']
        three_power_ranks.append({key: result[key] for key in
                                 ['N', 'p', 'dimension', 'residual_rank']})

    ring = ResidueRing(37, 5)
    base = ring.base_residue()
    columns = [ring.automorphism(base, a) for a in range(1, 19)]
    rows = [3, 1, 2, 5, 4, 8, 9, 7, 6, 10, 11, 13, 12, 14, 15, 16, 17]
    minor = [[columns[j][i] for j in range(17)] for i in rows]
    minor_determinant = determinant_mod(minor, 5)
    assert minor_determinant == 3
    kernel = [2, 1, 3, 3, 4, 4, 2, 4, 2, 2, 3, 2, 4, 1, 1, 2, 4, 1]
    assert all(sum(c * column[i] for c, column in zip(kernel, columns)) % 5 == 0
               for i in range(ring.degree))

    nodes = [F(1, 12), F(1, 6), F(1, 4), F(1, 3), F(5, 12)]
    coefficients = [1, -8, 12, 12, -33]
    numerator = stieltjes_numerator(nodes, coefficients)
    expected = [F(0), F(5 * 23, 17915904),
                F(5 * 5580, 17915904), F(5 * 25920, 17915904), F(0)]
    assert numerator == expected
    original = [10, 0, 0, 0, -24]
    distribution_3 = [0, -2, 0, 3, 0]
    distribution_2 = [-3, 0, 4, 0, -3]
    assert coefficients == [o + 4 * a + 3 * b for o, a, b in
                            zip(original, distribution_3, distribution_2)]

    return {
        'status': 'all exact continuation certificates passed',
        'conjecture_proved': False,
        'three_power_residual_ranks': three_power_ranks,
        'N37_p5': {
            'rank': 17, 'dimension': 18,
            'minor_rows': rows, 'minor_columns': list(range(1, 18)),
            'minor_determinant_mod_5': minor_determinant,
            'kernel_vector': kernel,
        },
        'N12_distribution_certificate': {
            'nodes': list(map(str, nodes)),
            'coefficients': coefficients,
            'numerator_coefficients_low_to_high': list(map(str, numerator)),
            'result': 'Lambda(pi/12) / Lambda(5*pi/12) > 12/5',
        },
    }


if __name__ == '__main__':
    print(json.dumps(main(), ensure_ascii=False, indent=2))
