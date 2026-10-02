#!/usr/bin/env python3
"""Exact regressions for the uniform prime-power proof (not a rank search).

Requires Python 3 and SymPy. It verifies the p=3,5,7 reciprocal-symbol
identities by a quotient-ring trace and checks two weaker-stencil
counterexamples by exact cyclotomic reduction.
"""
import math
import sympy as sp

z, lam, t = sp.symbols('z lam t')

def w(x):
    return (x - 1/x)**4 * (x + 1/x)

def numerator(p):
    eps = (-1)**((p-1)//2)
    return sp.expand(eps*p*(1-t)**2 + sp.Rational(7*p*p-p**4, 6)*t*(1-t) + p**4*t)

def check_trace(p):
    # In K[z]/(z^p-lam), the trace of z^j is zero for 0<j<p,
    # and the trace of 1 is p. Therefore the trace of a reduced
    # rational function is p times its constant coefficient.
    K = sp.QQ.frac_field(lam)
    modulus = sp.Poly(z**p-lam, z, domain=K)
    denom = sp.Poly((z*z-1)**4*(z*z+1), z, domain=K)
    inverse = sp.invert(denom, modulus)
    reduced = (sp.Poly(z**5,z,domain=K)*inverse).rem(modulus)
    actual = p*reduced.nth(0)
    expected = numerator(p).subs(t, ((lam+1/lam)/2)**2)/w(lam)
    assert sp.cancel(actual-expected) == 0
    print(f'p={p}: reciprocal-symbol trace verified; N_p(t) = {numerator(p)}', flush=True)

def cot_poly(M,j):
    # For odd j and a primitive 2Mth root zeta,
    # C_M(j)/i = -sum_{r=1}^{M-1} zeta^(j*r).
    # The common minus sign is immaterial to a zero relation.
    assert j % 2
    return sum(z**((j*r)%(2*M)) for r in range(1,M))

def check_stencil_relation(M, terms, coefficients):
    for a in coefficients:
        assert 1 <= a < M/2 and math.gcd(a,M)==1
    poly = sum(q*sum(c*cot_poly(M,2*a+k) for k,c in terms)
               for a,q in coefficients.items())
    rem = sp.rem(poly, sp.cyclotomic_poly(2*M,z), z)
    assert rem == 0
    print(f'M={M}: exact weaker-stencil relation {coefficients} verified modulo Phi_{2*M}', flush=True)

def main():
    symbol = 2*(z+1/z)-3*(z**3+z**-3)+(z**5+z**-5)
    assert sp.cancel(symbol-w(z)) == 0
    print('Band-symbol factorization verified', flush=True)
    for p in [3,5,7]:
        check_trace(p)
    check_stencil_relation(15,[(-1,1),(1,1)],{1:1,2:-3,4:1})
    check_stencil_relation(9,[(-1,1),(1,1),(-3,-1),(3,-1)],{1:2,2:7,4:2})
    print('All exact checks passed', flush=True)

if __name__ == '__main__':
    main()
