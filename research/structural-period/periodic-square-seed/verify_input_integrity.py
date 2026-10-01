#!/usr/bin/env python3
from pathlib import Path
from hashlib import sha256
import json,subprocess,os
root=Path('/workspace/shared');out=root/'lobachevsky-periodic-square-seed-audit'
paths=['lobachevsky-periodic-square-seed/PROVENANCE.json',
 'lobachevsky-positive-schur-phase-front/PROVENANCE.json',
 'lobachevsky-positive-schur-phase-front-audit/AUDIT_PROVENANCE.json']
expected={'lobachevsky-periodic-square-seed/PROVENANCE.json':'c9e3ed8cd72a0097919c5a5c4c11d8a812b4502e9df07a1b1d516048e6f899c5',
 'lobachevsky-periodic-square-seed/PERIODIC_SQUARE_FACTORIAL_SEED_AND_EXACT_SHIFT_REDUCTION_ZH.md':'96cb0f1d3474a89369eb58b64d118983c767257e1d1d4158400edcabe9a9b0e9'}
for p,d in expected.items():assert sha256((root/p).read_bytes()).hexdigest()==d,p
rows=[]
for path in paths:
    for f in json.loads((root/path).read_text())['files']:
        b=(root/f['path']).read_bytes();digest=sha256(b).hexdigest()
        assert len(b)==f['bytes'] and digest==f['sha256'],(path,f['path'])
        rows.append({'manifest':path,'path':f['path'],'bytes':len(b),'sha256':digest,'match':True})
env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1')
rerun=subprocess.check_output(['python',str(root/'lobachevsky-periodic-square-seed/check_periodic_square_seed_exact.py')],env=env)
assert rerun==(root/'lobachevsky-periodic-square-seed/exact-checks.json').read_bytes()
(out/'author-qa-rerun.json').write_bytes(rerun)
print(json.dumps({'status':'passed','manifest_count':len(paths),'verified_manifest_entries':len(rows),
 'unique_bound_files':len(set(r['path'] for r in rows)),'author_QA_byte_identical':True,'entries':rows},ensure_ascii=False,indent=2))
