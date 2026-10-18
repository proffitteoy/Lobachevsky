"""Exact local Schur continuation; finite checks do not prove asymptotic budgets.

Run with Python 3.12 and SymPy. Frozen sources are imported without running their
entry points. --output must name a new file so retained evidence is never replaced.
"""
from __future__ import annotations

import argparse
from fractions import Fraction
from functools import lru_cache
import hashlib
import json
import math
from pathlib import Path
import platform
import sys

import sympy as sp

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "schur-hankel-20261009"
sys.path.insert(0, str(SOURCE))
from local_arithmetic import CyclotomicRing, finite_matrices, lift_root

PRECISION = 5


def inverse(A, p, modulus):
    n = len(A)
    B = [[int(x) % modulus for x in row] + [int(i == j) for j in range(n)]
         for i, row in enumerate(A)]
    for j in range(n):
        k = next(i for i in range(j, n) if B[i][j] % p)
        B[j], B[k] = B[k], B[j]
        u = pow(B[j][j], -1, modulus)
        B[j] = [x * u % modulus for x in B[j]]
        for i in range(n):
            if i != j:
                t = B[i][j]
                B[i] = [(x - t * y) % modulus for x, y in zip(B[i], B[j])]
    return [row[n:] for row in B]


def product(A, B, modulus):
    return [[sum(x * y for x, y in zip(row, col)) % modulus
             for col in zip(*B)] for row in A]


def matvec(A, v, modulus):
    return [sum(x * y for x, y in zip(row, v)) % modulus for row in A]


def dot(x, y, modulus):
    return sum(a * b for a, b in zip(x, y)) % modulus


def kernel(A, p):
    A = [[x % p for x in row] for row in A]
    n, pivots, row = len(A), [], 0
    for j in range(n):
        k = next((i for i in range(row, n) if A[i][j]), None)
        if k is None:
            continue
        A[row], A[k] = A[k], A[row]
        u = pow(A[row][j], -1, p)
        A[row] = [x * u % p for x in A[row]]
        for i in range(n):
            if i != row:
                t = A[i][j]
                A[i] = [(x - t * y) % p for x, y in zip(A[i], A[row])]
        pivots.append(j)
        row += 1
        if row == n:
            break
    basis = []
    for j in range(n):
        if j not in pivots:
            v = [0] * n
            v[j] = 1
            for i, c in enumerate(pivots):
                v[c] = -A[i][j] % p
            basis.append((v, j))
    return basis


def valuation(x, p, precision=PRECISION):
    x %= p ** precision
    if not x:
        return f">={precision}"
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v


@lru_cache(None)
def coefficients(M, q):
    ring = CyclotomicRing(M)
    I = [a for a in range(1, M // 2) if math.gcd(a, M) == 1]
    U = [tuple(sum(qa * ring.u[(a * k) % M][i] for a, qa in zip(I, q))
               for i in range(ring.d)) for k in range(M)]
    k0 = next(k for k in range(1, M // 2) if U[k] != ring.zero)
    return ring, U, k0


def legal(M, k0, n, p):
    T = M * (n - 1)
    return k0 * p < T < (k0 + 1) * p and p > n - 1 and p * p > T and p > k0


@lru_cache(None)
def matrices(M, q, p, z, n):
    ring, U, k0 = coefficients(M, q)
    assert legal(M, k0, n, p)
    modulus = p ** PRECISION
    data = finite_matrices(ring, U, M, n, k0, p, z, PRECISION)
    assert data is not None
    B = data["matrix_B_mod_pE"]
    ell = (k0 * p + M - 1) // M
    C = [row[ell:] for row in B[:ell]]
    H = [row[ell:] for row in B[ell:]]
    Hi = inverse(H, p, modulus)
    CHi = product(C, Hi, modulus)
    correction = product(CHi, list(map(list, zip(*C))), modulus)
    S = [[(B[i][j] - correction[i][j]) % modulus for j in range(ell)]
         for i in range(ell)]
    assert [[x % p for x in row] for row in S] == data["matrix_S_mod_p"]
    # Deliberately ignore the legacy precision-3 valuation metadata.
    return B, S, Hi, C, ell, k0


def scalar(S, v, pivot, p):
    modulus = p ** PRECISION
    J = [i for i in range(len(S)) if i != pivot]
    E = [[S[i][j] for j in J] for i in J]
    Ei = inverse(E, p, modulus)
    Sv = matvec(S, v, modulus)
    b = [Sv[i] for i in J]
    r = (dot(v, Sv, modulus) - dot(b, matvec(Ei, b, modulus), modulus)) % modulus
    return r, Ei, b, J


def check_step(M, q, p, z, n):
    modulus = p ** PRECISION
    B, S, Hi, C, ell, k0 = matrices(M, q, p, z, n)
    B1, S1, _, _, _, _ = matrices(M, q, p, z, n + 1)
    assert [row[:n] for row in B1[:n]] == B
    h = [B1[i][n] for i in range(ell, n)]
    x = [B1[i][n] for i in range(ell)]
    Hih = matvec(Hi, h, modulus)
    w = [(a - b) % modulus for a, b in zip(x, matvec(C, Hih, modulus))]
    delta = (B1[n][n] - dot(h, Hih, modulus)) % modulus
    assert delta % p
    lam = -pow(delta, -1, modulus) % modulus
    assert S1 == [[(S[i][j] + lam * w[i] * w[j]) % modulus
                   for j in range(ell)] for i in range(ell)]
    ring, U, _ = coefficients(M, q)
    nu = ring.eval(U[(p * k0) % M], z, p)
    assert delta % p == -nu * pow(k0 * k0, -1, p) % p
    cauchy = [pow(n - a, -1, p) for a in range(ell)]
    assert [t % p for t in w] == [nu * pow(k0 * M, -1, p) * t % p for t in cauchy]
    item = {"M": M, "q": q, "p": p, "z": z, "n": n,
            "ell": ell, "full_precision_update": True}
    ker, ker1 = kernel(S, p), kernel(S1, p)
    item["nullities"] = [len(ker), len(ker1)]
    if len(ker) == 1:
        v, pivot = ker[0]
        pairing = dot(v, cauchy, p)
        item["forward_pairing"] = pairing
        assert (pairing != 0) == (len(ker1) == 0)
        r, Ei, b, J = scalar(S, v, pivot, p)
        item["eta"] = valuation(r, p)
        if len(ker1) == 1:
            assert ker1[0] == ker[0]
            assert all(t % p == 0 for t in b)
            u, t = [w[j] for j in J], dot(v, w, modulus)
            assert t % p == 0
            gamma = (1 + lam * dot(u, matvec(Ei, u, modulus), modulus)) % modulus
            assert gamma % p
            epsilon = (t - dot(u, matvec(Ei, b, modulus), modulus)) % modulus
            r1, _, _, _ = scalar(S1, v, pivot, p)
            assert r1 == (r + lam * pow(gamma, -1, modulus) * epsilon * epsilon) % modulus
            assert (r1 - r) % (p * p) == 0
            item["persistent"] = {"kernel": v, "scalar_mod_pE": [r, r1],
                                  "scalar_mod_p2": [r % (p*p), r1 % (p*p)],
                                  "epsilon": epsilon, "eta": [valuation(r, p), valuation(r1, p)],
                                  "square_identity": True}
    if len(ker1) == 1:
        v1, pivot1 = ker1[0]
        item["eta_next"] = valuation(scalar(S1, v1, pivot1, p)[0], p)
        # Reverse rank-one determinant identity also characterizes escape.
        backward_pairing = dot(v1, cauchy, p)
        assert (backward_pairing != 0) == (len(ker) == 0)
        item["backward_pairing"] = backward_pairing
    return item


def rational_rebuild(M, q, p, z, n):
    """Rebuild unscaled A over Q[Z]/Phi_M using Fraction, then scale and reduce."""
    ring, U, k0 = coefficients(M, q)
    modulus = p ** PRECISION
    root = lift_root(z, M, p, PRECISION)
    ell = (k0 * p + M - 1) // M
    first = [Fraction(0)] * ring.d
    second = first[:]
    sums1, sums2 = [first[:]], [second[:]]
    for k in range(1, M * (n - 1) + 1):
        first = [a + Fraction(b, k) for a, b in zip(first, U[k % M])]
        second = [a + Fraction(b, k*k) for a, b in zip(second, U[k % M])]
        if k % M == 0:
            sums1.append(first[:])
            sums2.append(second[:])
    def evaluate(vector):
        assert all(a.denominator % p for a in vector)
        return sum(a.numerator * pow(a.denominator, -1, modulus) * pow(root, i, modulus)
                   for i, a in enumerate(vector)) % modulus
    B = []
    for a in range(n):
        row = []
        for b in range(n):
            scale = p ** (int(a >= ell) + int(b >= ell))
            if a == b:
                vector = [-scale * x for x in sums2[a]]
            else:
                vector = [scale * (y - x) / (M * (b-a)) for x, y in zip(sums1[a], sums1[b])]
            row.append(evaluate(vector))
        B.append(row)
    assert B == matrices(M, q, p, z, n)[0]
    integer_det = int(sp.Matrix(B).det(method="domain-ge"))
    return {"M": M, "q": q, "p": p, "z": z, "n": n,
            "all_rational_entries_match": True,
            "integer_representative_det_valuation": valuation(integer_det, p),
            "det_over_p2_mod_p": integer_det // (p*p) % p if integer_det % (p*p) == 0 else None}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.output.exists():
        parser.error("output exists; choose a new path to preserve retained evidence")
    frozen = json.loads((SOURCE / "schur_scan.json").read_text(encoding="utf-8"))["singular_cases"]
    steps = set()
    for case in frozen:
        M, q, p, z, n = case["M"], tuple(case["q"]), case["p"], case["z"], case["n"]
        B, S, _, _, ell, k0 = matrices(M, q, p, z, n)
        ker = kernel(S, p)
        assert len(ker) == 1
        v, pivot = ker[0]
        assert valuation(scalar(S, v, pivot, p)[0], p) == case["extra_valuation"]
        for start in (n-1, n):
            if legal(M, k0, start, p) and legal(M, k0, start+1, p):
                steps.add((M, q, p, z, start))
    updates = [check_step(*case) for case in sorted(steps)]
    direct = [rational_rebuild(8, (1, -2), 17, 9, n) for n in (4, 5)]
    direct += [rational_rebuild(10, (1, -1), 181, 46, n) for n in (31, 32, 33)]
    assert [r["integer_representative_det_valuation"] for r in direct] == [1, 1, 0, 2, 0]
    assert direct[3]["det_over_p2_mod_p"] == 47
    # Negative control: second-layer stability does not extend to the third.
    p = 17
    lam = Fraction(p-1, 2-p)
    r0 = Fraction(p*p)
    r1 = r0 + lam*p*p - (lam*p)**2/(1+lam)
    assert r1 == p**3 and (1+lam).numerator % p
    assert all(x.denominator % p for x in (lam, 1+lam))
    sources = [SOURCE / "local_arithmetic.py", SOURCE / "schur_scan.json",
               SOURCE / "REPORT_READABLE_ZH.md", Path(__file__).resolve()]
    out = {"scope": "fixed finite split-prime branches; no asymptotic or whole-denominator claim",
           "environment": {"python": platform.python_version(), "sympy": sp.__version__,
                           "platform": platform.platform(), "precision": PRECISION,
                           "arithmetic": "Python arbitrary-precision integers and exact Fraction"},
           "sources": {str(p.relative_to(HERE.parent)): hashlib.sha256(p.read_bytes()).hexdigest()
                       for p in sources},
           "frozen_singular_cases_rechecked": len(frozen),
           "distinct_full_precision_steps": len(updates),
           "persistent_corank_one_steps": sum("persistent" in x for x in updates),
           "updates": updates, "independent_rational_rebuilds": direct,
           "higher_layer_negative_control": {"p": p, "lambda": str(lam), "scalar": [int(r0), int(r1)],
                                              "eta": [2, 3], "scope": "generic local algebra, not natural A_n"}}
    with args.output.open("x", encoding="utf-8", newline="\n") as stream:
        json.dump(out, stream, ensure_ascii=False, indent=2)
        stream.write("\n")
    print(json.dumps({"output": str(args.output), "singular_cases": len(frozen),
                      "full_precision_steps": len(updates), "persistent_steps": out["persistent_corank_one_steps"],
                      "rational_rebuilds": len(direct), "all_checks_passed": True}, ensure_ascii=False))


if __name__ == "__main__":
    main()
