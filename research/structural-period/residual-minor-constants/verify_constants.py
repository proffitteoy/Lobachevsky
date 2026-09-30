#!/usr/bin/env python3
"""Exact rational certificates for the fixed elementary constants in REPORT_ZH.
This locally authored script proves only elementary inequalities; it does not
scan residual minors or infer an asymptotic statement from finite examples.
"""
from fractions import Fraction as F
from math import factorial
import json
from pathlib import Path


def log_bounds(x, n=400):
    if x < 1:
        lo, hi = log_bounds(1/x, n)
        return -hi, -lo
    z = (x-1)/(x+1)
    s = sum((2*z**(2*k+1)/F(2*k+1) for k in range(n)), F(0))
    tail = 2*z**(2*n+1)/F(2*n+1)/(1-z*z)
    return s, s+tail

claims = [
    ('log(4/3)', F(4,3), F(287683,10**6)),
    ('log(39)', F(39), F(3663562,10**6)),
    ('log(20)', F(20), F(2995733,10**6)),
    ('log(20/19)', F(20,19), F(51294,10**6)),
    ('log(43/250)', F(43,250), F(-1760260,10**6)),
]
cert = []
for label, x, ub in claims:
    lo, hi = log_bounds(x)
    assert hi < ub
    cert.append({'expression':label,'strict_upper_bound':str(ub),'proved':True,
                 'series_terms':400,'tail_formula':'2*z^(801)/(801*(1-z^2)); reciprocal for x<1'})
assert F(707,500)**2 < 2
# Therefore d=3-2sqrt(2)<3-2*(707/500)=43/250.
ubs = [q[2] for q in claims]
rho=F(1,20)
eta=ubs[0]+rho*ubs[1]+2*(rho*ubs[2]+(1-rho)*ubs[3])+(1-rho)*ubs[4]
assert eta < F(-4,5)
assert sum((F(4)**k/F(factorial(k)) for k in range(11)),F(0)) > 54
assert 54**4 > 8_000_000
assert ubs[2] < 3
out={'log_certificates':cert,'sqrt_lower_bound':'sqrt(2)>707/500',
     'd_upper_bound':'d<43/250','eta_strict_upper_bound':str(eta),
     'eta_less_than_minus_four_fifths':True,
     'epsilon_at_20_less_than_one_over_400':True,
     'epsilon_decreasing_for_B_ge_20':'d(log epsilon)/dB = 2/B + 2/(B*(2logB+4)) - 4/5 < 0'}
Path(__file__).with_name('constant_certificates.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
