#!/usr/bin/env python3
"""Independent tests of the two newly added mixed-modulus counterexamples."""
import sympy as sp
from independent_checks import X, cot_column, direct_original_column, cyclo_column
from check_all_modulus_map import smooth_weights

mod45=sp.Poly(sp.cyclotomic_poly(45,X),X,domain=sp.QQ)
terms={1:1,10:1,19:1,28:1,37:1,5:-5}
value=sum((c*sp.Matrix(cot_column(45,a,mod45)) for a,c in terms.items()),sp.zeros(mod45.degree(),1))
assert value==sp.zeros(mod45.degree(),1)
f=[terms.get(a,0)-terms.get(-a%45,0) for a in range(45)]
assert [f[a] for a in [1,16,31]]==[1,0,0]
print('N=45: distribution relation verified; unit fiber values [1,0,0] violate naive p=3 fiber constancy')

w=(X-X**-1)**4*(X+X**-1)
Q=4*(X**2-X**-2)+5*(X**4-X**-4)
termsH={3:14,5:-2,7:-11,9:5}
H=sum(c*(X**a-X**-a) for a,c in termsH.items())
assert sp.expand(w*Q-H)==0
print('Formal identity wQ=14(X^3-X^-3)-2(X^5-X^-5)-11(X^7-X^-7)+5(X^9-X^-9) verified')
# Direct ORIGINAL sine product, not the cotangent obstruction checker.
coeff=[4*x+5*y for x,y in zip(direct_original_column(105,1),direct_original_column(105,2))]
mod210=sp.Poly(sp.cyclotomic_poly(210,X),X,domain=sp.QQ)
remainder=cyclo_column(coeff,mod210)
nonzero=[(j,c) for j,c in enumerate(remainder) if c]
assert nonzero
print(f'M=105 original 4*T_1+5*T_2 is nonzero: polynomial remainder coefficient of X^{nonzero[0][0]} is {nonzero[0][1]}')
# Explicit nonzero effective primitive coefficient shows how R repairs the spurious kernel.
h=[termsH.get(a,0)-termsH.get(-a%105,0) for a in range(105)]
weights=smooth_weights(105)
effective=sum(c*h[m%105] for m,c in weights.items())
assert effective!=0
print(f'M=105: (R_105 H)(1)={effective}, despite H vanishing at all unit indices')
print('PASS: mixed-modulus obstructions are exact and do not contradict actual injectivity')
