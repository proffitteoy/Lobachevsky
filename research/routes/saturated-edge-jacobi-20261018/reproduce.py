#!/usr/bin/env python3
"""Replay all nine exact checks without changing the released evidence.

Run python3 reproduce.py from this directory, or pass its full path.
Python 3.10+ and NumPy are required. The sibling saturated-carry-20261018
package supplies only its recorded rank_null implementation.

Authoring options --refresh-reference-results and --record are explicit:
the normal replay uses an isolated temporary copy and is read-only.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import platform
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import numpy as np


ROOT = Path(__file__).resolve().parent
DEPENDENCY = ROOT.parent / "saturated-carry-20261018" / "check_actual_local.py"
DEPENDENCY_SHA256 = "5c6f3b2a4a02b5af5c3868711269a32c4e1277f85368bf994a239d70671dcb9a"
CHECKS = [
    ("check_reflection_positive.py", "reflection_positive_checks.json"),
    ("check_joint_boundary.py", "joint_boundary_checks.json"),
    ("check_half_boundary.py", "half_boundary_checks.json"),
    ("check_shifted_jacobi.py", "shifted_jacobi_checks.json"),
    ("check_coordinate_jacobi.py", "coordinate_jacobi_checks.json"),
    ("check_boundary_determinant.py", "boundary_determinant_checks.json"),
    ("check_reflected_schur.py", "reflected_schur_checks.json"),
    ("check_full_boundary_pairing.py", "full_boundary_pairing_checks.json"),
    ("check_half_coordinate.py", "half_coordinate_checks.json"),
]


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def mathematical_content(value):
    """Remove execution metadata; retain every exact mathematical datum."""
    if isinstance(value, dict):
        return {
            key: mathematical_content(item)
            for key, item in value.items()
            if key not in {"elapsed_seconds", "python", "shared_lcm_followup"}
        }
    if isinstance(value, list):
        return [mathematical_content(item) for item in value]
    return value


def compare(actual, expected, path="$"):
    if isinstance(actual, dict) and isinstance(expected, dict):
        if actual.keys() != expected.keys():
            raise AssertionError(f"{path}: result keys differ")
        for key in actual:
            compare(actual[key], expected[key], f"{path}.{key}")
    elif isinstance(actual, list) and isinstance(expected, list):
        if len(actual) != len(expected):
            raise AssertionError(f"{path}: result lengths differ")
        for index, (item, old) in enumerate(zip(actual, expected)):
            compare(item, old, f"{path}[{index}]")
    elif isinstance(actual, float) and isinstance(expected, float):
        # Floats are illustrative evaluations, not divisibility evidence.
        if not math.isclose(actual, expected, rel_tol=2e-12, abs_tol=2e-12):
            raise AssertionError(f"{path}: illustrative float differs")
    elif type(actual) is not type(expected) or actual != expected:
        raise AssertionError(f"{path}: exact mathematical content differs")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--record", type=Path,
                        help="Write an execution summary to this explicit path.")
    parser.add_argument("--refresh-reference-results", action="store_true",
                        help="After an exact match, save fresh execution metadata.")
    args = parser.parse_args()
    assert sha256(DEPENDENCY) == DEPENDENCY_SHA256, "Frozen dependency changed"
    start = time.monotonic()
    records = []
    with tempfile.TemporaryDirectory(prefix="lobachevsky-edge-jacobi-") as work:
        work_root = Path(work)
        staged = work_root / ROOT.name
        staged.mkdir()
        dependency_dir = work_root / DEPENDENCY.parent.name
        dependency_dir.mkdir()
        shutil.copy2(DEPENDENCY, dependency_dir / DEPENDENCY.name)
        for script, result in CHECKS:
            shutil.copy2(ROOT / script, staged / script)
            # Supports the optional targeted entry point, although the replay
            # always executes the full check.
            shutil.copy2(ROOT / result, staged / result)
        for script, result in CHECKS:
            item_start = time.monotonic()
            process = subprocess.run(
                [sys.executable, str(staged / script)],
                cwd=staged, text=True, capture_output=True, check=False,
            )
            if process.returncode:
                sys.stderr.write(process.stdout)
                sys.stderr.write(process.stderr)
                raise RuntimeError(f"{script}: exit {process.returncode}")
            actual = json.loads((staged / result).read_text())
            expected = json.loads((ROOT / result).read_text())
            compare(mathematical_content(actual), mathematical_content(expected))
            if args.refresh_reference_results:
                shutil.copy2(staged / result, ROOT / result)
            item = {
                "script": script,
                "result": result,
                "status": "passed",
                "exact_result_matches_reference": True,
                "script_sha256": sha256(ROOT / script),
                "reference_result_sha256": sha256(ROOT / result),
                "elapsed_seconds": round(time.monotonic() - item_start, 3),
            }
            if isinstance(actual, dict) and "total_checks" in actual:
                item["exact_assertion_count"] = actual["total_checks"]
            records.append(item)
            print(json.dumps(item, ensure_ascii=False), flush=True)
    assert sha256(DEPENDENCY) == DEPENDENCY_SHA256
    report = {
        "status": "passed",
        "all_nine_scripts_replayed": True,
        "python": platform.python_version(),
        "numpy": np.__version__,
        "elapsed_seconds": round(time.monotonic() - start, 3),
        "dependency": {
            "path": "../saturated-carry-20261018/check_actual_local.py",
            "sha256": DEPENDENCY_SHA256,
            "unchanged": True,
            "usage": "rank_null only; all new matrices and source rows rebuilt",
        },
        "comparison": {
            "exact_data": "strict recursive type and value equality",
            "illustrative_float_relative_and_absolute_tolerance": 2e-12,
            "ignored_execution_metadata": [
                "elapsed_seconds", "python", "shared_lcm_followup"
            ],
        },
        "checks": records,
        "scope": (
            "Finite exact verification of the stated identities, examples, "
            "and denominator allocations. Infinite-order claims depend on "
            "the written proofs. This is not a proof of Milnor conjecture B."
        ),
    }
    if args.record:
        args.record.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({
        "status": report["status"], "scripts": len(records),
        "elapsed_seconds": report["elapsed_seconds"],
        "record": str(args.record) if args.record else None,
    }, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
