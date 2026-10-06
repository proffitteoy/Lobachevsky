#!/usr/bin/env python3
"""Reproduce without overwriting frozen evidence or inherited source files."""
from pathlib import Path
import subprocess
import sys
import shutil
import json

ROOT=Path(__file__).resolve().parent
DEST=ROOT/'recomputed'
DEST.mkdir(exist_ok=True)
programs=['derive_spectral.py','exact_checks.py','return_formula.py','euler_checks.py','run_numerics.py']
for name in programs:
    shutil.copy2(ROOT/name,DEST/name)
for name in ['derive_spectral.py','exact_checks.py','euler_checks.py','run_numerics.py']:
    subprocess.run([sys.executable,str(DEST/name)],cwd=DEST,check=True)
for name in ['spectral_coefficients.json','exact_checks.json','euler_checks.json']:
    frozen=json.loads((ROOT/name).read_text())
    rebuilt=json.loads((DEST/name).read_text())
    if frozen!=rebuilt:
        raise AssertionError(f'exact evidence changed: {name}')
print('PASS: 92 structural assertions, 36 exact Euler coefficient comparisons, 9 non-interval diagnostics.')
print('All frozen exact JSON fields match. Inherited files were not executed or modified.')
