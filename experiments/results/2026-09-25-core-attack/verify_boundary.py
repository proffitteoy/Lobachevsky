#!/usr/bin/env python3
"""Exact control: the Frobenius data do not force independence of the real limit.

The constructed approximants are NOT the repository's Chebyshev approximants.
They have the same M=12 anchor congruence, nonzero coordinate determinant,
and converge exponentially to (1,2), which has an exact rational relation.
"""
from fractions import Fraction as F
from pathlib import Path
import json
import sympy as sp
from verify_core import RealCyclotomic, residue, js, fs


def main():
    K = RealCyclotomic(12)
    rows = []
    for p in sp.primerange(11, 60):
        t = F(1, 2*p*p*7**(p-1))
        anchor = K.anchor(6, p)
        b = [[F(i+1) + t*anchor[i][0], t*anchor[i][1]] for i in range(2)]
        mat = sp.Matrix([[sp.Rational(x.numerator,x.denominator) for x in row] for row in b])
        det = fs(mat.det())
        assert det != 0
        assert all(residue(2*p*p*b[i][j]-anchor[i][j],p) == 0
                   for i in range(2) for j in range(2))
        # sqrt(3)<2 gives an exact upper bound at either real embedding.
        err = max(t*(abs(a[0])+2*abs(a[1])) for a in anchor)
        assert err < F(2, 7**p)
        relation_approx = [2*b[0][j]-b[1][j] for j in range(2)]
        assert relation_approx != [0,0]
        rows.append(dict(p=p,approximation_power_basis=b,determinant=det,
                         error_bound_at_both_embeddings=err,
                         same_frobenius_congruence=True,
                         actual_approximant_relation=relation_approx))
    data = dict(status='control_not_the_Chebyshev_family',target=[1,2],
                exact_limit_relation=[2,-1],prime_checks=rows)
    out = Path(__file__).resolve().parent/'BOUNDARY_CONTROL.json'
    out.write_text(json.dumps(js(data),ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(f'PASS: {len(rows)} exact controls with the same anchor congruence and a dependent limit.')


if __name__ == '__main__':
    main()
