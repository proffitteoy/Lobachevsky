"""Check stored bytes and exact identities, then re-analyse numerical diagnostics."""
from pathlib import Path
import hashlib
import subprocess
import sys
ROOT=Path(__file__).resolve().parent
manifest=ROOT/'MANIFEST.sha256'
if manifest.exists():
    for line in manifest.read_text().splitlines():
        digest,name=line.split('  ',1)
        path=ROOT/name
        if not path.is_file()or hashlib.sha256(path.read_bytes()).hexdigest()!=digest:
            raise SystemExit('File integrity mismatch: '+name)
    print('Manifest matches.',flush=True)
for script in ['exact_checks.py','numerical_analysis.py']:
    subprocess.run([sys.executable,str(ROOT/script)],cwd=ROOT,check=True)
print('Stored data and exact identities checked. Numerical tail bounds remain UNPROVED.')
