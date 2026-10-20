"""Recheck selected exact evidence without overwriting original result files.

Run from an environment with requirements.txt installed. The mathematical
proofs are separate: these computations check arithmetic implementations.
"""
from pathlib import Path
import importlib.util
import json
import platform
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "route5-audit"))


def module(name, relative):
    spec = importlib.util.spec_from_file_location(name, ROOT / relative)
    obj = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj


def main():
    target = ROOT / "recheck-results.json"
    counter = 1
    while target.exists():
        target = ROOT / f"recheck-results-{counter:03d}.json"
        counter += 1
    integrality = module("integrality_check", "route5-continuation/verify_general_integrality.py").run()
    old_integrality = json.loads((ROOT / "route5-continuation/general-integrality-results.json").read_text())
    for key in ("groups", "nodes_checked", "old_subfamily_coordinate_checks", "dyadic_N_coordinate_checks", "examples"):
        assert integrality[key] == old_integrality[key]
    print("Arbitrary-sampling finite-place checks passed.", flush=True)

    exact = module("root_check", "route5-audit/multisampling_root_exact.py").run()
    expected = json.loads((ROOT / "route5-audit/multisampling-root-exact-m1.json").read_text())
    for key in ("norm_A_exact", "real_degree", "positive_and_negative_conjugate_counts", "negative_labels"):
        assert exact[key] == expected[key]
    print("Same-field root, prime division and full norm passed.", flush=True)

    congruence = module("congruence_check", "route5-conjugates/verify_odd_scale_congruence.py").run(4, 5, 3, 1, {1: 1})
    assert congruence["actual_U_minus_1_divisible_by_ell"]
    assert not congruence["actual_U_minus_1_divisible_by_ell_squared"]
    print("Nonreduced coefficient-ring check passed.", flush=True)

    project = module("projection_check", "route5-audit/primitive_interval_projection.py")
    projection = [project.projection_test(*case)
                  for case in ((8, 3, 257, 1), (12, 5, 577, 1), (20, 9, 41, 2))]
    assert all(x["primitive_even_doubling_projection_nonzero"] for x in projection)
    print("Primitive-character exact projections passed.", flush=True)

    fiber = module("fiber_check", "route5-multisampling-fiber-check.py")
    previous = json.loads((ROOT / "route5-multisampling-fiber-results.json").read_text())
    signs = []
    certificates = 0
    for row in previous["rows"]:
        t = row["t"]
        modulus, powers = fiber.constant_exponents(4, {1: 1}, 5, 1, 1, 1, t)
        assert modulus == row["cyclotomic_modulus"]
        assert {str(k): v for k, v in powers.items()} == row["integer_chord_exponents"]
        cert = fiber.nonidentity_certificate(modulus, powers)
        assert (cert is not None) == (t != 0)
        certificates += cert is not None
        sign = fiber.exact_root_sign(4, {1: 1}, 5, 1, 1, 1 + 8*t)
        assert sign == row["V_limit_sign"]
        signs.append([t, sign])
    assert certificates == 19
    print("All 20 actual fiber signs and 19 nonidentity certificates passed.", flush=True)

    payload = {"status": "All selected exact rechecks passed; no zero period was assumed.",
               "python": platform.python_version(), "integrality": integrality,
               "same_field_root": exact, "coefficient_ring": congruence,
               "primitive_projection": projection,
               "fiber": {"nonidentity_certificates": certificates, "signs": signs}}
    with target.open("x") as out:
        json.dump(payload, out, ensure_ascii=False, indent=2)
        out.write("\n")


if __name__ == "__main__":
    main()
