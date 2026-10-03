#!/usr/bin/env python3
"""Bounded cross-check: original M=14,m=1,q=(1,-1,1) object only."""
from pathlib import Path
from math import comb, lcm
import hashlib
import json
import sympy as s
from sympy.matrices.normalforms import hermite_normal_form

SOURCE_NAME = '../inputs/normalizer-independent-results.json'
SOURCE = Path(__file__).resolve().parent / SOURCE_NAME
data = json.loads(SOURCE.read_text())
row = next(x for x in data['examples'] if x['q'] == [1, -1, 1])
x = s.Symbol('x')
f = x**3 - x**2 - 2*x + 1
red = lambda p: s.rem(p, f, x)
u = [s.Integer(0), s.Integer(1)]
for k in range(2, 157):
    u.append(red(x*u[-1] - u[-2]))
weights = [comb(3, j)*comb(4+j, 3) for j in range(4)]
A = sum(weights)
B = red(sum(weights[j] * sum((u[k]-u[3*k]+u[5*k])/s.Integer(k)**2
                            for k in range(1, 7*(1+j)+3+1)) for j in range(4)))
B_expected = sum(s.Rational(c)*x**i for i,c in enumerate(row['B_power_basis']))
assert s.expand(B-B_expected) == 0
assert A == 129
b = B/A
nb = s.resultant(f, b, x)
expected_numerator = 19589106380463562346024776461035877875346314247252336938165038600992549808043
expected_denominator = 5393684826089725885998018930071713843313744845558742081603632791552000000000
assert nb == -s.Rational(expected_numerator, expected_denominator)
D = lcm(*(int(s.denom(b.coeff(x,i))) for i in range(3)))
v = s.expand(D*b)
columns = [s.Matrix([D if i==j else 0 for i in range(3)]) for j in range(3)]
columns += [s.Matrix([red(v*x**j).coeff(x,i) for i in range(3)]) for j in range(3)]
H = hermite_normal_form(s.Matrix.hstack(*columns))
index = abs(int(H.det()))
dnorm = s.Rational(D**3,index)
assert dnorm.denominator == 1
assert dnorm == expected_denominator
assert dnorm == int(row['ideal_via_all_maximal_minors']['denominator_norm_b'])
num_norm = abs(nb)*dnorm
assert num_norm == expected_numerator and num_norm > 1
# For alpha=1/B, alpha I=num(b)^(-1); its norm is below 1, so alpha A is not integral.
coefficient_ideal_norm = 1/num_norm
assert coefficient_ideal_norm < 1
out = {
    'status':'PASS',
    'scope':'one original object; no asymptotic inference and no assumed relation established',
    'method':'independent SymPy polynomial recurrence and Rodrigues double sum; resultant norm; HNF ideal index',
    'sympy_version': s.__version__,
    'source':SOURCE_NAME,
    'source_sha256':hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
    'parameters':{'M':14,'m':1,'q':[1,-1,1],'A':A},
    'B_power_basis':[str(B.coeff(x,i)) for i in range(3)],
    'norm_b':str(nb),
    'denominator_ideal_norm':str(dnorm),
    'numerator_ideal_norm':str(num_norm),
    'numerator_digits':len(str(num_norm)),
    'alpha_one_over_B':{
        'scaled_B':'1', 'scaled_A':'1/b (nonintegral)',
        'scaled_coefficient_ideal_norm':str(coefficient_ideal_norm),
        'numerator_only_certificate_ratio':str(coefficient_ideal_norm),
        'same_pair_ideal_certificate_ratio':'1'
    },
    'integral_basis_dependency':'O_K=Z[x] for x=2cos(pi/7), as independently established in frozen source audit'
}
print(json.dumps(out,indent=2,sort_keys=True))
