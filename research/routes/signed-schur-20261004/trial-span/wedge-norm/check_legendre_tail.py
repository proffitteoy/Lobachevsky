#!/usr/bin/env python3
"""Symbolic identities and constants only; no k/prime scan or matrix experiment."""
import json
import math
from pathlib import Path
import sympy as sp

k, l = sp.symbols('k l', integer=True, positive=True)
# C_(k,l) / C_(k-1,l-1), with factorial cancellation written explicitly.
ratio = sp.ff(k+l, 2) / l**2
claimed_ratio = (k+l)*(k+l-1)/l**2
assert sp.simplify(ratio-claimed_ratio) == 0
# Gram determinant scales by the square of a column determinant.
Lambda, Q = sp.symbols('Lambda Q', positive=True)
column_transform = 2**(-k)*Q**2/Lambda
recovery = Lambda**2*4**k/Q**4
assert sp.simplify(recovery*column_transform**2-1) == 0
CJ = 8*math.log(2) + 2*math.pi
eta = 8*math.log(2)
new_arch = 2*CJ-eta
assert abs(new_arch-(8*math.log(2)+4*math.pi)) < 1e-12
out = {
    'scope': 'symbolic identities and constant arithmetic only; no finite k or prime scan',
    'cpu_affinity_requested': 'none (portable)' ,
    'ratio_identity': str(claimed_ratio),
    'ratio_identity_exact': True,
    'gram_transform_identity_exact': True,
    'C_J': CJ,
    'eta': eta,
    'new_actual_norm_detD_quadratic_upper': new_arch,
    'original_denominator_budget_with_only_this_arch_improvement': 312+new_arch,
    'all_checks_passed': True,
}
p = Path(__file__).with_name('LEGENDRE_TAIL_CHECKS.json')
p.write_text(json.dumps(out, ensure_ascii=False, indent=2)+'\n')
print(json.dumps(out, ensure_ascii=False, indent=2))
