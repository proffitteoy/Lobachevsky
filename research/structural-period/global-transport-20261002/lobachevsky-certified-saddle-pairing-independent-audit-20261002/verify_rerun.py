#!/usr/bin/env python3
"""Validate the fresh run, compare all numerical fields, and expose serialization widening."""
from pathlib import Path
import json,sys
from hashlib import sha256
HERE=Path(__file__).resolve().parent
SRC=HERE.parent/'lobachevsky-certified-saddle-pairing-20261002'
from flint import arb,ctx
ctx.prec=4096
original=json.loads((SRC/'certificate-4096.json').read_text())
rerun=json.loads((HERE/'independent-rerun-4096.json').read_text())
for k in original:
    if k!='seconds':assert original[k]==rerun[k],k
assert len(rerun['steps'])==79 and not rerun['contains_zero']
raw=arb(rerun['raw_midpoint_pairing']);error=arb(rerun['pairing_absolute_error_bound'])
reconstructed=raw+arb(0,error)
serialized=arb(rerun['lambda_pairing'])
imaginary=-2*arb.pi()*reconstructed
assert reconstructed.rad()<arb('9.615e-474')
assert serialized.contains(reconstructed)
assert not reconstructed.contains(0)
assert imaginary>arb('0.43379988950215456698453180252831')
assert imaginary<arb('0.43379988950215456698453180252832')
assert arb(rerun['Ahat_imaginary_part']).contains(imaginary)
assert original['full_dimension']==rerun['full_dimension']==63
import flint
result={
 'rerun_success':True,
 'all_numerical_fields_identical':True,
 'steps':len(rerun['steps']),
 'full_dimension':rerun['full_dimension'],
 'bits':rerun['bits'],'order':rerun['order'],
 'python_flint_version':flint.__version__,
 'displayed_bracket_verified':True,
 'recomposed_certified_real_ball_radius':str(reconstructed.rad()),
 'recomposed_real_ball_radius_less_than_9_615e_minus474':True,
 'serialized_final_real_ball_radius':str(serialized.rad()),
 'serialization_note':'Default human-readable Arb serialization widens the final enclosure. The saved raw midpoint plus the saved propagated error reconstructs an enclosure with radius below 9.615e-474. Both enclosures exclude zero.',
 'input_sha256':sha256((SRC/'certificate-4096.json').read_bytes()).hexdigest(),
 'rerun_sha256':sha256((HERE/'independent-rerun-4096.json').read_bytes()).hexdigest()
}
(HERE/'rerun-verification.json').write_text(json.dumps(result,indent=2))
print(json.dumps({k:v for k,v in result.items() if 'radius' not in k},indent=2))
print('recomposed radius:',reconstructed.rad().str(30))
print('serialized radius:',serialized.rad().str(30))
