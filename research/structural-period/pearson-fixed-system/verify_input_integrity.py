#!/usr/bin/env python3
from pathlib import Path
from hashlib import sha256
import json,subprocess,os
root=Path('/workspace/shared');out=root/'lobachevsky-pearson-fixed-system-audit'
paths=['lobachevsky-pearson-fixed-system/PROVENANCE.json',
 'lobachevsky-periodic-square-seed/PROVENANCE.json',
 'lobachevsky-periodic-square-seed-audit/AUDIT_PROVENANCE.json']
expected={'lobachevsky-pearson-fixed-system/PROVENANCE.json':'a4c65e5c3da4d5c2e2f97fa7fb811f06015154c37e8c30f6b5f2ca2718b641e7',
 'lobachevsky-pearson-fixed-system/ACTUAL_PEARSON_SOURCES_AND_FIXED_PARAMETER_SYSTEM_ZH.md':'c6daa03605ab7b11985d9d63f128b872f8328fd64379ee2eae81008defd3805b'}
for p,d in expected.items():assert sha256((root/p).read_bytes()).hexdigest()==d,p
rows=[]
for path in paths:
    for f in json.loads((root/path).read_text())['files']:
        b=(root/f['path']).read_bytes();digest=sha256(b).hexdigest()
        assert len(b)==f['bytes'] and digest==f['sha256'],(path,f['path'])
        rows.append({'manifest':path,'path':f['path'],'bytes':len(b),'sha256':digest,'match':True})
env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1')
rerun=subprocess.check_output(['python',str(root/'lobachevsky-pearson-fixed-system/check_pearson_fixed_system_exact.py')],env=env)
assert rerun==(root/'lobachevsky-pearson-fixed-system/exact-checks.json').read_bytes()
(out/'author-qa-rerun.json').write_bytes(rerun)
print(json.dumps({'status':'passed','manifest_count':len(paths),'verified_manifest_entries':len(rows),
 'unique_bound_files':len(set(r['path'] for r in rows)),'author_QA_byte_identical':True,'entries':rows},ensure_ascii=False,indent=2))
