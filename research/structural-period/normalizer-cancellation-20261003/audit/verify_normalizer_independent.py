#!/usr/bin/env python3
"""Small independent exact audit; Python standard library only.

No producer module, SymPy, HNF/SNF, external call, or large scan is executed.
Original weighted partial sums are rebuilt in Q[t]/(t^3-t^2-2t+1).
Ideal indices use gcds of all maximal minors, independently of producer HNF.
"""
from fractions import Fraction as Q
from hashlib import sha256, sha1
from itertools import combinations, product
from math import comb, gcd, lcm, isqrt
from pathlib import Path
import json
import platform

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
CHECKS = []


def check(label, condition):
    if not condition:
        raise AssertionError(label)
    CHECKS.append(label)


ZERO = (Q(0), Q(0), Q(0))
ONE = (Q(1), Q(0), Q(0))
THETA = (Q(0), Q(1), Q(0))
BASIS = (ONE, THETA, (Q(0), Q(0), Q(1)))


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def scale(c, a):
    return tuple(c * x for x in a)


def mul(a, b):
    c = [Q(0)] * 5
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i + j] += x * y
    # theta^3 = theta^2 + 2 theta - 1.
    for j in (4, 3):
        c[j - 1] += c[j]
        c[j - 2] += 2 * c[j]
        c[j - 3] -= c[j]
    return tuple(c[:3])


def det(a):
    return (a[0][0] * (a[1][1] * a[2][2] - a[1][2] * a[2][1])
            - a[0][1] * (a[1][0] * a[2][2] - a[1][2] * a[2][0])
            + a[0][2] * (a[1][0] * a[2][1] - a[1][1] * a[2][0]))


def multiplication_matrix(a):
    columns = [mul(a, e) for e in BASIS]
    return [[columns[j][i] for j in range(3)] for i in range(3)]


def index_from_minors(D, v):
    """[O : D O + v O], with O = Z[theta]."""
    columns = [scale(D, e) for e in BASIS] + [mul(v, e) for e in BASIS]
    minors = []
    for indices in combinations(range(6), 3):
        value = det([[columns[j][i] for j in indices] for i in range(3)])
        if value.denominator != 1:
            raise AssertionError("nonintegral ideal generator")
        minors.append(int(value))
    return gcd(*minors), minors


def ideal_data(B, A, D):
    v = scale(D, B)
    g0, minors0 = index_from_minors(D, v)
    g1, minors1 = index_from_minors(A * D, v)
    check("ideal index g0 divides g1", g1 % g0 == 0)
    C = g1 // g0
    check("C divides A^3", A**3 % C == 0)
    return {"D": str(D), "V": [str(x) for x in v],
            "g0": str(g0), "g1": str(g1), "C": str(C),
            "denominator_norm_B": str(D**3 // g0),
            "denominator_norm_b": str((A * D)**3 // g1),
            "minors_D_I_V": list(map(str, minors0)),
            "minors_AD_I_V": list(map(str, minors1))}


def modq(q, n):
    return q.numerator * pow(q.denominator, -1, n) % n


def evaluate(a, z, n):
    return sum(modq(c, n) * pow(z, j, n) for j, c in enumerate(a)) % n


def poly(z):
    return z**3 - z**2 - 2 * z + 1


def solve_mod(matrix, rhs, p):
    rows = [[v % p for v in row] + [b % p] for row, b in zip(matrix, rhs)]
    for j in range(len(rows)):
        pivot = next(k for k in range(j, len(rows)) if rows[k][j])
        rows[j], rows[pivot] = rows[pivot], rows[j]
        rows[j] = [v * pow(rows[j][j], -1, p) % p for v in rows[j]]
        for k in range(len(rows)):
            if k != j:
                c = rows[k][j]
                rows[k] = [(a - c * b) % p for a, b in zip(rows[k], rows[j])]
    return [row[-1] for row in rows]


def main():
    manifest = json.loads((ROOT / "MANIFEST.json").read_text())
    hashes = {}
    for name, expected in manifest["files"].items():
        actual = sha256((ROOT / name).read_bytes()).hexdigest()
        check("producer input hash: " + name, actual == expected)
        hashes[name] = actual
    hashes["MANIFEST.json"] = sha256((ROOT / "MANIFEST.json").read_bytes()).hexdigest()
    provenance = json.loads((HERE / "inputs/SOURCE_PROVENANCE.json").read_text())
    for row in provenance["files"]:
        raw = (HERE / row["local_path"]).read_bytes()
        digest = sha256(raw).hexdigest()
        blob = sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
        check("original source hash: " + row["original_path"], digest == row["sha256"])
        check("original source git blob: " + row["original_path"], blob == row["git_blob_sha1"])
        hashes["audit/" + row["local_path"]] = digest
    core_raw = (ROOT / "inputs/core.py").read_bytes()
    core_prov = json.loads((ROOT / "inputs/PROVENANCE.json").read_text())
    check("frozen core Git blob", sha1(b"blob " + str(len(core_raw)).encode() + b"\0" + core_raw).hexdigest() == core_prov["git_blob_sha1"])

    cert = json.loads((ROOT / "split-prime-mechanism.json").read_text())
    M, h, r, m, p = 14, 7, 3, 1, 43
    T = 4 * h * m + r
    weights = [comb(3 * m, j) * comb(4 * m + j, 3 * m) for j in range(3 * m + 1)]
    A = sum(weights)
    check("original parameters and weights", (T, A, weights) == (31, 129, [4, 30, 60, 35]))
    check("p prime, large, normalizer-only", all(p % d for d in range(2, isqrt(p) + 1)) and p > T and A % p == 0 and A % p**2 != 0)
    check("certificate parameters", all(cert[k] == v for k, v in {"M": M, "m": m, "p": p, "T": T, "A_m": A}.items()))
    check("cubic irreducible over Q", poly(1) != 0 and poly(-1) != 0)
    # Discriminant of x^3 + b x^2 + c x + d.
    b, c, d = -1, -2, 1
    discriminant = b*b*c*c - 4*c**3 - 4*b**3*d - 27*d*d + 18*b*c*d
    check("order discriminant 49", discriminant == 49)
    check("f(x+5) is Eisenstein at 7", [3*5-1, 3*25-10-2, poly(5)] == [14, 63, 91] and poly(5) % 49 != 0)

    # u_k = (zeta^k-zeta^-k)/(zeta-zeta^-1), rebuilt by Chebyshev recurrence.
    us = [ZERO, ONE]
    for k in range(2, 5 * T + M + 1):
        us.append(add(mul(THETA, us[-1]), scale(-1, us[-2])))
    check("u_k period 14", all(us[k + M] == us[k] for k in range(len(us) - M)))
    check("u_k half-period sign", all(us[k + h] == scale(-1, us[k]) for k in range(len(us) - h)))

    def harmonic(q, k):
        ans = ZERO
        for v, a in zip(q, (1, 3, 5)):
            ans = add(ans, scale(v, us[(a * k) % M]))
        return ans

    def original_sum(q):
        ans = ZERO
        for j, w in enumerate(weights):
            for k in range(1, h * (m + j) + r + 1):
                ans = add(ans, scale(Q(w, k*k), harmonic(q, k)))
        return ans

    def tail_sum(q):
        ans = ZERO
        for k in range(1, T + 1):
            J = max(0, (k - r + h - 1) // h - m)
            ans = add(ans, scale(Q(sum(weights[J:]), k*k), harmonic(q, k)))
        return ans

    columns = [original_sum(q) for q in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]
    check("original double sum equals reordered full cutoff", all(columns[j] == tail_sum(tuple(int(i == j) for i in range(3))) for j in range(3)))
    G = [[columns[j][i] for j in range(3)] for i in range(3)]
    Gmod = [[modq(x, p) for x in row] for row in G]
    check("coefficient matrix determinant is p-unit", det(Gmod) % p == 10)
    roots = [z for z in range(p) if poly(z) % p == 0]
    check("all three roots simple", roots == cert["roots_mod_p"] and all((3*z*z-2*z-2) % p for z in roots))
    E = [[evaluate(col, z, p) for col in columns] for z in roots]
    check("branch matrix matches certificate", E == cert["branch_evaluation_matrix_mod_p"])
    check("branch matrix determinant 27", det(E) % p == cert["matrix_determinant_mod_p"] == 27)
    check("Vandermonde converts coefficient matrix correctly", det(E) % p == det([[1, z, z*z] for z in roots]) * det(Gmod) % p)

    sharp = solve_mod(E, [1, 0, 0], p)
    idx = next(i for i, v in enumerate(sharp) if v)
    sharp = [v * pow(sharp[idx], -1, p) % p for v in sharp]
    sharp = [v if v <= p//2 else v-p for v in sharp]
    check("CRT direction independently recovered", sharp == [1, 9, -10] and gcd(*sharp) == 1)
    L = lcm(*range(1, T + 1))
    D = L * L
    check("clearing denominator prime to p", D % p != 0)
    examples = []
    for q, expected in zip(((1, -1, 1), tuple(sharp)), cert["examples"]):
        B = original_sum(q)
        check("example primitive and nonzero", gcd(*q) == 1 and B != ZERO)
        norm_U27 = det(multiplication_matrix(harmonic(q, 27)))
        check("unique k27 term has a 3-adic unit numerator", norm_U27.denominator == 1 and int(norm_U27) % 3 != 0 and weights[3] % 3 != 0)
        ideal = ideal_data(B, A, D)
        reduced_D = lcm(*(x.denominator for x in B))
        reduced = ideal_data(B, A, reduced_D)
        check("global C matches certificate", list(q) == expected["q"] and ideal["C"] == expected["C_m"])
        check("ideal result independent of scalar clearing denominator", all(ideal[k] == reduced[k] for k in ("C", "denominator_norm_B", "denominator_norm_b")))
        vals = []
        for z in roots:
            z2 = next(z + p*j for j in range(p) if poly(z+p*j) % p**2 == 0)
            val = evaluate(B, z2, p*p)
            vp = 0 if val % p else (1 if val else ">=2")
            vals.append({"root_mod43": z, "root_mod1849": z2, "B_mod1849": val, "valuation": vp})
        check("all branch values and exact valuations", vals == expected["branch_values"])
        check("all-prime denominator norm identity", int(ideal["denominator_norm_b"]) * int(ideal["C"]) == int(ideal["denominator_norm_B"]) * A**r)
        scaling = []
        for g in (2, 3, 6, 43, 129):
            Cg = int(ideal_data(scale(g, B), A, D)["C"])
            C = int(ideal["C"])
            check("fixed-scaling divisibility regression", Cg % C == 0 and g**r % (Cg//C) == 0)
            scaling.append({"g": g, "C_gq": str(Cg), "ratio": str(Cg//C)})
        examples.append({"q": q, "B_power_basis": list(map(str, B)), "ideal_via_all_maximal_minors": ideal,
                         "minimal_scalar_denominator": str(reduced_D), "branch_values": vals, "fixed_scaling_checks": scaling,
                         "norm_U27": str(norm_U27), "valuation_at_every_prime_above_3": -6})

    harmonics = [{"k": k, "coordinates": list(map(str, harmonic((1, -1, 1), k))),
                  "norm": str(det(multiplication_matrix(harmonic((1, -1, 1), k))))} for k in range(M)]
    check("U_q(1) exact polynomial", harmonic((1, -1, 1), 1) == (Q(2), Q(1), Q(-1)))
    check("complete period zero classes", [v["k"] for v in harmonics if v["norm"] == "0"] == [0, 7])
    check("all nonzero harmonic coefficients units", all(v["norm"] in ("-1", "1") for v in harmonics if v["k"] not in (0, 7)))
    check("period norms match certificate", [{"k": v["k"], "norm": v["norm"]} for v in harmonics[1:]] == cert["harmonic_norms_first_q"])
    # Regression of the two scalar valuation identities, including negative t.
    valuation_checks = 0
    for a, b, t in product(range(7), range(7), range(-8, 9)):
        f = lambda x: min(a, max(x, 0))
        if not (0 <= f(t+b)-f(t) <= b and max(0,a-t)-max(0,-t) == a-f(t)):
            raise AssertionError("valuation identity")
        valuation_checks += 1
    check("scalar valuation identity regression", valuation_checks == 833)

    result = {"status": "PASS", "python": platform.python_version(), "source_commit": manifest["source_commit"],
              "method": "standard-library Fraction polynomial ring; original j,k double sum; gcd of all 20 maximal ideal minors; no producer imports or HNF",
              "scope": "Exact M14 m1 examples and proof audit support. No large scan rerun and no fixed-q asymptotic claim.",
              "input_sha256": hashes, "assertions_passed": len(CHECKS), "assertions": CHECKS,
              "parameters": {"M": M, "m": m, "p": p, "T": T, "A": A, "weights": weights, "L": str(L)},
              "G_power_basis_mod43": Gmod, "det_G_mod43": det(Gmod) % p,
              "branch_matrix_mod43": E, "det_branch_matrix_mod43": det(E) % p,
              "G_power_basis_rational": [[str(x) for x in row] for row in G],
              "harmonic_period": harmonics, "examples": examples,
              "valuation_identity_test_cases": valuation_checks}
    (HERE / "normalizer-independent-results.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"status": result["status"], "assertions_passed": len(CHECKS),
                      "C_values": [e["ideal_via_all_maximal_minors"]["C"] for e in examples],
                      "det_G_mod43": result["det_G_mod43"], "det_branch_matrix_mod43": result["det_branch_matrix_mod43"]}, indent=2))


if __name__ == "__main__":
    main()
