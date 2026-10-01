#!/usr/bin/env python3
from pathlib import Path
from hashlib import sha256
import json, subprocess, os
root=Path('/workspace/shared');out=root/'lobachevsky-inner-node-scattering-audit'
paths=['lobachevsky-inner-node-scattering/PROVENANCE.json',
 'lobachevsky-signed-dominance-recurrence/PROVENANCE.json',
 'lobachevsky-signed-dominance-recurrence-audit/AUDIT_PROVENANCE.json']
rows=[]
for path in paths:
    for f in json.loads((root/path).read_text())['files']:
        data=(root/f['path']).read_bytes();hash_=sha256(data).hexdigest()
        assert len(data)==f['bytes'] and hash_==f['sha256'],(path,f['path'])
        rows.append({'manifest':path,'path':f['path'],'bytes':len(data),'sha256':hash_,'match':True})
env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1')
rerun=subprocess.check_output(['python',str(root/'lobachevsky-inner-node-scattering/check_bezout_scattering_exact.py')],env=env)
assert rerun==(root/'lobachevsky-inner-node-scattering/exact-checks.json').read_bytes()
(out/'author-qa-rerun.json').write_bytes(rerun)
print(json.dumps({'status':'passed','manifest_count':len(paths),'verified_manifest_entries':len(rows),
 'unique_bound_files':len(set(r['path'] for r in rows)),'author_QA_byte_identical':True,'entries':rows},ensure_ascii=False,indent=2))
