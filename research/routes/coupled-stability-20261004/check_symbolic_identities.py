#!/usr/bin/env python3
"""Check local identities used in the uniform proof. No order or modulus scans.

These exact symbolic checks are transcription checks, not a substitute for
THEOREM_ZH.md. No period value, matrix rank, or approximant is computed.
"""
from __future__ import annotations

import argparse
import json
import platform
from pathlib import Path
from typing import Any

import sympy as sp


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=Path("symbolic_certificate.json"))
    args = parser.parse_args()
    checks: list[str] = []

    def require(condition: Any, name: str) -> None:
        if not bool(condition):
            raise ArithmeticError(name)
        checks.append(name)

    # Coefficients at the two output cosets, before any modular identification.
    w = {-5: 1, -3: -3, -1: 2, 1: 2, 3: -3, 5: 1}
    for slot, expected in ((1, {-1: -3, 0: 2, 1: 1}),
                           (3, {-1: 1, 0: 2, 1: -3})):
        actual = {(slot - j - 2) // 4: c for j, c in w.items()
                  if (slot - j - 2) % 4 == 0}
        require(actual == expected, f"Laurent convolution in output coset {slot}")

    fm, f0, fp = sp.symbols("f_minus f_zero f_plus")
    dl, dr = sp.symbols("d_left d_right")
    h1, h3 = sp.symbols("h_1 h_3")
    channels = (3*dl + dr, -dl - 3*dr)
    require(sp.expand(channels[0].subs({dl: f0-fm, dr: fp-f0})
                      - (fp+2*f0-3*fm)) == 0, "first gradient channel")
    require(sp.expand(channels[1].subs({dl: f0-fm, dr: fp-f0})
                      - (-3*fp+2*f0+fm)) == 0, "second gradient channel")
    inverse = {dl: (3*h1+h3)/8, dr: -(h1+3*h3)/8}
    require(sp.expand(channels[0].subs(inverse)-h1) == 0, "anchor inverse first row")
    require(sp.expand(channels[1].subs(inverse)-h3) == 0, "anchor inverse second row")
    require((sp.Rational(3,8)+sp.Rational(1,8)) == sp.Rational(1,2),
            "anchor inverse sup norm equals one half")

    # If x-1 and x+1 are divisible by the two different primes, these offsets
    # are units for primes >=5. Every possible divisor of a difference is 2 or 3.
    safe_offsets = (-7, -5, -3, 3, 5, 7)
    for offset in safe_offsets:
        for root in (-1, 1):
            factors = set(sp.factorint(abs(offset-root)))
            require(factors <= {2, 3}, f"bad-node unit certificate: {offset} minus {root}")
    require(set(sp.factorint(2)) == {2}, "distinct odd primes at opposite bad-node positions")

    # The symbolic row elimination used at a bad node.
    require(sp.expand(channels[0] + 3*channels[1] + 8*dr) == 0,
            "missing first row equals minus three observed rows minus eight right gradients")
    require(sp.expand(channels[1] + 3*channels[0] - 8*dl) == 0,
            "missing second row equals minus three observed rows plus eight left gradients")
    require(3*sp.Rational(1,2)+1 == sp.Rational(5,2), "bad-node gradient bound")
    require(8*sp.Rational(1,2)+3 == 7, "complete output bound seven")
    require(4*sp.Rational(1,2) == 2, "good-good output bound two")

    # Sharp construction, up to the common sign (-1)^b. The geometry above
    # excludes the case where both adjacent gradients are bad.
    sharp_cases = []
    for label, left, right, expected in (
        ("good-good", 1, -1, (2, 2)),
        ("bad-good", 5, -1, (14, -2)),
        ("good-bad", 1, -5, (-2, 14)),
    ):
        actual = tuple(int(h.subs({dl: left, dr: right})) for h in channels)
        require(actual == expected, f"sharpness local pattern {label}")
        sharp_cases.append({"pattern": label, "gradient_pair": [left, right],
                            "outputs": list(actual)})
    require(sp.Rational(14, 2) == 7, "sharp amplification ratio")

    p, r = sp.symbols("p r", positive=True)
    delta = 1/((1-1/p)*(1-1/r)) - 1
    require(sp.factor(delta-(p+r-1)/((p-1)*(r-1))) == 0,
            "complete two-prime Neumann-tail mass")
    margin = 1-7*delta
    expected_margin = ((p-8)*(r-8)-56)/((p-1)*(r-1))
    require(sp.factor(margin-expected_margin) == 0,
            "uniform threshold identity")
    examples = []
    for pv, rv, expected in ((11,29,sp.Rational(1,40)),
                             (13,23,sp.Rational(19,264)),
                             (17,19,sp.Rational(43,288))):
        actual = sp.factor(margin.subs({p: pv, r: rv}))
        require(actual == expected and actual > 0, f"exact displayed margin {pv},{rv}")
        examples.append({"p": pv, "r": rv, "one_minus_seven_delta": str(actual)})

    certificate = {
        "python": platform.python_version(), "sympy": sp.__version__,
        "all_passed": True, "assertion_count": len(checks), "checks": checks,
        "sharpness_cases": sharp_cases, "displayed_family_margins": examples,
        "scope": "Exact local symbolic identities only. Uniform conclusions rest on the written proof.",
        "order_scan_performed": False, "modulus_or_rank_scan_performed": False,
        "tensor_approximants_computed": False,
    }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(certificate, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    print(json.dumps({k: certificate[k] for k in ("python", "sympy", "all_passed", "assertion_count")},
                     ensure_ascii=False))


if __name__ == "__main__":
    main()
