#!/usr/bin/env python3
from pathlib import Path
from hashlib import sha256
import json, subprocess, os, difflib
root=Path('/workspace/shared');out=root/'lobachevsky-signed-dominance-recurrence-audit'
manifest_paths=['lobachevsky-signed-dominance-recurrence/PROVENANCE.json',
 'lobachevsky-signed-loewner-structure/PROVENANCE.json',
 'lobachevsky-signed-loewner-structure-audit/AUDIT_PROVENANCE.json']
rows=[]
for path in manifest_paths:
    m=json.loads((root/path).read_text())
    for f in m['files']:
        b=(root/f['path']).read_bytes();digest=sha256(b).hexdigest()
        assert len(b)==f['bytes'] and digest==f['sha256'],(path,f['path'])
        rows.append({'manifest':path,'path':f['path'],'bytes':len(b),'sha256':digest,'match':True})
env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1')
rerun=subprocess.check_output(['python',str(root/'lobachevsky-signed-dominance-recurrence/check_dominance_and_displacement_exact.py')],env=env)
assert rerun==(root/'lobachevsky-signed-dominance-recurrence/exact-checks.json').read_bytes()
(out/'author-qa-rerun.json').write_bytes(rerun)
old=root/'lobachevsky-signed-dominance-recurrence/revisions/SIGNED_NODE_DOMINANCE_v1_cca87a64.md'
new=root/'lobachevsky-signed-dominance-recurrence/SIGNED_NODE_DOMINANCE_AND_EXACT_DISPLACEMENT_RECURRENCE_ZH.md'
assert sha256(old.read_bytes()).hexdigest()=='cca87a64c25d6b142721a161da6e6fbe5fbf2c29d1af02405caff44b89d44d9a'
assert sha256(new.read_bytes()).hexdigest()=='7394854e98decb8ea0a9b714f3cf84d1312d232b2d9a0808e9af47cda6c99c49'
diff=''.join(difflib.unified_diff(old.read_text().splitlines(True),new.read_text().splitlines(True),fromfile='original_cca87a64.md',tofile='reviewed_7394854e.md'))
(out/'reviewed-source-revision.diff').write_text(diff)
print(json.dumps({'status':'passed','manifest_count':len(manifest_paths),'verified_manifest_entries':len(rows),
 'unique_bound_files':len(set(r['path'] for r in rows)),'author_QA_byte_identical':True,
 'original_manuscript_sha256':sha256(old.read_bytes()).hexdigest(),'reviewed_manuscript_sha256':sha256(new.read_bytes()).hexdigest(),
 'revision_diff_sha256':sha256(diff.encode()).hexdigest(),'entries':rows},ensure_ascii=False,indent=2))
