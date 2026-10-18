"""Exact twelve-block degree-four certificate; no prime/direction scans."""
from __future__ import annotations

import argparse
import hashlib
from itertools import permutations
import json
from pathlib import Path
import platform

import sympy as sp


def parity(p):
    return (-1)**sum(p[i] > p[j] for i in range(4) for j in range(i+1, 4))


def run(output):
    assert __debug__, "Assertions required"
    target = Path(output)
    if target.exists():
        raise FileExistsError("Refusing to overwrite an existing result")
    x, y = sp.symbols("x y")
    U = [0, 1, x, 2, x, 1, 0, -1, -x, -2, -x, -1]
    t1, t2 = [sp.Integer(0)], [sp.Integer(0)]
    for k in range(1, 48):
        t1.append(t1[-1]+U[k % 12]/sp.Integer(k))
        t2.append(t2[-1]+U[k % 12]/sp.Integer(k*k))
    blocks = []
    for v in range(12):
        mat = sp.Matrix(4, 4, lambda i, j: -t2[12*i+v] if i == j else
                        (t1[12*j+v]-t1[12*i+v])/sp.Integer(12*(j-i)))
        polynomial = sp.Poly(mat.det(method="domain-ge"), x)
        # Independent literal determinant expansion, only 24 permutations.
        literal = sp.Poly(sp.expand(sum(parity(p)*sp.prod(mat[i, p[i]] for i in range(4))
                                       for p in permutations(range(4)))), x)
        assert polynomial == literal
        common_denominator, integer_poly = polynomial.clear_denoms(convert=True)
        content, primitive = integer_poly.primitive()
        coefficients = [int(primitive.nth(i)) for i in range(5)]
        c0, c1, c2, c3, c4 = coefficients
        assert c0*c3*c4 != 0
        E = sp.Poly(c0+c2*y+c4*y*y, y)
        O = sp.Poly(c1+c3*y, y)
        R = c0*c3*c3-c2*c1*c3+c4*c1*c1
        assert R != 0
        bezout = c3*c3*E.as_expr()-(c4*c3*y+c2*c3-c4*c1)*O.as_expr()
        assert sp.expand(bezout) == R
        assert sp.resultant(E, O) == R
        assert sp.gcd(E, O).degree() == 0
        blocks.append({"v": v, "determinant_scale": str(content/common_denominator),
                       "primitive_coefficients_ascending": [str(c) for c in coefficients],
                       "bezout_constant": str(R),
                       "signs_c0_c4_R": [int(sp.sign(z)) for z in (c0, c4, R)],
                       "literal_24_term_determinant_check": True})
    bound = 4*(sp.Rational(12, 13)-sp.Rational(1, 4))
    assert bound == sp.Rational(35, 13)
    assert bound > sp.Rational(239, 100)
    source = Path(__file__).resolve().parents[1]/"n12-full-certificate-20261013"
    hashes = {name: hashlib.sha256((source/name).read_bytes()).hexdigest()
              for name in ("REPORT_ZH.md", "check.py", "result.json")}
    result = {"scope": "Exact polynomial identities for twelve fixed blocks; no finite-prime inference",
              "python": platform.python_version(), "sympy": sp.__version__,
              "old_source_sha256": hashes, "polynomial_variable": "x = sqrt(3) b / a",
              "blocks": blocks, "full_denominator_lower_coefficient": str(bound),
              "strict_margin_over_239_over_100": str(bound-sp.Rational(239, 100))}
    target.write_text(json.dumps(result, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    print(json.dumps({"passed": True, "blocks": len(blocks), "all_gcd_degrees": 0,
                      "coefficient": str(bound), "output": str(target)}, ensure_ascii=False))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True)
    run(parser.parse_args().output)
