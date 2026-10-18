"""Exact finite checks for the dense-zero Hankel family (not a proof of its budget).
Run: py -3.12 check.py --output NEW.json. Requires SymPy; refuses overwrite.
"""
from __future__ import annotations
import argparse
from fractions import Fraction as F
import hashlib
import json
import math
from pathlib import Path
import platform
import sympy as sp

T = sp.Symbol("t")
Z = sp.sqrt(3)
HERE = Path(__file__).resolve().parent


def harmonic(n):
    return sum((F(1, k) for k in range(1, n + 1)), F(0))


def residues(a, b, s, M=12):
    c = [math.comb(a, j)**2 * math.comb(M*j+b, b)**s for j in range(a+1)]
    e = [c[j]*(-s*(harmonic(M*j+b)-harmonic(M*j))
              +F(2, M)*(harmonic(j)-harmonic(a-j))) for j in range(a+1)]
    return c, e


def period(k, q):
    u = [0, 1, Z, 2, Z, 1, 0, -1, -Z, -2, -Z, -1]
    return q[0]*u[k % 12] + q[1]*u[(5*k) % 12]


def matrix(n, q, A=3, B=1, C=1, s=2):
    a, b, d = A*n, B*n, C*n
    c, e = residues(a, b, s)
    H1, H2 = [sp.Integer(0)], [sp.Integer(0)]
    for k in range(1, 12*a+1):
        u = sp.sympify(period(k, q))
        H1.append(H1[-1]+u/k)
        H2.append(H2[-1]+u/k**2)
    polynomials = [sp.Rational(1, math.factorial(i))*sp.prod(T-k for k in range(i)) for i in range(d)]
    values = [[P.subs(T, -12*j) if hasattr(P, "subs") else P for j in range(a+1)]
              for P in polynomials]
    derivs = [[sp.diff(P, T).subs(T, -12*j) for j in range(a+1)] for P in polynomials]
    entries = []
    for i in range(d):
        row = []
        for k in range(d):
            total = 0
            for j in range(a+1):
                v = values[i][j]*values[k][j]
                dv = derivs[i][j]*values[k][j]+values[i][j]*derivs[k][j]
                total -= c[j]*v*H2[12*j]+(e[j]*v+c[j]*dv)*H1[12*j]
            row.append(sp.expand(total))
        entries.append(row)
    return sp.Matrix(entries), c, values


def coeffs(x):
    x = sp.expand(x)
    r, u = x.coeff(Z, 0), x.coeff(Z)
    assert sp.expand(x-r-u*Z) == 0 and r.is_Rational and u.is_Rational
    return r, u


def mod_scalar(x, p):
    return int(sp.numer(x))*pow(int(sp.denom(x)), -1, p) % p


def mod_value(x, p, root):
    r, u = coeffs(x)
    return (mod_scalar(r, p)+root*mod_scalar(u, p)) % p


def detmod(mat, p):
    a = [row[:] for row in mat]
    det = 1
    for j in range(len(a)):
        pivot = next((i for i in range(j, len(a)) if a[i][j] % p), None)
        if pivot is None:
            return 0
        if pivot != j:
            a[j], a[pivot] = a[pivot], a[j]
            det = -det
        v = a[j][j] % p
        det = det*v % p
        inv = pow(v, -1, p)
        for i in range(j+1, len(a)):
            factor = a[i][j]*inv % p
            for k in range(j+1, len(a)):
                a[i][k] = (a[i][k]-factor*a[j][k]) % p
    return det % p


def run():
    partial_fraction_checks = 0
    for n in (1, 2):
        a, b, d, s = 3*n, n, n, 2
        c, e = residues(a, b, s)
        R = (-1)**(s*b)*sp.Rational(12**(2*a)*math.factorial(a)**2,
                                    math.factorial(b)**s)
        R *= sp.prod((T-i)**s for i in range(1, b+1))
        R /= sp.prod((T+12*j)**2 for j in range(a+1))
        for k in range(2*d-1):
            P = T**k
            reconstructed = sum(c[j]*P.subs(T, -12*j)/(T+12*j)**2
                +(e[j]*P.subs(T, -12*j)+c[j]*sp.diff(P,T).subs(T,-12*j))/(T+12*j)
                for j in range(a+1))
            assert sp.cancel(R*P-reconstructed) == 0
            partial_fraction_checks += 1
    records = []
    for p in (73, 97):
        n = (p-1)//24
        for q in ((1, 2), (1, -2)):
            mat, c, values = matrix(n, q)
            D = 12*math.lcm(*range(1, 36*n+1))**2
            for x in mat:
                assert all(v.q == 1 for v in coeffs(D*x))
            roots = [r for r in range(p) if r*r % p == 3]
            assert len(roots) == 2
            active = list(range(2*n+1, 3*n+1))
            assert len(active) == n
            branch = []
            for root in roots:
                actual = [[mod_value(p*p*mat[i,j], p, root) for j in range(n)] for i in range(n)]
                expected = [[-(q[0]+q[1])*sum(
                    c[j]*values[i][j]*values[k][j] for j in active) % p
                    for k in range(n)] for i in range(n)]
                expected = [[int(x) for x in row] for row in expected]
                assert actual == expected
                det = detmod(actual, p)
                assert det != 0
                branch.append({"sqrt3": root, "scaled_determinant_mod_p": det,
                               "determinant_valuation": -2*n})
            records.append({"p": p, "n": n, "q": q, "integer_clearer_checked": True,
                            "branches": branch})
    return {"status": "passed", "scope": "finite exact identities and local reductions only",
            "python": platform.python_version(), "sympy": sp.__version__,
            "partial_fraction_checks": partial_fraction_checks, "cases": records,
            "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled.")
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    if args.output.exists():
        raise FileExistsError(args.output)
    result = run()
    with args.output.open("x", encoding="utf-8") as out:
        json.dump(result, out, indent=2, ensure_ascii=False)
        out.write("\n")
    print(json.dumps({"status": result["status"], "cases": len(result["cases"]),
                      "partial_fraction_checks": result["partial_fraction_checks"]}))



