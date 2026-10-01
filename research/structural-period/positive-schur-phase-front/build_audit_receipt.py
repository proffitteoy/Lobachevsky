#!/usr/bin/env python3
from pathlib import Path
from hashlib import sha256
import json,subprocess,os
root=Path('/workspace/shared');out=root/'lobachevsky-positive-schur-phase-front-audit'
env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1')
qa=subprocess.check_output(['python',str(out/'check_phase_positive_schur_independent.py')],env=env)
assert qa==(out/'independent-exact-checks.json').read_bytes()
checks=subprocess.check_output(['python',str(out/'verify_input_integrity.py')],env=env)
assert checks==(out/'input-integrity-checks.json').read_bytes()
integrity=json.loads(checks);result=json.loads(qa)
inputs=sorted(set([r['path'] for r in integrity['entries']]+[r['manifest'] for r in integrity['entries']]))
outputs=['INDEPENDENT_ACTUAL_PHASE_AND_POSITIVE_SCHUR_REVIEW_ZH.md','check_phase_positive_schur_independent.py',
 'verify_input_integrity.py','build_audit_receipt.py','independent-exact-checks.json','input-integrity-checks.json','author-qa-rerun.json']
def row(p,role):
    b=p.read_bytes()
    return {'path':str(p.relative_to(root)),'role':role,'bytes':len(b),'sha256':sha256(b).hexdigest()}
receipt={
 'date':'2026-10-01','verdict':'PASS within the stated mathematical scope; no source revision required',
 'source_manuscript_sha256':'6db6062af32c1ab1219be0820a2728ce2634f3b8d15b5e4c27f54621c0fca954',
 'scope':'Actual a_sigma=1 Fourier-tail Laplace lower bound and exact relative-Gram norm/diagonal exponent; strictly monotone Gamma and unique critical value; positive effective Schur Gram without absolute cross-smallness; paid h/64 and adaptive phase-front cores with restored half-rank cancellation.',
 'files':[row(root/p,'bound_input') for p in inputs]+[row(out/p,'independent_audit_output') for p in outputs],
 'verification':{'manifest_count':integrity['manifest_count'],'verified_manifest_entries':integrity['verified_manifest_entries'],
  'unique_bound_files':integrity['unique_bound_files'],'author_QA_byte_identical':True,'independent_QA_byte_identical_on_repeat':True,
  'independent_total_counted_checks':result['total_counted_checks'],'independent_exact_counts':result['exact_counts']},
 'optional_additional_exact_certificate':{'Gamma_at_seven_eighths_lower':'152178423/2500000000',
  'Gamma_at_seven_eighths_upper':'608713693/10000000000','consequence':'The unique critical value is also certified to lie in (7/8,1).',
  'method':'Explicit positive-series rational log remainder bounds and 64-step rational square-root enclosures for the algebraic stationary point; no real-period estimates.'},
 'independence':{'author_code_imported':False,'real_periods_evaluated':False,'p_adic_periods_evaluated':False,
  'floating_eigenvalues_used':False,'source_file_writes':False,'remote_writes':False,
  'method':'Independent formal phase algebra, original Fourier numerator tail certificates, rigorous rational phase intervals, positive-Schur tests with cross entries greater than one, restored half-rank identities, multistage associativity and exact boundary examples'},
 'logical_limits':['The exact exponential limit uses the actual signed Fourier lower bound plus the uniform upper bound, not a limsup-to-equality inference.',
  'The phase concerns relative-Gram norm and diagonal exponents, not a proven determinant or signed-scattering spectral transition.',
  'Positive Schur updates retain the entire correction and depend on the fixed nonzero real period.',
  'Zero-period, singular core and empty-factor branches require their stated separate treatment; finite cancellation logs use the nonzero determinant branch.',
  'The common sufficient positivity choice retains d=O(sqrt(h)); no unproved period lower bound is supplied.',
  'Growing-depth multiscale elimination requires control of cumulative relative and determinant costs.',
  'The adaptive construction uses lambda_h itself and proves n_h/h to theta without assuming a convergence rate.',
  'At criticality only an o(h) factor count and conditional exp(-omega(h)) gap requirement are obtained, not a specified power scale.',
  'The 128 and adaptive precision conditions concern only the current arithmetic certificate/family framework.',
  'Matrix counterexamples are not original cyclotomic-family examples.',
  'No required fine gap, new uniform arithmetic content, negative norm budget, cross-h closed recurrence, or original conjecture result is established.',
  'Finite QA does not replace general Laplace or asymptotic proofs.'],
 'next_unproved_interface':'Fine spectral or arithmetic control of the full positive effective core in the low-frequency region 1/2<lambda<=lambda_c, with all exact corrections and existing costs retained.'}
(out/'AUDIT_PROVENANCE.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
files=sorted(p for p in out.iterdir() if p.is_file() and p.name!='SHA256SUMS')
(out/'SHA256SUMS').write_text(''.join(sha256(p.read_bytes()).hexdigest()+'  '+p.name+'\n' for p in files))
print(json.dumps({'status':'passed','output_count':len(files),'independent_checks':result['total_counted_checks'],
 'audit_sha256':sha256((out/outputs[0]).read_bytes()).hexdigest(),
 'receipt_sha256':sha256((out/'AUDIT_PROVENANCE.json').read_bytes()).hexdigest()},indent=2))
