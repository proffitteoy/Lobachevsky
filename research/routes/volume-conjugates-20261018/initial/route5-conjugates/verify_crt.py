"""Exact finite-field checks for CRT_RELATIVE_RESULTANT_ZH.md.

No floating-point values and no hypothetical zero volume are used.
These finite checks verify implementations, not the all-parameter proofs.
"""

from fractions import Fraction
from functools import reduce
from math import gcd, lcm
from pathlib import Path
import json
import platform


def primality(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def prime_divisors(n):
    answer = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            answer.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        answer.append(n)
    return answer


def primitive_root(p):
    factors = prime_divisors(p - 1)
    for g in range(2, p):
        if all(pow(g, (p - 1) // ell, p) != 1 for ell in factors):
            return g
    raise AssertionError("No primitive root")


def mulpoly(a, b):
    c = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            c[i + j] += ai * bj
    return c


def weights(n):
    v = []
    for k in range(n):
        poly = [Fraction(1)]
        for h in range(n):
            if h != k:
                poly = mulpoly(
                    poly,
                    [Fraction(-h * h, k * k - h * h),
                     Fraction(n * n, k * k - h * h)],
                )
        v.append(sum(c / (2 * j + 1) for j, c in enumerate(poly)))
    den = lcm(*(x.denominator for x in v))
    w = [int(x * den) for x in reversed(v)]
    common = reduce(gcd, map(abs, w))
    w = [x // common for x in w]
    assert sum(w) > 0
    return w


def product(values, modulus):
    out = 1
    for value in values:
        out = out * value % modulus
    return out


def noncentral(n, r, p):
    full = [2 * n * k + r for k in range(p)]
    full += [2 * n * k + 2 * n - r for k in range(p)]
    central = sorted(t for t in full if t % p == 0)
    assert central == sorted([p * r, p * (2 * n - r)])
    return [t for t in full if t % p]


def node(N, n, m, a, r, root, modulus):
    conductor = 2 * n * N * m
    # N is even. This is the exact root-unit phase, not an absolute value.
    phase_exp = N * m * (r + n) // 2 - n * a * m * m
    out = pow(root, phase_exp % conductor, modulus)
    for k in range(m):
        for t in (2 * n * k + r, 2 * n * k + 2 * n - r):
            out = out * (1 - pow(root, a * t % conductor, modulus)) % modulus
    den = (1 - pow(root, N * m * r % conductor, modulus)) % modulus
    return out * pow(den, -1, modulus) % modulus


def valuation2(n):
    result = 0
    while n % 2 == 0:
        result += 1
        n //= 2
    return result


def orientation(N, n, q, w):
    e, s = valuation2(N), valuation2(n)
    odd = N // 2**e
    B = Fraction(0)
    for r, wr in enumerate(w, 1):
        B += wr * Fraction(2**valuation2(r), 2**s) * (
            Fraction(int(r % odd == 0) + int((2 * n - r) % odd == 0), 2**e) - 1
        )
    S = sum(a * qa for a, qa in q.items())
    return (1 if S * B >= 0 else -1), B


def run_case(N, n, p, q):
    M = 2 * n * N
    assert primality(p) and p % M == 1 and p > max(q)
    w = weights(n)
    epsilon, B2 = orientation(N, n, q, w)
    E = {(a, r): epsilon * a * qa * w[r-1]
         for a, qa in q.items() for r in range(1, n + 1)}
    sets = {r: noncentral(n, r, p) for r in range(1, n + 1)}

    # Every relative embedding is checked in a characteristic where all
    # roots of unity involved split. This checks exact identities mod ell.
    conductor = M * p
    multiple = 1
    while not primality(multiple * conductor + 1):
        multiple += 1
    ell = multiple * conductor + 1
    root = pow(primitive_root(ell), multiple, ell)
    eta = pow(root, p, ell)
    rho = pow(root, M, ell)
    d = (1 - p) // M
    base_nodes = {(a, r): node(N, n, 1, a, r, eta, ell) for a, r in E}
    Z0 = product((pow(base_nodes[key], exp, ell) for key, exp in E.items()), ell)
    bvalues = [1 + M * j for j in range(p) if (1 + M * j) % p]
    assert len(bvalues) == p - 1
    unit_norms = {key: 1 for key in E}
    norm_Z = norm_B = norm_difference = norm_numerator = 1
    node_checks = 0
    crt_checks = 0
    for b in bvalues:
        rootb = pow(root, b, ell)
        A = B = 1
        Z_direct = 1
        for (a, r), exp in E.items():
            unit = product((1 - pow(rootb, a * t % conductor, ell) for t in sets[r]), ell)
            direct_node = node(N, n, p, a, r, rootb, ell)
            assert direct_node * pow(base_nodes[a, r], -1, ell) % ell == unit
            node_checks += 1
            if b in bvalues[:3]:
                x = pow(rho, b % p, ell)
                polynomial_value = product(
                    (1 - pow(eta, a * t % M, ell) * pow(x, (d * a * t) % p, ell)
                     for t in sets[r]), ell)
                assert polynomial_value == unit
                crt_checks += 1
            unit_norms[a, r] = unit_norms[a, r] * unit % ell
            Z_direct = Z_direct * pow(direct_node, exp, ell) % ell
            if exp >= 0:
                A = A * pow(unit, exp, ell) % ell
            else:
                B = B * pow(unit, -exp, ell) % ell
        Z = Z0 * A * pow(B, -1, ell) % ell
        assert Z == Z_direct
        norm_Z = norm_Z * Z % ell
        norm_B = norm_B * B % ell
        norm_difference = norm_difference * (Z - 1) % ell
        norm_numerator = norm_numerator * (Z0 * A - B) % ell
    assert all(value == 1 for value in unit_norms.values())
    assert norm_Z == pow(Z0, p - 1, ell)
    assert norm_B == 1
    assert norm_difference == norm_numerator

    # At characteristic p, directly check U(1)=Delta^((p-1)/N)
    # at every embedding of the base cyclotomic field.
    gp = primitive_root(p)
    eta0 = pow(gp, (p - 1) // M, p)
    evaluation_checks = admissible_residues = excluded_residues = 0
    for c in range(1, M):
        if gcd(c, M) != 1:
            continue
        etac = pow(eta0, c, p)
        Z0c = product((pow(node(N, n, 1, a, r, etac, p), exp, p)
                      for (a, r), exp in E.items()), p)
        A1 = B1 = 1
        for (a, r), exp in E.items():
            value = product((1 - pow(etac, a * t % M, p) for t in sets[r]), p)
            z = pow(etac, N * a * r % M, p)
            Delta = (2 - z - pow(z, -1, p)) % p
            assert value == pow(Delta, (p - 1) // N, p)
            evaluation_checks += 1
            if exp >= 0:
                A1 = A1 * pow(value, exp, p) % p
            else:
                B1 = B1 * pow(value, -exp, p) % p
        G1 = (Z0c * A1 - B1) % p
        resultant_residue = pow(G1, p - 1, p)
        if pow(Z0c, N, p) != 1:
            assert resultant_residue == 1
            admissible_residues += 1
        else:
            excluded_residues += 1
    return {
        "N": N, "n": n, "p": p, "q": q, "weights": w,
        "orientation": epsilon, "B2": str(B2),
        "split_test_prime": ell, "relative_embeddings": len(bvalues),
        "exact_node_phase_and_unit_checks": node_checks,
        "exact_CRT_polynomial_checks": crt_checks,
        "exact_evaluation_at_one_checks": evaluation_checks,
        "base_embeddings_satisfying_sufficient_nonvanishing": admissible_residues,
        "base_embeddings_outside_sufficient_condition": excluded_residues,
        "unit_relative_norm_checks": len(unit_norms),
        "relative_norm_and_difference_identities": "passed",
        "absolute_integer_norm_computed": False,
    }


def main():
    cases = [(4, 2, 17, {1: 1}),
             (6, 2, 73, {1: -1}),
             (10, 2, 41, {1: 1, 3: -1}),
             (12, 2, 97, {1: 1, 5: -1}),
             (12, 4, 193, {1: 1, 5: -1})]
    results = [run_case(*case) for case in cases]
    for s in range(2, 101):
        t = s + 1
        assert (s*s - 1) * (t*t - 1) == (s*s + s - 1)**2 - 1
        assert (2 - 2*s*t)**2 - 4*(s*s - 1)*(t*t - 1) == 4
    output = {
        "python": platform.python_version(),
        "arithmetic": "Python integers and fractions.Fraction; exact finite fields",
        "precision": "exact; no floating point",
        "cases": results,
        "quadratic_unit_model_exact_integer_checks": 99,
        "proves_general_conjecture": False,
    }
    path = Path(__file__).with_name("crt-results.json")
    if path.exists():
        raise FileExistsError(path)
    path.write_text(json.dumps(output, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(output, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
