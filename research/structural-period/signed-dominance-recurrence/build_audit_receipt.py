#!/usr/bin/env python3
from pathlib import Path
from hashlib import sha256
import json,subprocess,os
root=Path('/workspace/shared');out=root/'lobachevsky-signed-dominance-recurrence-audit'
env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1')
qa=subprocess.check_output(['python',str(out/'check_dominance_recurrence_independent.py')],env=env)
assert qa==(out/'independent-exact-checks.json').read_bytes()
checks=subprocess.check_output(['python',str(out/'verify_input_integrity.py')],env=env)
assert checks==(out/'input-integrity-checks.json').read_bytes()
integrity=json.loads(checks);result=json.loads(qa)
inputs=sorted(set([r['path'] for r in integrity['entries']]+[r['manifest'] for r in integrity['entries']]))
outputs=['INDEPENDENT_SIGNED_DOMINANCE_AND_SCHUR_REVIEW_ZH.md','check_dominance_recurrence_independent.py',
 'verify_input_integrity.py','build_audit_receipt.py','independent-exact-checks.json',
 'input-integrity-checks.json','author-qa-rerun.json','reviewed-source-revision.diff']
def row(p,role):
    b=p.read_bytes()
    return {'path':str(p.relative_to(root)),'role':role,'bytes':len(b),'sha256':sha256(b).hexdigest()}
receipt={
 'date':'2026-10-01','verdict':'PASS for the author-revised manuscript after two required local proof-text repairs',
 'original_manuscript_sha256':integrity['original_manuscript_sha256'],
 'reviewed_manuscript_sha256':integrity['reviewed_manuscript_sha256'],
 'original_version_status':'Required correction of an unproved exact exponential-rate equality and explicit restoration of the normalized numerator scale/prefactor',
 'author_revision':{'prior_manuscript_preserved':True,'prior_provenance_preserved':True,'revision_diff_verified':True,
  'repairs':['Section 5 now proves only delta_h=O(exp(-c h)) from the strict negative limsup, without asserting existence of an exact rate.',
    'Section 3.2 now explicitly divides the numerator by (Mh)^(2(d+5N+h-1)) and retains the h^10 Riemann factor, as already accounted for in h^19.'],
  'main_conclusions_unchanged':True},
 'scope':'Actual signed node dominance for lambda>=2 at all embeddings and lambda>1/2 for transported active frequency at least 2; exact low-frequency support count; fixed-h 1x1/2x2 displacement Schur recurrence and full Vandermonde finite-place ledger.',
 'files':[row(root/p,'bound_input') for p in inputs]+[row(out/p,'independent_audit_output') for p in outputs],
 'verification':{'manifest_count':integrity['manifest_count'],'verified_manifest_entries':integrity['verified_manifest_entries'],
   'unique_bound_files':integrity['unique_bound_files'],'author_QA_byte_identical':True,
   'independent_QA_byte_identical_on_repeat':True,'independent_total_counted_checks':result['total_counted_checks'],
   'independent_exact_counts':result['exact_counts']},
 'independence':{'author_code_imported':False,'real_periods_evaluated':False,'p_adic_periods_evaluated':False,
   'floating_eigenvalues_used':False,'reviewer_source_file_writes':False,'remote_writes':False,
   'method':'Independent exact Mh/product/Jacobian checks, regular primitive action enumeration, period-dependent determinant bounds, and general plus actual Bernoulli/Hermite Schur elimination with finite-prime valuation identities'},
 'logical_limits':['The original zero relation remains designated-only; all other periods are split into explicit zero/nonzero branches.',
   'Finite-h nonzero-period dominance retains delta_h<abs(Xi)/2; there is no claimed uniform effective lower bound on unknown periods.',
   'Zero-period nonzero determinants and envelope comparisons require the common sufficient paid-positivity choice with d still O(sqrt(h)).',
   'The positive-budget obstruction and remaining low-frequency window apply only to the fixed current arithmetic certificate and stated family/regime.',
   'No actual exponential spectral resonance, new factorial-content bound, or original-conjecture proof/refutation is established.',
   'The Schur recurrence is fixed-h elimination, not a closed recurrence across the original h-indexed family.',
   'Displacement rank two is not matrix rank two, and singular/zero-pivot cases are separated.',
   'Finite QA does not replace universal Laplace/Jensen or asymptotic proofs.'],
 'next_unproved_interface':'New uniform arithmetic or spectral control of actual low-frequency Loewner pivots in 1/2<lambda<2, or substantive improvements to the arithmetic certificate.'}
(out/'AUDIT_PROVENANCE.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
paths=sorted(p for p in out.iterdir() if p.is_file() and p.name!='SHA256SUMS')
(out/'SHA256SUMS').write_text(''.join(sha256(p.read_bytes()).hexdigest()+'  '+p.name+'\n' for p in paths))
print(json.dumps({'status':'passed','output_count':len(paths),'independent_checks':result['total_counted_checks'],
 'reviewed_source_sha256':integrity['reviewed_manuscript_sha256'],
 'audit_sha256':sha256((out/outputs[0]).read_bytes()).hexdigest(),
 'receipt_sha256':sha256((out/'AUDIT_PROVENANCE.json').read_bytes()).hexdigest()},indent=2))
