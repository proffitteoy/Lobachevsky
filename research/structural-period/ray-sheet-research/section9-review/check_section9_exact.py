#!/usr/bin/env python3
"""Independent exact algebra for the focused ray-system Section 9 review.

This script tests polynomial identities. It does not replace the analytic proof
in SECTION9_FOCUSED_REVIEW.md and makes no global-conjecture claim.
"""
from pathlib import Path
from hashlib import sha256
import json
import sympy as s

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / 'inputs' / 'PEARSON_SOURCE.md'
EXPECTED = 'c6daa03605ab7b11985d9d63f128b872f8328fd64379ee2eae81008defd3805b'
assert sha256(SOURCE.read_bytes()).hexdigest() == EXPECTED

y, z, eps, j, x, k, M, r = s.symbols('y z eps j x k M r')
f = 2*z**3 - 5*z**2 - 12*z - 1
ideal = z**2*f
L = y**4*((y-1)**6*(y+2) - (y+1)**6*(y-2))
assert s.expand(L + 4*y**4*f.subs(z, y*y)) == 0
assert s.expand(L).coeff(y, 10) == -8
assert L.subs(y, 2) == 64

# Exact scaled Pearson identities for each of the six supplementary moments.
checks = 3
for n in range(6):
    pn = y**4*((y-(1+eps))**6*(y+2+j*eps)*y**(2*n)
               - (y+(1+eps))**6*(y-(2+j*eps))*(y+eps)**(2*n))
    assert s.expand(pn.subs(eps, 0) - y**(2*n)*L) == 0
    assert s.expand(s.expand(pn).coeff(y, 2*n+10) + 8 + 2*eps*(6+n-j)) == 0
    checks += 2

# For fixed source nodes, both source coefficients have k-degree at most 7.
aminus = x**4*(x-M*(k+1))**6*(x+M*(2*k+j))
for n in range(6):
    ap = aminus*x**(2*n)
    vcoef = (ap+x*s.diff(ap,x)).subs(x,r)
    zcoef = (x*ap).subs(x,r)
    assert s.degree(vcoef,k) <= 7
    assert s.degree(zcoef,k) <= 7
    checks += 2

# Geronimus normalized denominator, and its exact quotient-algebra inverse.
dnorm = 2*(2+(j+1)*eps)**5*(1+j*eps)**6
assert dnorm.subs(eps,0) == 64
inv = s.invert(4-z, ideal, z)
assert s.rem((4-z)*inv-1, ideal, z) == 0
qnorm = s.div((-4*ideal)-64, 4-z, z)
assert qnorm[1] == 0
assert s.rem(-qnorm[0]/64-inv, ideal,z) == 0
checks += 4

def dual_matrix(multiplier):
    return s.Matrix(5,5,lambda row,col:
        s.expand(s.rem(z**row*multiplier,ideal,z)).coeff(z,col))

G = dual_matrix(inv)
C = dual_matrix((1-z)**6)
R = s.rem(256*(1-z)**6*s.invert((4-z)**2,ideal,z),ideal,z)
A = dual_matrix(R)
assert A == 256*C*G*G
expected = s.Matrix([
    [16,-88,132144,1615976,1061680],
    [0,16,530752,6502224,4270176],
    [0,0,2135104,26151808,17177664],
    [0,0,8588832,105201088,69095968],
    [0,0,34547984,423164640,277941008],
])
assert A == expected
lam=s.symbols('lambda')
characteristic=(lam-16)**2*(lam**3-385277200*lam**2+707092545536*lam-17592186044416)
assert s.expand(A.charpoly(lam).as_expr()-characteristic)==0
assert R.subs(z,0)==16 and s.diff(R,z).subs(z,0)==-88
checks += 4

# The quotient roots give distinct positive rates in the claimed ordering.
assert f.subs(z,-s.Rational(3,2)) < 0 < f.subs(z,-1)
assert f.subs(z,-s.Rational(1,10)) > 0 > f.subs(z,-s.Rational(1,12))
assert f.subs(z,4) < 0 < f.subs(z,s.Rational(81,20))
checks += 3

result={
    'scope':'Focused exact Section 9 identities; not a complete ray-paper audit',
    'status':'passed', 'counted_assertions': checks,
    'pearson_source_sha256':EXPECTED,
    'reviewed_ray_text_sha256_from_pretransition_read':
        '2a8ef38f8c27de414a63667c62b03efe09d87550671da1864d59605904b73812',
    'normalized_pearson_limit':str(s.expand(L)),
    'geronimus_denominator_limit':64,
    'homogeneous_limit_matrix':[[int(v) for v in A.row(i)] for i in range(5)],
    'characteristic_polynomial':str(characteristic),
    'source_limit':'16 I_(2M-2); source-to-moment limit zero',
    'analytic_qualification':'0 remains a possible system singularity on other sheets',
}
print(json.dumps(result,indent=2))
