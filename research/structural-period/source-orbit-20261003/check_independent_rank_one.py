#!/usr/bin/env python3
"""Independent exact QA of the rank-one and logarithmic algebra.

Run: python audit/check_independent_rank_one.py

The monodromy representation is NOT identified with these companion pairs.
They independently check signs and identities in explicit exact examples.
The actual analytic assertion is justified by REPORT.md's general proof.
This script does not import or execute the author's checker.
"""
from pathlib import Path
import hashlib
import json
import platform

import sympy as sp

X = sp.Symbol("X")
assertion_count = 0


def verify(truth, name):
    global assertion_count
    if not truth:
        raise AssertionError(name)
    assertion_count += 1


def companion(poly):
    """Multiplication by X in basis 1,X,...,X^(n-1), modulo monic poly."""
    p = sp.Poly(poly, X)
    n = p.degree()
    matrix = sp.zeros(n)
    for row in range(1, n):
        matrix[row, row - 1] = 1
    for row in range(n):
        matrix[row, n - 1] = -p.nth(row)
    return matrix


cases = []
for c in [sp.Rational(-1, 2), sp.Integer(-1), sp.Integer(0), sp.Rational(1, 3)]:
    q = X**4 - 2*c*X**2 + 1
    f = sp.Poly((X + 1)*(X**2 + 1)*(X**2 - 2*c*X + 1)**6, X)
    g = sp.Poly((X - 1)**11*q, X)
    B, A = companion(g), companion(f)
    I = sp.eye(15)
    N = B - I
    T = A*B.inv()
    E = (I - T)/2
    fixed = N.nullspace()
    verify(len(fixed) == 1, "unique fixed eigenline")
    S = fixed[0]
    R = N**10*(B**4 - 2*c*B**2 + I)

    verify(B.charpoly(X).as_poly() == g, "B characteristic polynomial")
    verify(A.charpoly(X).as_poly() == f, "A characteristic polynomial")
    verify(T*T == I, "reflection involution")
    verify((T-I).rank() == 1, "reflection rank one")
    verify(E*E == E, "E is idempotent")
    verify(B*S == S, "canonical test vector fixed")
    verify(R == (I-B).adjugate(), "positive adjugate identity")
    verify(R*E*S == f.eval(1)*S/2, "rank-one source identity")
    verify(f.eval(1)/2 == 128*(1-c)**6, "scalar factor")

    # CRT generalized eigenvalue-1 projector, including repeated Q roots.
    p1 = sp.rem(q*sp.invert(q, (X-1)**11, X), g.as_expr(), X)
    Pi = sp.zeros(15)
    for power, coefficient in enumerate(reversed(sp.Poly(p1, X).all_coeffs())):
        Pi += coefficient*B**power
    verify(Pi*Pi == Pi, "CRT projector idempotent")
    verify(Pi.rank() == 11, "integer-sector dimension")
    verify(N**11*Pi == sp.zeros(15), "integer-sector height upper bound")
    verify(N**10*Pi*E*S == 64*(1-c)**5*S, "tenth integer-sector variation")

    columns = []
    vector = E*S
    for _ in range(15):
        columns.append(vector)
        vector = B*vector
    cyclic_rank = sp.Matrix.hstack(*columns).rank()
    divisor = sp.gcd(f, g)
    lower_bound = 15 - divisor.degree()
    verify(cyclic_rank >= lower_bound, "reduced-denominator lower bound")
    for n in [-2, -1, 1, 2]:
        verify(B**n*E*S != E*S, "sample nonzero returns fail")

    cases.append({"c": str(c), "gcd": str(divisor.as_expr()),
                  "source_identity_coefficient": str(f.eval(1)/2),
                  "test_model_cyclic_dimension": cyclic_rank,
                  "proved_dimension_lower_bound": lower_bound})

verify((2*sp.pi*sp.I)**10 == -1024*sp.pi**10,
       "even-logarithm sign")
verify(sp.simplify(2048/((2*sp.pi*sp.I)**10*sp.factorial(10))
                   + 2/(sp.pi**10*sp.factorial(10))) == 0,
       "highest-logarithm coefficient")

report = {
    "status": "PASS", "exact_assertions": assertion_count, "cases": cases,
    "scope": "Independent exact model-matrix and logarithm QA, not an identification of actual resonant monodromy with companion matrices.",
    "python": platform.python_version(), "sympy": sp.__version__,
    "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
}
print(json.dumps(report, indent=2))
Path(__file__).with_name("independent-rank-one-results.json").write_text(
    json.dumps(report, indent=2) + "\n")
