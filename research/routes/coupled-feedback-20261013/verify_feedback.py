"""Exact checks for the two-prime feedback lemma; Python standard library only.

The proof supplies the all-exponent quantifier. These checks audit residue
classification, complete geometric-series masses, and strict rational margins.
Frozen results are created exclusively; --check never rewrites a certificate.
"""

from __future__ import annotations

import argparse
from fractions import Fraction as F
import hashlib
import json
from math import gcd
from pathlib import Path
import platform


PAIRS = ((11, 13), (11, 17), (11, 19))
SOURCES = (
    "research/routes/coupled-stability-20261004/THEOREM_ZH.md",
    "research/routes/five-routes-20261005/REPORT_READABLE_ZH.md",
)


def chi4(value: int) -> int:
    assert value % 2 == 1
    return 1 if value % 4 == 1 else -1


def orbit(prime: int, modulus: int) -> list[int]:
    step = chi4(prime) * prime % modulus
    value = 1
    values = []
    while True:
        value = value * step % modulus
        values.append(value)
        if value == 1:
            return values
        assert len(values) < modulus


def event_mass(prime: int, values: list[int], target: int) -> F:
    """Sum prime**(-i) over all positive i in the target's orbit class."""
    if target not in values:
        return F(0)
    first = values.index(target) + 1
    period = len(values)
    return F(prime ** (period - first), prime**period - 1)


def bad(node: int, p: int, r: int) -> bool:
    return gcd(4 * node - 1, p * r) > 1 and gcd(4 * node + 1, p * r) > 1


def output_nodes(index: int) -> tuple[tuple[int, int], tuple[int, int]]:
    """The two absolute coefficients of H(index), before reducing nodes."""
    if index % 4 == 1:
        node = (index - 1) // 4
        return ((node, 3), (node + 1, 1))
    node = (index - 3) // 4
    return ((node, 1), (node + 1, 3))


def direct_mass(prime: int, other: int, unit: int, period: int) -> F:
    """Check actual output rows through one period, then sum its infinite tail."""
    residue_modulus = 4 * prime * other
    value = unit % residue_modulus
    first_period = F(0)
    events = []
    for exponent in range(1, period + 1):
        value = value * prime % residue_modulus
        touches_bad = any(bad(node, prime, other) for node, _ in output_nodes(value))
        events.append(touches_bad)
        if touches_bad:
            first_period += F(1, prime**exponent)
    # A second period checks the sign-twisted orbit implementation independently.
    for expected in events:
        value = value * prime % residue_modulus
        assert any(bad(node, prime, other) for node, _ in output_nodes(value)) == expected
    return first_period / (1 - F(1, prime**period))


def verify_pair(p: int, r: int) -> dict:
    po, ro = orbit(p, r), orbit(r, p)
    delta = F(p + r - 1, (p - 1) * (r - 1))
    # Check the total infinite tail also as pure-p, pure-r, and mixed masses.
    assert delta == F(1, p - 1) + F(1, r - 1) + F(1, (p - 1) * (r - 1))
    mass_pm = event_mass(p, po, r - 1)
    mass_ph = event_mass(p, po, -pow(2, -1, r) % r)
    mass_rm = event_mass(r, ro, p - 1)
    mass_rh = event_mass(r, ro, -pow(2, -1, p) % p)
    e1, e2 = mass_pm + mass_rh, mass_ph + mass_rm
    event = min(e1, e2)
    a = F(p ** (len(po) - 1), p ** len(po) - 1) + F(r ** (len(ro) - 1), r ** len(ro) - 1)
    assert 3 * event < 1
    b = (3 + 4 * delta - 3 * event) / (1 - 3 * event)
    kappa = (4 * delta + 3 * (b - 1) * a) / 2
    assert b > 1
    assert (1 - 3 * event) * b == 3 + 4 * delta - 3 * event
    assert (1 - 3 * event) * (b - 1) == 2 + 4 * delta

    counts = {"odd_residues": 0, "nonunit_rows": 0, "unit_rows": 0, "bad_nodes": 0}
    modulus = p * r
    for index in range(1, 4 * modulus, 2):
        counts["odd_residues"] += 1
        nodes = output_nodes(index)
        bad_coefficients = [coefficient for node, coefficient in nodes if bad(node, p, r)]
        if gcd(index, modulus) == 1:
            counts["unit_rows"] += 1
            actual = direct_mass(p, r, index, len(po)) + direct_mass(r, p, index, len(ro))
            normalized = chi4(index) * index
            predicted = event_mass(p, po, 2 * pow(normalized, -1, r) % r)
            predicted += event_mass(r, ro, 2 * pow(normalized, -1, p) % p)
            assert actual == predicted
            assert actual <= a
        else:
            counts["nonunit_rows"] += 1
            if index % modulus == 0:
                exceptional = False
            elif index % p == 0:
                exceptional = (chi4(index) * index - 2) % r == 0
            else:
                exceptional = (chi4(index) * index - 2) % p == 0
            # This verifies exactly ordinary <= 4G or exceptional <= 3C+G.
            assert bad_coefficients == ([3] if exceptional else [])

    for node in range(modulus):
        if not bad(node, p, r):
            continue
        counts["bad_nodes"] += 1
        for neighbour in (node - 2, node - 1, node + 1, node + 2):
            assert not bad(neighbour, p, r)
        for offset in (-7, -5, -3, 3, 5, 7):
            assert gcd(4 * node + offset, modulus) == 1
        left = 4 * node - 3
        right = 4 * node + 3
        masses = [
            direct_mass(p, r, unit, len(po)) + direct_mass(r, p, unit, len(ro))
            for unit in (left, right)
        ]
        assert sorted(masses) == sorted((e1, e2))
        assert min(masses) == event
    assert counts["bad_nodes"] == 2
    passes = kappa < 1
    assert passes == ((p, r) in ((11, 17), (11, 19)))
    phases = []
    for values, target in ((po, r - 1), (po, -pow(2, -1, r) % r),
                           (ro, p - 1), (ro, -pow(2, -1, p) % p)):
        phases.append(values.index(target) + 1 if target in values else None)
    return {
        "pair": [p, r], "orders": [len(po), len(ro)],
        "first_event_exponents_p_minus1_p_half_r_minus1_r_half": phases,
        "delta": str(delta), "A": str(a), "E1": str(e1), "E2": str(e2),
        "E": str(event), "b": str(b), "old_beta": str(2 * delta + 5 * a),
        "kappa": str(kappa), "margin": str(1 - kappa), "passes": passes,
        "G_over_eta_bound": str((1 + 3 * a / (1 - 3 * event)) / (2 * (1 - kappa))) if passes else None,
        "checks": counts,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--output", type=Path, help="Create a new JSON certificate; never overwrite")
    group.add_argument("--check", type=Path, help="Recompute and compare an existing certificate")
    args = parser.parse_args()
    script = Path(__file__).resolve()
    root = script.parents[3]
    payload = {
        "scope": "Exact residue/series/inequality checks; all-exponent proof is in PROOF_DRAFT_ZH.md",
        "pairs": [verify_pair(p, r) for p, r in PAIRS],
        "sources_sha256": {name: hashlib.sha256((root / name).read_bytes()).hexdigest() for name in SOURCES},
        "verifier_sha256": hashlib.sha256(script.read_bytes()).hexdigest(),
    }
    if args.check:
        stored = json.loads(args.check.read_text(encoding="utf-8"))
        assert stored["evidence"] == payload, "Certificate differs; existing file was not modified"
        print("PASS: exact evidence and source hashes match; runtime " + platform.python_version())
    else:
        result = {"environment": {"python": platform.python_version(), "platform": platform.platform()}, "evidence": payload}
        serialized = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
        if args.output:
            with args.output.open("x", encoding="utf-8", newline="\n") as handle:
                handle.write(serialized)
            print("PASS: wrote new certificate " + str(args.output))
        else:
            print(serialized, end="")


if __name__ == "__main__":
    main()
