#!/usr/bin/env python3
"""Verify a symbolic zero-boundary lift; numerical volumes are diagnostics only.

The exact wedge computation works for every field of characteristic zero after
rationalization. No claim of a complete triangulation or of Milnor's conjecture.
"""
from pathlib import Path
import json
import mpmath as mp

# Multiplicative-factor coordinates: t, z, 1-z, 1-t*z, 1-t.
BASIS = ['t', 'z', '1-z', '1-t*z', '1-t']

def wedge(x, y):
    return [[x[i] * y[j] - x[j] * y[i] for j in range(5)] for i in range(5)]

def scale_add(dst, source, coefficient):
    for i in range(5):
        for j in range(5):
            dst[i][j] += coefficient * source[i][j]

# Term list for [tz]-[t]+[t(1-z)/(1-tz)]-[(1-z)/(1-tz)].
terms = [
    (1, [1,1,0,0,0], [0,0,0,1,0]),
    (-1,[1,0,0,0,0], [0,0,0,0,1]),
    (1, [1,0,1,-1,0],[0,0,0,-1,1]),
    (-1,[0,0,1,-1,0],[0,1,0,-1,1]),
]
lhs = [[0]*5 for _ in range(5)]
for coefficient, z_factors, one_minus_z_factors in terms:
    scale_add(lhs, wedge(z_factors, one_minus_z_factors), coefficient)
rhs = wedge([0,1,0,0,0], [0,0,1,0,0])
assert lhs == rhs
# At a root of unity, z=0 in the rationalized multiplicative group.
assert all(lhs[i][j] == 0 for i in (0,2,3,4) for j in (0,2,3,4))

mp.mp.dps = 80

def bw(z):
    return mp.im(mp.polylog(2,z)) + mp.log(abs(z))*mp.arg(1-z)

checks=[]
for N in (7,15,25,35,63,105,127):
    for a in (1,):
        z = mp.exp(2j*mp.pi*a/N)
        for s in ('0.2','0.5','0.8'):
            t = mp.mpf(s)
            c = (1-z)/(1-t*z)
            error = abs(bw(z)-(bw(t*z)-bw(t)+bw(t*c)-bw(c)))
            assert error < mp.mpf('1e-70')
            checks.append({'N':N,'a':a,'t':s,'volume_identity_error':mp.nstr(error,10)})
result={
    'scope':'exact symbolic boundary identity, volume diagnostics only; NOT a complete geometric gluing and NOT the general conjecture',
    'factor_basis':BASIS,
    'exact_terms':[{'coefficient':c,'shape_factor_vector':x,'one_minus_shape_factor_vector':y} for c,x,y in terms],
    'boundary_matrix':lhs,
    'equals':'z wedge (1-z)',
    'at_root_of_unity':'zero in rationalized exterior square',
    'precision_digits':80,
    'numerical_checks':checks,
}
path=Path(__file__).with_name('five_term_closure_certificate.json')
path.write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf8')
print(json.dumps({'exact_wedge_entries_verified':25,'volume_diagnostics':len(checks),'output':str(path)},indent=2))
