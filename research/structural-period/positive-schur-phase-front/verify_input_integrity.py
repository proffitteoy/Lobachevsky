#!/usr/bin/env python3
from pathlib import Path
from hashlib import sha256
import json,subprocess,os
root=Path('/workspace/shared');out=root/'lobachevsky-positive-schur-phase-front-audit'
paths=['lobachevsky-positive-schur-phase-front/PROVENANCE.json',
 'lobachevsky-inner-node-scattering/PROVENANCE.json',
 'lobachevsky-inner-node-scattering-audit/AUDIT_PROVENANCE.json']
rows=[]
for path in paths:
    for f in json.loads((root/path).read_text())['files']:
        b=(root/f['path']).read_bytes();digest=sha256(b).hexdigest()
        assert len(b)==f['bytes'] and digest==f['sha256'],(path,f['path'])
        rows.append({'manifest':path,'path':f['path'],'bytes':len(b),'sha256':digest,'match':True})
env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1')
rerun=subprocess.check_output(['python',str(root/'lobachevsky-positive-schur-phase-front/check_phase_and_positive_schur_exact.py')],env=env)
assert rerun==(root/'lobachevsky-positive-schur-phase-front/exact-checks.json').read_bytes()
(out/'author-qa-rerun.json').write_bytes(rerun)
print(json.dumps({'status':'passed','manifest_count':len(paths),'verified_manifest_entries':len(rows),
 'unique_bound_files':len(set(r['path'] for r in rows)),'author_QA_byte_identical':True,'entries':rows},ensure_ascii=False,indent=2))
