#!/usr/bin/env python3
"""Independent algebra checks supplementing the general proof in audit Section 9."""
from pathlib import Path
import json
import sympy as s
X=s.symbols('X')

def reduce_laurent(poly, n):
    terms={}
    for monomial in s.expand(poly).as_ordered_terms():
        power=int(monomial.as_powers_dict().get(X,0))
        coeff=s.simplify(monomial/X**power)
        assert not coeff.has(X)
        terms[power % n]=terms.get(power % n,0)+coeff
    return s.Poly(sum(c*X**e for e,c in terms.items()),X,domain=s.QQ)

def polynomial(M,q):
    return sum(c*(X**(2*a*r)-X**(-2*a*r))*(X**r-X**(-r))**4*(X**r+X**(-r))
               for r in range(1,M) for a,c in q.items())

# Formal exponential-to-trigonometric multiplier accounting.
assert s.simplify((2*s.I)*(2*s.I)**4*2/(2*s.I))==32
assert s.Rational(32,12)==s.Rational(8,3)

M=3
p=reduce_laurent(polynomial(M,{1:s.S.One}),2*M)
den=reduce_laurent(X**2-X**(-2),2*M)
phi=s.Poly(s.cyclotomic_poly(2*M,X),X)
assert s.rem(p-18*den,phi).is_zero
assert not s.rem(p,phi).is_zero
assert s.Rational(8,3)*M**4*s.Rational(9,16)==s.Rational(243,2)

# Independently check Laurent reduction against multiplying by a large power of X.
checks=5
for M in range(3,18):
    q={a:s.Rational((-1)**a,a+1) for a in range(1,(M+1)//2) if s.gcd(a,M)==1}
    original=polynomial(M,q)
    reduced=reduce_laurent(original,2*M)
    assert reduced.degree()<2*M
    phi=s.Poly(s.cyclotomic_poly(2*M,X),X)
    min_power=min(int(t.as_powers_dict().get(X,0)) for t in s.expand(original).as_ordered_terms())
    shift=max(0,-min_power)
    ordinary=s.Poly(s.expand(X**shift*original),X,domain=s.QQ)
    comparison=s.Poly(s.expand(X**shift*reduced.as_expr()),X,domain=s.QQ)
    assert s.rem(ordinary-comparison,phi).is_zero
    checks+=2
out={'checks_passed':checks,'M3_remainder':str(s.rem(p, s.Poly(s.cyclotomic_poly(6,X),X)).as_expr()),'verdict':'Exact criterion accepted; no uniform injectivity asserted.'}
Path(__file__).with_name('cyclotomic-check-results.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
