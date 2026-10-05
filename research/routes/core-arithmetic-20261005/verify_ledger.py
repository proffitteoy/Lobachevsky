#!/usr/bin/env python3
"""Verify the exact global product formula, not a floating-point balance."""
from pathlib import Path
from math import prod,log
import json
from small_prime_audit import norm_Q,PRIMES
ROOT=Path(__file__).resolve().parent
rows=[json.loads((ROOT/'small_prime_layers'/f'{p}.json').read_text())for p in PRIMES]
core=json.loads((ROOT/'core_results.json').read_text());v=norm_Q()
negative=prod(r['p']**r['E_minus']for r in rows)
positive_small=prod(r['p']**r['E_plus']for r in rows)
assert positive_small==2**70*5**12*11*13**7*23**4
positive=positive_small*int(core['full']['high_internal_norm'])
assert v.numerator*negative==v.denominator*positive
assert core['full']['high_common_ideal_norm']=='1'
print('exact global product formula passed')
print('P_small =',log(positive_small),'G_large = 0')
