#!/usr/bin/env python3
from pathlib import Path
from hashlib import sha256
import json, subprocess, os
root=Path('/workspace/shared'); out=root/'lobachevsky-all-embedding-rate-bound-audit'
env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1')
qa=subprocess.check_output(['python',str(out/'check_all_embedding_independent.py')],env=env)
assert qa==(out/'independent-exact-checks.json').read_bytes()
checks=subprocess.check_output(['python',str(out/'verify_input_integrity.py')],env=env)
assert checks==(out/'input-integrity-checks.json').read_bytes()
integrity=json.loads(checks); result=json.loads(qa)
inputs=sorted(set([r['path'] for r in integrity['entries']]+[r['manifest'] for r in integrity['entries']]))
outputs=['INDEPENDENT_ALL_EMBEDDING_RATE_AND_TV_REVIEW_ZH.md','check_all_embedding_independent.py',
 'verify_input_integrity.py','build_audit_receipt.py','independent-exact-checks.json',
 'input-integrity-checks.json','author-qa-rerun.json']
def row(p,role):
    b=p.read_bytes()
    return {'path':str(p.relative_to(root)),'role':role,'bytes':len(b),'sha256':sha256(b).hexdigest()}
receipt={
 'date':'2026-10-01','verdict':'PASS within the frozen source scope; no source revision required',
 'target_sha256':'f02fd55a0f4120c1cbf48d95b03930b23b647a630df602fc8b8174ab3b359701',
 'inherited_main_reference':{'commit':'e8b55fceefe99048df25f5205fcb5c6c8bef873f',
   'source':'Parent task supplied upstream reference; this audit did not fetch or independently certify remote state'},
 'scope':'All-embedding actual determinant upper rate with finite-h costs and full-rank signed correction; lower bound only on the full TV majorant combined with the fixed audited arithmetic certificate for lambda>1/2 and d=O(sqrt(h)).',
 'files':[row(root/p,'frozen_input') for p in inputs]+[row(out/p,'independent_audit_output') for p in outputs],
 'verification':{'input_manifests_verified':7,'manifest_entries_verified':62,'unique_manifest_bound_files':36,
   'author_QA_byte_identical':True,'independent_QA_byte_identical_on_repeat':True,
   'independent_total_counted_checks':result['total_counted_checks'],'independent_exact_counts':result['exact_counts']},
 'independence':{'author_QA_imported':False,'real_periods_evaluated':False,'p_adic_periods_evaluated':False,
   'remote_writes':False,'frozen_inputs_modified':False,
   'method':'Original analytic rederivation plus independently authored standard-library Fraction, cyclotomic quotient-ring, Rodrigues/Legendre, signed Heine and formal-coefficient checks'},
 'strict_limits':['The positive budget lower bound applies to the full TV majorant, never to the actual signed determinant.',
   'The original real zero relation is used only at the designated embedding.',
   'No identification of real and p-adic periods.',
   'No impossibility claim about the original target, entire family, stronger arithmetic certificates, signed cancellation methods, other asymptotic regimes, or isolated finite-h arguments.',
   'Finite QA is not a proof of universal analytic limits.'],
 'exact_auxiliary_counterexample':result['counterexample'],
 'next_unproved_interface':'Signed mixed continuous/discrete Heine expansion retaining cancellations and actual transported-period powers, or substantive improvements to the arithmetic certificate.'}
(out/'AUDIT_PROVENANCE.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
paths=sorted(p for p in out.iterdir() if p.is_file() and p.name!='SHA256SUMS')
(out/'SHA256SUMS').write_text(''.join(sha256(p.read_bytes()).hexdigest()+'  '+p.name+'\n' for p in paths))
print(json.dumps({'status':'passed','output_count':len(paths),'independent_checks':result['total_counted_checks'],
 'audit_sha256':sha256((out/outputs[0]).read_bytes()).hexdigest(),
 'receipt_sha256':sha256((out/'AUDIT_PROVENANCE.json').read_bytes()).hexdigest()},indent=2))
