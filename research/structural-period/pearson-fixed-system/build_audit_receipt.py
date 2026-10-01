#!/usr/bin/env python3
from pathlib import Path
from hashlib import sha256
import json,subprocess,os
root=Path('/workspace/shared');out=root/'lobachevsky-pearson-fixed-system-audit'
env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1')
qa=subprocess.check_output(['python',str(out/'check_pearson_system_independent.py')],env=env)
assert qa==(out/'independent-exact-checks.json').read_bytes()
checks=subprocess.check_output(['python',str(out/'verify_input_integrity.py')],env=env)
assert checks==(out/'input-integrity-checks.json').read_bytes()
integrity=json.loads(checks);result=json.loads(qa)
inputs=sorted(set([r['path'] for r in integrity['entries']]+[r['manifest'] for r in integrity['entries']]))
outputs=['INDEPENDENT_ACTUAL_PEARSON_AND_PARAMETER_SYSTEM_REVIEW_ZH.md','check_pearson_system_independent.py',
 'verify_input_integrity.py','build_audit_receipt.py','independent-exact-checks.json','input-integrity-checks.json','author-qa-rerun.json']
def row(p,role):
    b=p.read_bytes()
    return {'path':str(p.relative_to(root)),'role':role,'bytes':len(b),'sha256':sha256(b).hexdigest()}
receipt={
 'date':'2026-10-01','verdict':'PASS on the stated parameter domain; no frozen source revision required',
 'source_manuscript_sha256':'c6daa03605ab7b11985d9d63f128b872f8328fd64379ee2eae81008defd3805b',
 'source_manifest_sha256':'a4c65e5c3da4d5c2e2f97fa7fb811f06015154c37e8c30f6b5f2ca2718b641e7',
 'scope':'Exact sourced imaginary-shift Pearson identity in K[X]; five-even-moment and source state of dimension 2M+3; fixed-width falling-factorial degree recurrence; Christoffel and Geronimus parameter transfers with initial chart (0,1), canonical safe path and full denominator certificates; earliest formal-period mode and genuine cone resonance.',
 'files':[row(root/p,'bound_input') for p in inputs]+[row(out/p,'independent_audit_output') for p in outputs],
 'verification':{'manifest_count':integrity['manifest_count'],'verified_manifest_entries':integrity['verified_manifest_entries'],
  'unique_bound_files':integrity['unique_bound_files'],'author_QA_byte_identical':True,'author_total_counted_checks':3171,
  'independent_QA_byte_identical_on_repeat':True,'independent_total_counted_checks':result['total_counted_checks'],
  'independent_exact_counts':result['exact_counts']},
 'independence':{'author_code_imported':False,'author_Bernoulli_routine_reused':False,
  'real_periods_evaluated':False,'p_adic_periods_evaluated':False,'floating_proof_steps':False,
  'source_file_writes':False,'remote_writes':False,
  'auditor_helper_provenance':'The auditor independently reused its own exact polynomial and step-M moment helpers from the bound previous periodic-seed audit; all current source, transfer, denominator, contour-sign and resonance checks were newly implemented.',
  'method':'Exact step-M triangular moments and cancelled P/E entries; separate formal constant and X coefficients; polynomial quotient derivatives for sources; Gaussian-rational local residues and contour orientation; all free-state matrix columns and degree clearing; full actual paths and paid determinant reconstruction.'},
 'primary_literature_checked_read_only':[
  {'url':'https://dlmf.nist.gov/18.19.E7','purpose':'Exact Meixner-Pollaczek weight normalization.'},
  {'url':'https://arxiv.org/html/1101.2982v2','locations':['Section 2.1','Section 3.3'],
   'purpose':'Verified distinct positive weights, separate multiple orthogonality, and analytic-strip integration-by-parts conditions; no transfer of their recurrence or interlacing conclusions to the signed derivative family.'}],
 'critical_exact_findings':[
  'At y=ik, H has residue -i s c(k)/pi and w has principal part k c(k)/(pi z^2)-i c(k)/(pi z).',
  'Positive rectangle orientation, the half-real-axis factor pi i and a_pm(ix)=-i A_pm(x) produce the stated positive source.',
  'Zero and iM are removable boundary points after the rational multiplier, including N=0; no half-residue is inserted.',
  'The finite formal-period measure satisfies exact adjacent signed-node balance and four zero boundary terms, so the contour identity genuinely extends to K[X].',
  'kappa_n=-2M(6N+6+n-J); the cone J<6N+6 ensures all degree reconstructions are defined.',
  'For all J>N the first X index is max(0,J-6N-1); below J=6N+1 the divided-difference derivative sign is (-1)^(6N-J+1).',
  'At J=6N+6+n0 the first missing period coordinate is u_(n0+5), exactly where kappa_n0 vanishes.',
  'The Geronimus denominator is 2 a^5(a-b)^6 and vanishes at J=N; the pole-bearing initial chart and J-first path are essential.',
  'The fixed-width falling relation has at most 2M+10 terms and leading coefficient M(2J-12N-2M-10-n).',
  'All N-step, J-step, initial and degree-clearing certificates were checked separately, including free abstract-state columns.',
  'Actual entries retain (-1)^(d+i+j)u_(d+i+j), and the actual normalization determinant exponent remains 2h(d+5N).'],
 'logical_limits':[
  'All transports retain J>N; five-even-moment completion is asserted on J<6N+6 only.',
  'Source channels are a sufficient ambient state, not independent unknown periods or a claimed minimal dimension.',
  'Initial chart (0,1) retains the nonzero formal X direction; pole-free data cannot regenerate it via X-independent linear transfers.',
  'Formal coefficient transport acts on algebraic c and K[X], never on an unknown real period as a Galois element.',
  'Contour decay is proved at fixed N,J and fixed test degree and is not a uniform growing-parameter estimate.',
  'Two legal paths agree on the actual compatible state; arbitrary-state matrix invertibility or universal commutativity is not asserted.',
  'Fixed-width degree recurrence, raw monomial completion, fixed-parameter-state recurrence and growing determinant closure are distinct claims.',
  'Rational-ray fixed coordinate recurrences have order at most 2M+3; growing-degree entries and growing determinants are not fixed coordinates.',
  'Paid d remains in the reconstruction range and all original scaling, Vandermonde, embedding, outer-block and exact Schur fees remain.',
  'The displayed clearing has log cost O(h log h) per entry in the target range and can give an O(h^2 log h) determinant cost; no positive-content or net-budget improvement is claimed.',
  'The MP signed difference and derivative interface does not satisfy the cited positive multiple-orthogonality hypotheses without additional proof.',
  'No required actual fine spectral gap, new negative norm budget, original conjecture proof, or new broad impossibility result is established.',
  'Finite exact QA is not an all-parameter proof and does not test existence of the unknown original zero relation.'],
 'next_unproved_interface':'Relate the actual solution of the fixed parameter system to degree-growing determinant minors or the complete paid Schur spectrum, with all arithmetic and normalization costs retained.'}
(out/'AUDIT_PROVENANCE.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
files=sorted(p for p in out.iterdir() if p.is_file() and p.name!='SHA256SUMS')
(out/'SHA256SUMS').write_text(''.join(sha256(p.read_bytes()).hexdigest()+'  '+p.name+'\n' for p in files))
print(json.dumps({'status':'passed','output_count':len(files),'independent_checks':result['total_counted_checks'],
 'audit_sha256':sha256((out/outputs[0]).read_bytes()).hexdigest(),
 'receipt_sha256':sha256((out/'AUDIT_PROVENANCE.json').read_bytes()).hexdigest()},indent=2))
