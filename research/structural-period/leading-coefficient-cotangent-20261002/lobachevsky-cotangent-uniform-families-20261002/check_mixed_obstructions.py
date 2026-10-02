#!/usr/bin/env python3
from pathlib import Path
import sympy as s
import json
X=s.symbols('X')
def cot_i(a,N):
    phi=s.cyclotomic_poly(N,X)
    a%=N
    return s.rem((1+X**a)*s.invert(1-X**a,phi,X),phi,X)
# Fivefold distribution defeats the naive p=3 fiber claim at N=45.
coeff={1:1,10:1,19:1,28:1,37:1,5:-5}
assert s.rem(sum(c*cot_i(a,45) for a,c in coeff.items()),s.cyclotomic_poly(45,X),X)==0
odd={a:coeff.get(a,0)-coeff.get((-a)%45,0) for a in range(45)}
assert [odd[a] for a in [1,16,31]]==[1,0,0]
# Formal identity proving principal-block failure for all odd multiples of 105.
w=X**-5*(X**2-1)**4*(X**2+1)
Q=4*(X**2-X**-2)+5*(X**4-X**-4)
h={3:14,5:-2,7:-11,9:5}
H=sum(c*(X**a-X**-a) for a,c in h.items())
assert s.expand(w*Q-H)==0
# This exact obstruction is not an actual cotangent relation at M=105.
remainder=s.Poly(s.rem(sum(c*cot_i(a,105) for a,c in h.items()),s.cyclotomic_poly(105,X),X),X)
assert not remainder.is_zero
out={'checks_passed':4,'N45_unit_fiber_values':[1,0,0],'principal_block_singular_family':'every odd M divisible by 105','M105_actual_cotangent_remainder_nonzero':True,'M105_remainder_degree':remainder.degree(),'scope':'Counterexamples to attempted intermediate lemmas only, not to actual sin^4 injectivity'}
Path(__file__).with_name('mixed-obstruction-check-results.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
