#!/usr/bin/env python3
from pathlib import Path
from hashlib import sha256
import json, subprocess, os
root=Path('/workspace/shared');out=root/'lobachevsky-inner-node-scattering-audit'
env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1')
qa=subprocess.check_output(['python',str(out/'check_inner_scattering_independent.py')],env=env)
assert qa==(out/'independent-exact-checks.json').read_bytes()
checks=subprocess.check_output(['python',str(out/'verify_input_integrity.py')],env=env)
assert checks==(out/'input-integrity-checks.json').read_bytes()
integrity=json.loads(checks);result=json.loads(qa)
inputs=sorted(set([r['path'] for r in integrity['entries']]+[r['manifest'] for r in integrity['entries']]))
outputs=['INDEPENDENT_BEZOUT_AND_PAID_INNER_CORE_REVIEW_ZH.md','check_inner_scattering_independent.py',
 'verify_input_integrity.py','build_audit_receipt.py','independent-exact-checks.json','input-integrity-checks.json','author-qa-rerun.json']
def row(p,role):
    b=p.read_bytes()
    return {'path':str(p.relative_to(root)),'role':role,'bytes':len(b),'sha256':sha256(b).hexdigest()}
receipt={
 'date':'2026-10-01','verdict':'PASS within the stated mathematical scope; no source proof revision required',
 'source_manuscript_sha256':'240152c0411140ffc164ca3db07e7f4c817b2e512cd3831efdf7de18e7d45b5c',
 'source_provenance_sha256':'77fa13f2668737c19a6b7f2fff6cb0ac99e9aacebb0166743cc92b15d8e177fa',
 'scope':'Exact Bezout inverse/scattering identity with paid denominators and Mh scales; entrywise signed positivity without PSD; maximum-point Jensen improvement to lambda>=5/4; exact floor(h/12) signed Schur core with all corrections and full arithmetic costs retained.',
 'files':[row(root/p,'bound_input') for p in inputs]+[row(out/p,'independent_audit_output') for p in outputs],
 'verification':{'manifest_count':integrity['manifest_count'],'verified_manifest_entries':integrity['verified_manifest_entries'],
   'unique_bound_files':integrity['unique_bound_files'],'author_QA_byte_identical':True,
   'independent_QA_byte_identical_on_repeat':True,'independent_total_counted_checks':result['total_counted_checks'],
   'independent_exact_counts':result['exact_counts']},
 'independence':{'author_code_imported':False,'real_periods_evaluated':False,'p_adic_periods_evaluated':False,
   'floating_eigenvalues_used':False,'source_file_writes':False,'remote_writes':False,
   'method':'Independent Euclidean modular inverse, full bivariate coefficient identities, signed Newton coefficients, integral-operator orientation, exact h/12 Schur tests, paid metric bounds and correction-sensitive singularity counterexamples'},
 'interpretive_clarification':'The available correction upper-bound precision is insufficient for the required much finer gap. No lower bound proves the actual correction is larger than an actual gap.',
 'logical_limits':['Entrywise nonnegativity or strict positivity of the corrected inverse is not positive semidefiniteness.',
  'The Jensen remainder improvement is used only at the actual continuous maximizer.',
  'All exponential assertions remain upper or limsup bounds; endpoint exact rates are not inferred.',
  'Schur corrections are retained in the exact core; no relative determinant approximation is inferred from operator smallness near singularity.',
  'Zero periods, singular outer/core blocks, empty cores and nonzero-period thresholds are treated in their stated branches.',
  'The core eigenvalues kappa are not the earlier half-rank relative gaps tau.',
  'The core precision requirement is conditional on this current arithmetic certificate/family/regime, not a universal condition on the original conjecture.',
  'No Galois or p-adic action on unknown real periods is used.',
  'No actual core resonance, new factorial content, negative budget, cross-h closed recurrence, or original-conjecture resolution is established.',
  'Finite QA does not replace universal analytic proofs.'],
 'next_unproved_interface':'Uniform arithmetic or spectral control of the full paid inner Schur core, including Q_h, in the remaining low-frequency interval 1/2<lambda<5/4.'}
(out/'AUDIT_PROVENANCE.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
files=sorted(p for p in out.iterdir() if p.is_file() and p.name!='SHA256SUMS')
(out/'SHA256SUMS').write_text(''.join(sha256(p.read_bytes()).hexdigest()+'  '+p.name+'\n' for p in files))
print(json.dumps({'status':'passed','output_count':len(files),'independent_checks':result['total_counted_checks'],
 'audit_sha256':sha256((out/outputs[0]).read_bytes()).hexdigest(),
 'receipt_sha256':sha256((out/'AUDIT_PROVENANCE.json').read_bytes()).hexdigest()},indent=2))
