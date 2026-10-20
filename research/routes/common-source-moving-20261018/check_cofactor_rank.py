#!/usr/bin/env python3
"""Exact finite cofactor minors for colliding dilation pair sums.

The general rank theorem is proved in CONTINUATION_WRONSKIAN_RANK_ZH.md.
Here a full column-rank minor certifies the exact cofactor rank for each
listed source. All series coefficients and determinants are exact.
"""
from fractions import Fraction
from itertools import combinations, permutations
from pathlib import Path
import json


def mul(a, b, order):
    result = [0] * (order + 1)
    for i, ai in enumerate(a[:order + 1]):
        if ai:
            for j, bj in enumerate(b[:order + 1 - i]):
                if bj:
                    result[i + j] += ai * bj
    return result


def determinant_series(matrix, order):
    size = len(matrix)
    result = [0] * (order + 1)
    for permutation in permutations(range(size)):
        sign = (-1) ** sum(
            permutation[i] > permutation[j]
            for i in range(size)
            for j in range(i + 1, size)
        )
        term = [sign] + [0] * order
        for i, j in enumerate(permutation):
            term = mul(term, matrix[i][j], order)
        result = [a + b for a, b in zip(result, term)]
    return result


def weight3_source(period, dilation, order):
    result = [0] * (order + 1)
    for m in range(1, order // dilation + 1):
        um = period[m % len(period)]
        if not um:
            continue
        for ell in range(1, order // (dilation * m) + 1):
            result[dilation * m * ell] += (
                dilation * dilation * (-1) ** (ell - 1) * um * ell * ell
            )
    return result


def prefix_rank_and_rows(columns, order):
    echelon = []
    row_indices = []
    for n in range(order + 1):
        row = [Fraction(column[n]) for column in columns]
        for pivot, old_row in echelon:
            coefficient = row[pivot]
            if coefficient:
                row = [a - coefficient * b for a, b in zip(row, old_row)]
        pivot = next((i for i, coefficient in enumerate(row) if coefficient), None)
        if pivot is None:
            continue
        coefficient = row[pivot]
        row = [a / coefficient for a in row]
        echelon.append((pivot, row))
        row_indices.append(n)
        if len(echelon) == len(columns):
            break
    return len(echelon), row_indices


def bareiss_determinant(matrix):
    a = [row[:] for row in matrix]
    size = len(a)
    if size == 0:
        return 1
    denominator = 1
    sign = 1
    for k in range(size - 1):
        pivot_row = next(i for i in range(k, size) if a[i][k])
        if pivot_row != k:
            a[k], a[pivot_row] = a[pivot_row], a[k]
            sign = -sign
        pivot = a[k][k]
        for i in range(k + 1, size):
            for j in range(k + 1, size):
                numerator = a[i][j] * pivot - a[i][k] * a[k][j]
                quotient, remainder = divmod(numerator, denominator)
                assert remainder == 0
                a[i][j] = quotient
            a[i][k] = 0
        denominator = pivot
    return sign * a[-1][-1]


def main():
    samples = [
        (3, [0, 1, -1], [1, 2, 3, 4]),
        (4, [0, 1, 0, -1], [1, 2, 3, 4, 6]),
        (6, [0, 1, 1, 0, -1, -1], [1, 2, 3, 4, 6, 12]),
        (3, [0, 1, -1], [1, 2, 3, 4, 5, 6]),
    ]
    order = 72
    checks = []
    for conductor, period, dilations in samples:
        r = len(dilations)
        k = r - 2
        sources = [weight3_source(period, d, order) for d in dilations]
        pairs = list(combinations(range(r), 2))
        columns = []
        for i, j in pairs:
            remaining = [h for h in range(r) if h not in (i, j)]
            matrix = [
                [
                    [n ** derivative * c for n, c in enumerate(sources[h])]
                    for h in remaining
                ]
                for derivative in range(k)
            ]
            columns.append(determinant_series(matrix, order))
        rank, pivot_rows = prefix_rank_and_rows(columns, order)
        assert rank == len(pairs), (
            "This sample did not attain full cofactor rank in the prefix; "
            "a deficient prefix must not be called the global rank."
        )
        minor = [[column[n] for column in columns] for n in pivot_rows]
        determinant = bareiss_determinant(minor)
        assert determinant != 0
        checks.append({
            "N": conductor,
            "U_period": period,
            "dilations": dilations,
            "r": r,
            "cofactor_modular_weight": k * (k + 2),
            "number_of_distinct_pair_sums": len({
                dilations[i] + dilations[j] for i, j in pairs
            }),
            "cofactor_rank": rank,
            "exact_relative_differential_order_from_theorem": 1 + 2 * r + rank,
            "cofactor_pairs_zero_based": pairs,
            "nonzero_minor_q_orders": pivot_rows,
            "nonzero_minor_integer_determinant": str(determinant),
            "passed": True,
        })
    result = {
        "status": "PASS",
        "arithmetic": "Python integers and fractions; no floating point",
        "computed_through_q_order": order,
        "purpose": "Specific exact cofactor ranks despite colliding pair sums",
        "checks": checks,
        "scope": [
            "Each nonzero full-size minor is an exact independence certificate.",
            "The source periods are the primitive U source for N=3, 4, or 6.",
            "The general all-N rank theorem is symbolic, not inferred from samples.",
            "This does not provide a Milnor B proof or a moving Hankel norm estimate.",
        ],
    }
    output = Path(__file__).with_name("COFACTOR_RANK_CHECKS.json")
    output.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({
        "status": result["status"],
        "samples": len(checks),
        "relative_orders": [item["exact_relative_differential_order_from_theorem"]
                            for item in checks],
        "output": str(output),
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()
