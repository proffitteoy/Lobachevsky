"""Replay the exact finite certificates; general theorems are proved in REPORT_ZH.md."""
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parent
programs = [
    'check_smith.py',
    'check_projection.py',
    'check_actual_local.py',
    'check_local_criterion.py',
    'verify_spectral_mean.py',
]
for name in programs:
    print(f'Running {name}', flush=True)
    subprocess.run([sys.executable, str(root / name)], cwd=root, check=True)
print('All exact finite certificates passed.', flush=True)
