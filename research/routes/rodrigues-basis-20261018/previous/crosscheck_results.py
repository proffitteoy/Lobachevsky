"""Compare overlapping determinants from two independent exact implementations."""
from fractions import Fraction
from pathlib import Path
import json


def run():
    base = Path(__file__).resolve().parent
    primary = json.loads((base / "rodrigues_exact_results.json").read_text())
    independent = json.loads((base / "audit_rodrigues_basis_results.json").read_text())
    primary_cases = {(row["M"], row["m"]): row for row in primary["matrices"]}
    checked = []
    for row in independent["checks"]:
        key = (row["M"], row["m"])
        other = primary_cases[key]
        assert row["r"] == other["r"]
        assert row["field_polynomial_low_to_high"] == other["theta_polynomial"]
        first = Fraction(int(other["scaled_determinant"]),
                         int(other["scale"]) ** other["r"])
        second = Fraction(int(row["determinant_numerator"]),
                          int(row["determinant_denominator"]))
        assert first == second and first != 0
        checked.append({"M": key[0], "m": key[1], "exact_match": True})
    assert len(checked) == 14
    result = {
        "status": "all_overlapping_exact_determinants_match",
        "meaning": "finite_implementation_crosscheck_not_a_conjecture_proof",
        "count": len(checked),
        "cases": checked,
    }
    path = base / "crosscheck_results.json"
    path.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"status": "passed", "count": len(checked),
                      "output": str(path)}, ensure_ascii=False))


if __name__ == "__main__":
    run()
