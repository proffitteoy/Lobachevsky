#!/usr/bin/env python3
from pathlib import Path
from hashlib import sha256
import json, subprocess, os
root=Path('/workspace/shared');out=root/'lobachevsky-signed-loewner-structure-audit'
env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1')
qa=subprocess.check_output(['python',str(out/'check_signed_structure_independent.py')],env=env)
assert qa==(out/'independent-exact-checks.json').read_bytes()
checks=subprocess.check_output(['python',str(out/'verify_input_integrity.py')],env=env)
assert checks==(out/'input-integrity-checks.json').read_bytes()
integrity=json.loads(checks);result=json.loads(qa)
inputs=sorted(set([r['path'] for r in integrity['entries']]+[r['manifest'] for r in integrity['entries']]))
outputs=['INDEPENDENT_SIGNED_LOEWNER_AND_CANCELLATION_REVIEW_ZH.md',
 'check_signed_structure_independent.py','verify_input_integrity.py','build_audit_receipt.py',
 'independent-exact-checks.json','input-integrity-checks.json','author-qa-rerun.json']
def row(p,role):
    b=p.read_bytes()
    return {'path':str(p.relative_to(root)),'role':role,'bytes':len(b),'sha256':sha256(b).hexdigest()}
receipt={
 'date':'2026-10-01','verdict':'PASS within the frozen source scope; no source revision required',
 'target_sha256':'0c6ee0b97c139c72aede2f8a58fa32c08a3d9c3f6b196b13c31f2ce91c3a20eb',
 'scope':'Actual algebraic Loewner congruence, Vandermonde and normalization costs, signed mixed-node identities, alternating inertia, all-conjugate real roots under common paid positivity, half-rank cancellation factorization, E<=TV<=3E, and conditional spectral-gap requirements only for the fixed current arithmetic certificate.',
 'files':[row(root/p,'frozen_input') for p in inputs]+[row(out/p,'independent_audit_output') for p in outputs],
 'verification':{'manifest_count':integrity['manifest_count'],'verified_manifest_entries':integrity['verified_manifest_entries'],
  'unique_bound_files':integrity['unique_bound_files'],'author_QA_byte_identical':True,
  'independent_QA_byte_identical_on_repeat':True,'independent_total_counted_checks':result['total_counted_checks'],
  'actual_conductors':result['actual_M'],'actual_parameter_cases':result['actual_parameter_cases'],
  'independent_exact_counts':result['exact_counts']},
 'independence':{'author_QA_imported':False,'real_periods_evaluated':False,'p_adic_periods_evaluated':False,
  'floating_eigenvalues_used':False,'remote_writes':False,'frozen_inputs_modified':False,
  'method':'Original proof review with independently authored cyclotomic actual matrices, reciprocal-series quotient, signed continuous interval measures, full-coefficient Newton interpolation, rational PSD tests, exact Sturm counts and reduced determinant identities'},
 'logical_limits':['The TV lower budget transfers to the positive envelope only through the proved E<=TV<=3E comparison.',
  'No direct TV lower bound on the actual signed determinant.',
  'The required exponential relative spectral gap is necessary only to achieve negative h-squared budget through this fixed certificate and parameter regime; resonance is not proved.',
  'All-real roots are counted with multiplicity; simplicity and effective separation are not claimed.',
  'The cancellation logarithm is used only on the nonzero determinant branch; singular and empty-rank cases are handled separately.',
  'The designated real zero relation is not propagated to other embeddings; no Galois action on unknown periods is presumed.',
  'No real/p-adic period identification, original-conjecture proof or general impossibility conclusion.',
  'Finite QA does not prove universal analytic or asymptotic claims.'],
 'next_unproved_interface':'Actual Loewner pivot estimates or sufficiently strong aggregate half-rank spectral cancellation, with all current scaling and arithmetic costs retained.'}
(out/'AUDIT_PROVENANCE.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
paths=sorted(p for p in out.iterdir() if p.is_file() and p.name!='SHA256SUMS')
(out/'SHA256SUMS').write_text(''.join(sha256(p.read_bytes()).hexdigest()+'  '+p.name+'\n' for p in paths))
print(json.dumps({'status':'passed','output_count':len(paths),'independent_checks':result['total_counted_checks'],
 'audit_sha256':sha256((out/outputs[0]).read_bytes()).hexdigest(),
 'receipt_sha256':sha256((out/'AUDIT_PROVENANCE.json').read_bytes()).hexdigest()},indent=2))
