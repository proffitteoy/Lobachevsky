"""Exact finite checks of the primitive spectral projection lemma.

Uses only Python's standard library; full proof is in the accompanying report.
"""
from collections import defaultdict
from fractions import Fraction
from importlib.util import module_from_spec, spec_from_file_location
from math import gcd, lcm
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent
spec = spec_from_file_location("weights", ROOT / "route5-audit" / "weights.py")
weights_module = module_from_spec(spec)
spec.loader.exec_module(weights_module)


def check_case(N, n, p, q):
    active = sorted(a for a, qa in q.items() if qa)
    a0, a1 = active[0], active[-1]
    A0 = lcm(*active)
    e0 = a0 * q[a0]
    assert N >= 4 and N & (N - 1) == 0
    assert n >= 2 and n & (n - 1) == 0
    assert all(a < N // 2 and gcd(a, N) == 1 for a in active)
    assert p > 10 * a0 * N * A0
    assert p % (2 * n) in (1, 2 * n - 1)
    assert all(p % d for d in range(2, int(p**0.5) + 1))
    P, M = 2 * n * N, 2 * n * N * p
    w = weights_module.filter_weights(n)
    c = defaultdict(int)
    for a in active:
        for r, wr in enumerate(w, 1):
            for k in range(p):
                c[a * (2 * n * k + r)] += a * q[a] * wr
                c[a * (2 * n * k + 2 * n - r)] += a * q[a] * wr
            c[N * p * r] -= a * q[a] * wr
    units = [u for u in range(1, M) if gcd(u, M) == 1]
    d4 = {}
    fiber_sum = defaultdict(int)
    for u in units:
        shifted = (u + M // 2) % M
        # d4[u] is exactly four times (Q_2 C)(u).
        d4[u] = c[u] + c[M - u] - c[shifted] - c[M - shifted]
        fiber_sum[u % P] += d4[u]
    # Numerator over common denominator 4(p-1) for Pi C.
    projected_numerator = {
        u: (p - 1) * d4[u] - fiber_sum[u % P] for u in units
    }
    norm_squared = Fraction(
        sum(value * value for value in projected_numerator.values()),
        16 * (p - 1) ** 2,
    )
    pairs = []
    used = set()
    for r in range(1, n, 2):
        k_base = ((1 - r) * pow(2 * n, -1, A0)) % A0 if A0 > 1 else 0
        delta = N * A0 // 2
        kk = [k_base + j * delta for j in range(4)]
        eligible = [j for j, k in enumerate(kk) if (2 * n * k + r) % p]
        assert len(eligible) >= 3
        je = next(j for j in eligible if j % 2 == 0)
        jo = next(j for j in eligible if j % 2 == 1)
        te = a0 * (2 * n * kk[je] + r)
        to = a0 * (2 * n * kk[jo] + r)
        uo = to + M // 2
        wr = w[r - 1]
        assert kk[je] < p and kk[jo] < p
        assert gcd(te, M) == gcd(to, M) == gcd(uo, M) == 1
        assert c[te] == c[to] == e0 * wr
        assert c[M // 2 - te] == c[M // 2 - to] == 0
        assert d4[te] == e0 * wr and d4[uo] == -e0 * wr
        assert te % P == uo % P
        difference = Fraction(
            projected_numerator[te] - projected_numerator[uo], 4 * (p - 1)
        )
        assert difference == Fraction(e0 * wr, 2)
        assert te not in used and uo not in used
        used.update((te, uo))
        assert abs(wr) >= 2 * n
        pairs.append({"r": r, "t_even": te, "u_odd": uo, "difference": str(difference)})
    required = Fraction(e0 * e0 * sum(w[r - 1] ** 2 for r in range(1, n, 2)), 8)
    assert norm_squared >= required
    return {
        "N": N, "n": n, "p": p, "q": q, "M": M,
        "unit_count": len(units), "weights": w, "pairs": pairs,
        "projected_norm_squared": str(norm_squared),
        "theorem_lower_bound_squared": str(required), "all_checks_passed": True,
    }


if __name__ == "__main__":
    cases = [
        (4, 2, 53, {1: 1}),
        (8, 8, 257, {1: 2, 3: -1}),
        (8, 4, 769, {1: 0, 3: -2}),
    ]
    results = [check_case(*args) for args in cases]
    output_path = ROOT / "route5-spectral-coefficient-results.json"
    output_path.write_text(json.dumps(results, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"cases": len(results), "all_checks_passed": True,
                      "results": str(output_path)}, ensure_ascii=False))
