#!/usr/bin/env python3
"""Inventory current bytes and compare them to explicitly retained old hashes."""
from pathlib import Path
import hashlib
import json

root=Path(__file__).resolve().parent
records=json.loads((root/'ORIGINAL_HASH_RECORDS.json').read_text())
mapping={
 ('ray','ACTUAL_RAY_G_FUNCTION_AND_SINGLE_PERIOD_BRANCH_ZH.md'):'ACTUAL_RAY_G_FUNCTION_AND_SINGLE_PERIOD_BRANCH_ZH.md',
 ('ray','PROVENANCE.json'):'RAY_PROVENANCE_ORIGINAL.json',
 ('ray','check_ray_connection_exact.py'):'check_ray_connection_exact.py',
 ('ray','exact-checks.json'):'ray-original-exact-checks.json',
 ('multivalent','MULTIVALENT_CDT_MARGIN_AND_REGISTERED_VALUE_BOUND_ZH.md'):'MULTIVALENT_CDT_MARGIN_AND_REGISTERED_VALUE_BOUND_ZH.md',
 ('multivalent','PROVENANCE.json'):'MULTIVALENT_PROVENANCE_ORIGINAL.json',
 ('multivalent','check_multivalent_margin_exact.py'):'check_multivalent_margin_exact.py',
 ('multivalent','exact-checks.json'):'multivalent-original-exact-checks.json',
}
old=[]
for family in ('ray','multivalent'):
 for rec in records[family]:
  rel=mapping[(family,rec['name'])]
  path=root/rel
  item={'family':family,'original_name':rec['name'],'expected_bytes':rec['bytes'],
        'expected_sha256':rec['sha256'],'recovered_path':rel if path.exists() else None}
  if path.exists():
   b=path.read_bytes(); actual=hashlib.sha256(b).hexdigest()
   item.update(actual_bytes=len(b),actual_sha256=actual,
               status='exact_original_byte_match' if len(b)==rec['bytes'] and actual==rec['sha256'] else 'present_but_NOT_original_match')
  else:
   item['status']='original_bytes_not_recovered'
  old.append(item)
files=[]
for path in sorted(root.iterdir()):
 if path.is_file() and path.name!='RECOVERY_MANIFEST.json':
  b=path.read_bytes()
  files.append({'path':path.name,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()})
manifest={'kind':'actual_recovery_inventory','date_utc':'2026-10-02','original_artifacts':old,
          'current_files':files,
          'review_scope':'Original ray was pending independent review; recovery QA is new and does not reproduce missing original QA scripts.',
          'no_remote_writes':True}
(root/'RECOVERY_MANIFEST.json').write_text(json.dumps(manifest,indent=2,ensure_ascii=False)+'\n')
print(json.dumps({'matched':sum(e['status']=='exact_original_byte_match' for e in old),
                  'missing':sum(e['status']=='original_bytes_not_recovered' for e in old),
                  'mismatch':sum(e['status']=='present_but_NOT_original_match' for e in old)},indent=2))
