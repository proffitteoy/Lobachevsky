"""Reproduce the shipped mathematical diagnostics without overwriting evidence."""
from pathlib import Path
import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--numerical", action="store_true",
                        help="Also run all real conjugates at 100 digits (mpmath 1.3.0).")
    parser.add_argument("--output", default="route5-recomputed",
                        help="New output directory; existing directories are not overwritten.")
    args = parser.parse_args()
    root = Path(__file__).resolve().parent
    # In the working directory this authoring copy is under route5-deliverables;
    # in the release archive the runner is at the root.
    if not (root / "route5-audit").is_dir():
        root = root.parent
    output = Path(args.output).resolve()
    output.mkdir(parents=True, exist_ok=False)
    jobs = [
        ("weights", "route5-audit/weights.py", None),
        ("exact_square_root", "route5-audit/exact_square_root.py", None),
        ("crt", "route5-conjugates/verify_crt.py", "route5-conjugates/crt-results.json"),
        ("sqrt_crt", "route5-conjugates/verify_y_crt.py", "route5-conjugates/crt-square-root-results.json"),
        ("signatures", "route5-conjugates/verify_signatures.py", "route5-conjugates/signature-results.json"),
        ("spectral_projection", "route5-spectral-coefficient-check.py", "route5-spectral-coefficient-results.json"),
    ]
    if args.numerical:
        jobs.append(("all_embeddings", "route5-research/all_embeddings.py",
                     "route5-research/all-embeddings-results.json"))
    results = []
    with tempfile.TemporaryDirectory(prefix="route5-reproduce-") as tmp:
        work = Path(tmp)
        for folder in ("route5-audit", "route5-conjugates", "route5-research"):
            (work / folder).mkdir()
            for src in (root / folder).glob("*.py"):
                shutil.copy2(src, work / folder / src.name)
        shutil.copy2(root / "route5-spectral-coefficient-check.py", work)
        env = dict(os.environ)
        env["PYTHONPATH"] = os.pathsep.join(
            [str(work / "route5-audit"), str(work / "route5-conjugates"),
             env.get("PYTHONPATH", "")])
        for name, script, record in jobs:
            proc = subprocess.run([sys.executable, str(work / script)], cwd=work,
                                  env=env, text=True, capture_output=True)
            (output / (name + "-stdout.txt")).write_text(proc.stdout)
            (output / (name + "-stderr.txt")).write_text(proc.stderr)
            if proc.returncode:
                raise RuntimeError(name + " failed; inspect " + str(output))
            if record:
                data = json.loads((work / record).read_text())
                (output / Path(record).name).write_text(
                    json.dumps(data, ensure_ascii=False, indent=2) + "\n")
            if name == "exact_square_root":
                data = json.loads(proc.stdout)
                expected = json.loads((root / "route5-audit/exact-square-root-results.json").read_text())
                assert data == expected
                (output / "exact-square-root-results.json").write_text(proc.stdout)
            results.append({"check": name, "status": "passed"})
    summary = {"checks": results,
               "mathematical_status": "Theorems are in the report; finite checks do not prove Milnor B.",
               "output": str(output)}
    (output / "run-summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(summary, ensure_ascii=False))


if __name__ == "__main__":
    main()
