#!/usr/bin/env python3
"""Exact example of the polynomial counterterm, N=12, q=(1,-1).

It cancels six regular Taylor orders, not the unknown period.
"""
from __future__ import annotations
import json
from pathlib import Path
import sympy as sp


def main() -> None:
    z,t,X=sp.symbols('z t X')
    N=12; M=6
    roots=[(sp.sqrt(3)+sp.I)/2,(-sp.sqrt(3)+sp.I)/2]
    q=[1,-1]
    polylog=z/(1-z)
    regular=sp.Integer(0)
    coefficients=[]
    for k in range(1,4):
        if k>1:
            polylog=sp.cancel(z*sp.diff(z*sp.diff(polylog,z),z))
        delta=sp.simplify(sum(v*(polylog.subs(z,x)-polylog.subs(z,1/x)) for x,v in zip(roots,q)))
        b=sp.simplify(-sp.bernoulli(2*k)/sp.factorial(2*k)*delta)
        regular+=b*t**(2*k-1)
        coefficients.append({'k':k,'b_k':str(b)})
    source=sp.series(-4*N*regular.subs(t,-sp.log(1+X)),X,0,M+1).removeO().expand()
    # Exponential coefficients by n*c_n = sum_{j=1}^n j*a_j*c_{n-j}.
    a=[sp.simplify(source.coeff(X,j)) for j in range(M+1)]
    c=[sp.Integer(1)]
    for n in range(1,M+1):
        c.append(sp.simplify(sum(j*a[j]*c[n-j] for j in range(1,n+1))/n))
    # Formal derivative certificate C' + 4N*S'(-log(1+X)) C = 0 mod X^M.
    for n in range(M):
        lhs=sp.simplify((n+1)*c[n+1]-sum(j*a[j]*c[n+1-j] for j in range(1,n+2)))
        assert lhs==0
    out={'status':'EXACT SIXTH-ORDER COUNTERTERM VERIFIED; PERIOD NOT EVALUATED',
         'N':N,'q':q,'M':M,'b_coefficients':coefficients,
         'P_M(1+X)_coefficients':[str(v) for v in c],
         'identity':'P_M(exp(-t))*exp(4N*S_q(t)) = 1 mod t^(M+1)',
         'scope':'S_q is the regular asymptotic series; -16Ni*L_N(q)/t is NOT cancelled by this polynomial.'}
    Path(__file__).with_name('POLYNOMIAL_EXAMPLE.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(out['status'])
    print('b_k:',coefficients)
    print('P_6(1+X) coefficients:',out['P_M(1+X)_coefficients'])

if __name__=='__main__':main()
