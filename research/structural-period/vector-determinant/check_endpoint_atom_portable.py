#!/usr/bin/env python3
"""Original stdlib-only QA for the endpoint-atom audit; no numerical periods."""
from fractions import Fraction as F
from math import comb, factorial
from pathlib import Path
import hashlib
import json
import os
import subprocess
import sys

SOURCE = Path(__file__).resolve().parent
STRUCTURAL = SOURCE.parent

def source_path(name):
    if name.startswith('lobachevsky-vector-determinant/'):
        return SOURCE / name.split('/',1)[1]
    if name.startswith('lobachevsky-periodic-functional/'):
        return STRUCTURAL / 'periodic-functional' / name.split('/',1)[1]
    prefix = 'Lobachevsky/research/structural-period/'
    if name.startswith(prefix):
        return STRUCTURAL / name[len(prefix):]
    raise ValueError('unmapped_source_path: ' + name)
EXPECTED = {
    'MOVING_POLE_HANKEL_AND_BEZOUT_RETURN_ZH.md': '2d591cfdbbd3986e53c2493eee8c30a032793d589c8b3e8fea0c0cf2d6ac95e5',
    'PROVENANCE.json': '19bc4657e6dc599894f4f52a38e5484de1d7851de0c08721f092e83bf3ecbec8',
    'check_vector_determinant_exact.py': '7f80b1b6117a8fbe3429916cdaf14257b339f200d5951cf9adae3cc3ce826411',
    'exact-checks.json': '43d40a35f27b8f4646e6b95188bd15d963a46c9c273596a21d21c712b8c878e8',
}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def determinant(a):
    a = [list(map(F, row)) for row in a]
    value = F(1)
    for j in range(len(a)):
        pivot = next((i for i in range(j, len(a)) if a[i][j]), None)
        if pivot is None:
            return F(0)
        if pivot != j:
            a[j], a[pivot] = a[pivot], a[j]
            value = -value
        p = a[j][j]
        value *= p
        for i in range(j + 1, len(a)):
            c = a[i][j] / p
            for k in range(j + 1, len(a)):
                a[i][k] -= c * a[j][k]
    return value


def solve(a, b):
    a = [list(map(F, row)) + [F(v)] for row, v in zip(a, b)]
    size = len(a)
    for j in range(size):
        pivot = next(i for i in range(j, size) if a[i][j])
        a[j], a[pivot] = a[pivot], a[j]
        p = a[j][j]
        a[j] = [x / p for x in a[j]]
        for i in range(size):
            if i != j:
                c = a[i][j]
                a[i] = [x - c * y for x, y in zip(a[i], a[j])]
    return [row[-1] for row in a]


def moment(k, alpha):
    return F(factorial(k) * factorial(alpha), factorial(k + alpha + 1))


def jacobi(j, alpha):
    # P_j^(alpha,0)(2t-1), expanded with exact binomial coefficients.
    out = [F(0)] * (j + 1)
    for k in range(j + 1):
        c = comb(j + alpha, j - k) * comb(j, k)
        for l in range(k + 1):
            out[j - k + l] += c * comb(k, l) * (-1) ** (k - l)
    return out


def inner(a, b, alpha):
    return sum((x * y * moment(i + j, alpha)
                for i, x in enumerate(a) for j, y in enumerate(b)), F(0))


for name, expected in EXPECTED.items():
    assert digest(SOURCE / name) == expected, name
manifest = json.loads((SOURCE / 'PROVENANCE.json').read_text())
manifest_checks = []
for item in manifest['files']:
    path = source_path(item['path'])
    assert len(path.read_bytes()) == item['bytes']
    assert digest(path) == item['sha256']
    manifest_checks.append(item['path'])
environment = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
replay = subprocess.run([sys.executable, str(SOURCE / 'check_vector_determinant_exact.py')],
                        check=True, capture_output=True, text=True, env=environment)
assert json.loads(replay.stdout) == json.loads((SOURCE / 'exact-checks.json').read_text())

orthogonality_checks = 0
kernel_checks = 0
rank_one_checks = 0
signed_capacity_checks = 0
examples = []
for alpha in range(7):
    polynomials = [jacobi(j, alpha) for j in range(7)]
    for j, p in enumerate(polynomials):
        assert sum(p) == comb(j + alpha, j)
        assert p[-1] == comb(2 * j + alpha, j)
        for k, q in enumerate(polynomials):
            assert inner(p, q, alpha) == (F(1, 2 * j + alpha + 1) if j == k else 0)
            orthogonality_checks += 1
    for n in range(9):
        h = n + 1
        gram = [[moment(i + j, alpha) for j in range(h)] for i in range(h)]
        D = determinant(gram)
        kappa = sum(solve(gram, [1] * h))
        formula = F((n + alpha + 1) ** 2, alpha + 1) * comb(n + alpha, n) ** 2
        assert kappa == formula
        assert kappa == sum((2 * j + alpha + 1) * comb(j + alpha, j) ** 2
                            for j in range(h))
        assert 1 / kappa <= moment(2 * n, alpha)
        assert D > 0 and D <= moment(0, alpha) ** h * F(1, 4 ** (n * n))
        kernel_checks += 1
        for xi in (F(0), F(1), F(-1, 3)):
            A = [[x - xi for x in row] for row in gram]
            a = determinant(A)
            b = determinant([[x + 1 for x in row] for row in A]) - a
            assert a == D * (1 - xi * kappa)
            assert b == D * kappa > 0
            assert a / b == -xi + 1 / kappa
            rank_one_checks += 1
            V = moment(0, alpha) + abs(xi)
            # Square the signed-measure Hadamard bound, keeping all arithmetic rational.
            assert a * a <= h ** h * V ** (2 * h) * F(1, 16 ** (n * n))
            signed_capacity_checks += 1
        if alpha in (1, 3) and n in (0, 1, 4, 8):
            examples.append({'alpha': alpha, 'n': n, 'kappa': str(kappa),
                             'normalized_error': str(1 / kappa), 'gram_determinant': str(D)})

for name, expected in EXPECTED.items():
    assert digest(SOURCE / name) == expected, 'source changed during replay: ' + name

print(json.dumps({
    'status': 'passed',
    'source_manifest_entries_matched': len(manifest_checks),
    'original_replay_matches_saved_json': True,
    'orthogonality_checks': orthogonality_checks,
    'endpoint_kernel_checks': kernel_checks,
    'rank_one_and_normalized_ratio_checks': rank_one_checks,
    'signed_capacity_bound_checks': signed_capacity_checks,
    'tested_alpha': list(range(7)),
    'tested_n': list(range(9)),
    'examples': examples,
    'scope': 'Finite exact QA. General statements follow from the audit proofs. No numerical periods.',
    'not_claimed': ['a Lobachevsky relation', 'conjecture proof', 'optimal denominator ideals',
                    'exact Christoffel power asymptotic', 'failure of other auxiliary families'],
}, ensure_ascii=False, indent=2))
