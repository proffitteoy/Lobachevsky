"""Exact sign certificates for log-balanced Lobachevsky linear forms.

No floating-point period evaluations are used. A successful result certifies
a sign using the integral representation proved in the research note.
An unsuccessful result is inconclusive, never a claim of a zero relation.
Dependencies: SymPy; local small_angle_checks.py.
"""
from __future__ import annotations
from pathlib import Path
import json
import sympy as s
from small_angle_checks import log_exponents


def certify(c: list[int], n: int) -> dict:
    if not c or not any(c): raise ValueError('a nonzero coefficient vector is required')
    if not all(type(v) is int for v in c): raise TypeError('coefficients must be integers')
    jmax=max(j for j,v in enumerate(c,1) if v)
    if n<=jmax: raise ValueError('N must exceed the largest supported index')
    if sum(j*v for j,v in enumerate(c,1)) or log_exponents(c):
        return {'certified':False,'reason':'requires M1=0 and exact prime-log balance'}
    z=s.Symbol('z')
    rational=s.factor(sum(s.Rational(j*v,1)/(1-j*j*z)
                          for j,v in enumerate(c,1) if v))
    num,den=s.fraction(rational)
    num=s.Poly(num,z,domain=s.QQ); den=s.Poly(den,z,domain=s.QQ)
    # Normalize denominator to be positive at z=0, hence throughout the interval.
    if den.eval(0)<0: num=-num; den=-den
    if num.is_zero: raise AssertionError('distinct poles make a nonzero vector impossible here')
    order=min(m[0] for m,coef in num.terms() if coef)
    reduced=s.Poly(s.cancel(num.as_expr()/z**order),z,domain=s.QQ)
    end=s.Rational(1,n*n)
    roots=int(reduced.count_roots(0,end))
    ans={'coefficients':c,'N':n,'certified':roots==0,
         'numerator':str(num.as_expr()),'denominator':str(den.as_expr()),
         'vanishing_order_at_zero':order,
         'nonzero_numerator_roots_in_closed_interval':roots,
         'interval_end':str(end)}
    if roots==0:
        ans['sign_of_lobachevsky_linear_form']=int(s.sign(reduced.eval(0)))
    else: ans['reason']='polynomial sign test is inconclusive'
    return ans

if __name__=='__main__':
    examples=[([4,-4,0,1],9),([-32,36,0,-12,0,0,0,1],17),
              ([-4,4,0,-1],9),([4000000,-4000000,0,1000000],9)]
    rows=[certify(c,n) for c,n in examples]
    assert all(row['certified'] for row in rows)
    assert [row['sign_of_lobachevsky_linear_form'] for row in rows]==[1,1,-1,1]
    data={'scope':'Exact rational-polynomial sign certificates for specified balanced vectors.',
          'examples':rows}
    path=Path(__file__).with_name('balanced_sign_results.json')
    path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
    print('PASS',len(rows),'exact sign certificates. Wrote',path)
