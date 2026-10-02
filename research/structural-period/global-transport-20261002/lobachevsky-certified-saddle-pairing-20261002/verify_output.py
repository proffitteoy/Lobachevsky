#!/usr/bin/env python3
"""Independently inspect the saved Arb enclosure and omitted-radius guards."""
from pathlib import Path
import json,sys
HERE=Path(__file__).resolve().parent
from flint import arb,ctx
ctx.prec=4096
result=json.loads((HERE/'certificate-4096.json').read_text())
im=arb(result['Ahat_imaginary_part']);rr=arb(result['lambda_pairing']);err=arb(result['pairing_absolute_error_bound'])
lo=arb('0.43379988950215456698453180252831');hi=arb('0.43379988950215456698453180252832')
assert im>lo and im<hi
assert not rr.contains(0)
assert err<arb('9.615e-474')
# Rebuild algebraic radii from the stored isolating dyadics only.
lams=[arb((int(a)+int(b),-n-1),(int(b)-int(a),-n-1))for a,b,n in result['root_isolations']]
rs=[1/x for x in lams]
for i in [1,2]:
 poles=[arb(1)]+[1-r/rs[i]for j,r in enumerate(rs)if j!=i]
 assert all(abs(p)>arb('1/2')for p in poles)
for label in ['hhat_frobenius','lambda_frobenius']:assert arb(result[label]['den'])>0
start=5*rs[2]/4;end=3*rs[1]/4
assert start>rs[2] and start<end and end<rs[1]
assert arb(result['steps'][-1]['z']).overlaps(end)
assert all(arb(s['growth_log'])>0 for s in result['steps'])
checks={'saved_enclosure_excludes_zero':True,'displayed_32_digit_bracket_verified':True,'real_pairing_error_less_than_9.615e-474':True,'both_frobenius_radius_half_disks_contain_no_other_pole':True,'both_frobenius_tail_denominators_positive':True,'real_path_order_and_endpoint_verified':True,'all_logged_growth_factors_positive':True,'step_count':len(result['steps'])}
(HERE/'output-verification.json').write_text(json.dumps(checks,indent=2));print(json.dumps(checks,indent=2))
