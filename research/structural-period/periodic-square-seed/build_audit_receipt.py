#!/usr/bin/env python3
from pathlib import Path
from hashlib import sha256
import json,subprocess,os
root=Path('/workspace/shared');out=root/'lobachevsky-periodic-square-seed-audit'
env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1')
qa=subprocess.check_output(['python',str(out/'check_periodic_seed_independent.py')],env=env)
assert qa==(out/'independent-exact-checks.json').read_bytes()
checks=subprocess.check_output(['python',str(out/'verify_input_integrity.py')],env=env)
assert checks==(out/'input-integrity-checks.json').read_bytes()
integrity=json.loads(checks);result=json.loads(qa)
inputs=sorted(set([r['path'] for r in integrity['entries']]+[r['manifest'] for r in integrity['entries']]))
outputs=['INDEPENDENT_PERIODIC_SEED_AND_KUBERT_REVIEW_ZH.md','check_periodic_seed_independent.py',
 'verify_input_integrity.py','build_audit_receipt.py','independent-exact-checks.json','input-integrity-checks.json','author-qa-rerun.json']
def row(p,role):
    b=p.read_bytes()
    return {'path':str(p.relative_to(root)),'role':role,'bytes':len(b),'sha256':sha256(b).hexdigest()}
receipt={
 'date':'2026-10-01','verdict':'PASS within the stated mathematical scope; no frozen source revision required',
 'source_manuscript_sha256':'96cb0f1d3474a89369eb58b64d118983c767257e1d1d4158400edcabe9a9b0e9',
 'source_manifest_sha256':'c9e3ed8cd72a0097919c5a5c4c11d8a812b4502e9df07a1b1d516048e6f899c5',
 'scope':'Normalized square-factorial seed and at most 4M-dimensional differential system; exact rational step-M residue and Abel boundary return; integer Newton quotient interface and order-two tail recurrence; complete normalized-pencil invariance under pure Kubert lifts; finite scalar-lift frequency rule.',
 'files':[row(root/p,'bound_input') for p in inputs]+[row(out/p,'independent_audit_output') for p in outputs],
 'verification':{'manifest_count':integrity['manifest_count'],'verified_manifest_entries':integrity['verified_manifest_entries'],
  'unique_bound_files':integrity['unique_bound_files'],'author_QA_byte_identical':True,'author_total_counted_checks':4111,
  'independent_QA_byte_identical_on_repeat':True,'independent_total_counted_checks':result['total_counted_checks'],
  'independent_exact_counts':result['exact_counts']},
 'independence':{'author_code_imported':False,'author_Bernoulli_routine_reused':False,
  'real_periods_evaluated':False,'p_adic_periods_evaluated':False,'floating_proof_steps':False,
  'source_file_writes':False,'remote_writes':False,
  'method':'Original step-M triangular moments, log-coordinate ramification series, polynomial quotient-ring identities, exact rational antiparts, actual monomial and square-basis pencil reconstruction and valuation checks.'},
 'additional_explicit_certificates':{
  'system_denominator':'Delta=2w^M+z-2 has Delta^2=z(z-4); w_prime=-w Delta/[M z(z-4)].',
  'system_output':'C=2M N_c(w)(3-z-w^M)log(w)/[z(4-z)], already of degree less than 2M in w.',
  'imprimitive_clearing_witness':{'M':3,'r':2,'L':6,'c_lift':[0,0,4,0,-4,0],'m0_lift':'4/3'},
  'tail_recurrence_zero_coefficient_witness':{'M':5,'c':[0,4,-27,27,-4],'H_M':'0','H_2M_nonzero':True,
   'qualification':'General odd periodic algebraic interface example, not asserted to arise from an original primitive rational q relation.'}},
 'primary_literature_checked_read_only':[
  {'url':'https://arxiv.org/html/1203.4200','location':'Section 2.2 and Proposition 2.5','purpose':'Prior discrete-residue summability criterion; not claimed new.'},
  {'url':'https://dlmf.nist.gov/15.10.E1','purpose':'Gauss equation with parameters 1-alpha, 1+alpha, 3/2 and variable z/4.'},
  {'url':'https://math.mit.edu/~rstan/pubs/pubfiles/45.pdf','purpose':'Standard D-finite and P-recursive reference; current infinite-pole argument independently proved.'}],
 'logical_limits':[
  'The normalized seed is M^(2n)(2n+1)! times a_n, and this n-dependent normalization is not a free actual-matrix row factor.',
  'The at-most-4M bound concerns differential dimension and ODE order, not a separately proved bound on coefficient recurrence span.',
  'The log branch is the analytic germ at w=1 with log(1)=0; the specified coefficient sequence resolves singular system initial data.',
  'Good-prime seed valuations require p not dividing M and local integrality of c. The bad-prime Htilde_M input is restricted to the original primitive direction and its correctly transported ledger.',
  'A lifted direction is not automatically primitive at the new conductor; L=6 with m0=4/3 is an exact counterexample to naively reapplying Htilde_L=1.',
  'The one-dimensional shift quotient is the finite-support rational orbit protocol, not a broad impossibility result for other methods.',
  'MZ poles are excluded before Abel pairing; no zero-times-infinity convention is used.',
  'Boundary evaluation is not multiplicative and cannot be pushed through a Schur inverse or used to bound matrix rank by M.',
  'The tail recurrence is cross-multiplied and does not divide by a possibly zero numerator coefficient.',
  'Exact pure-lift equality is for the entire pencil and includes singular cases; valuations and logarithms require nonzero determinants.',
  'All matrix entries remain in the original K; actual transported periods are separately defined analytic sums, not Galois images of an unknown real number.',
  'Finite scalar mixtures have only the proved leading-frequency rule. Low-frequency mixtures may alter the actual matrix and fine gaps.',
  'High-frequency dominance and no-gain conclusions retain the paid positivity and current arithmetic-certificate scope, with zero-period branches separate.',
  'Raw monomial non-P-recursiveness does not exclude transformed-basis, nonlinear or multivariable recurrences.',
  'No growing determinant closure, required fine core resonance, new negative norm budget, or original-conjecture proof is established.',
  'Finite exact QA checks do not replace all-parameter proofs; no original period relation is numerically tested.'],
 'next_unproved_interface':'Control the jointly growing integer Newton coefficients and pole residues strongly enough to obtain an actual determinant relation or a paid fine cancellation estimate.'}
(out/'AUDIT_PROVENANCE.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
files=sorted(p for p in out.iterdir() if p.is_file() and p.name!='SHA256SUMS')
(out/'SHA256SUMS').write_text(''.join(sha256(p.read_bytes()).hexdigest()+'  '+p.name+'\n' for p in files))
print(json.dumps({'status':'passed','output_count':len(files),'independent_checks':result['total_counted_checks'],
 'audit_sha256':sha256((out/outputs[0]).read_bytes()).hexdigest(),
 'receipt_sha256':sha256((out/'AUDIT_PROVENANCE.json').read_bytes()).hexdigest()},indent=2))
