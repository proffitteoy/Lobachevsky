#!/usr/bin/env python3
from pathlib import Path
from hashlib import sha256
import json, subprocess, os
root=Path('/workspace/shared')
out=root/'lobachevsky-all-embedding-rate-bound-audit'
manifest_paths=[
 'lobachevsky-all-embedding-rate-bound/PROVENANCE.json',
 'lobachevsky-good-prime-actual-content/PROVENANCE.json',
 'lobachevsky-good-prime-actual-content-audit/AUDIT_PROVENANCE.json',
 'lobachevsky-pure-conductor-pole-bridge/PROVENANCE.json',
 'lobachevsky-pure-conductor-pole-bridge-audit/AUDIT_PROVENANCE.json',
 'lobachevsky-mixed-conductor-pole-core/PROVENANCE.json',
 'lobachevsky-mixed-conductor-pole-core-audit/AUDIT_PROVENANCE.json']
rows=[]
for path in manifest_paths:
    m=json.loads((root/path).read_text())
    for f in m['files']:
        p=root/f['path']
        b=p.read_bytes()
        digest=sha256(b).hexdigest()
        assert len(b)==f['bytes'] and digest==f['sha256'], (path,f['path'])
        rows.append({'manifest':path,'path':f['path'],'bytes':len(b),'sha256':digest,'match':True})
env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1')
author=root/'lobachevsky-all-embedding-rate-bound/check_mixed_node_rate_bound.py'
rerun=subprocess.check_output(['python',str(author)],env=env)
assert rerun==(root/'lobachevsky-all-embedding-rate-bound/exact-checks.json').read_bytes()
(out/'author-qa-rerun.json').write_bytes(rerun)
print(json.dumps({'status':'passed','manifest_count':len(manifest_paths),'verified_manifest_entries':len(rows),
 'unique_bound_files':len(set(r['path'] for r in rows)), 'author_QA_byte_identical':True,
 'entries':rows},ensure_ascii=False,indent=2))
