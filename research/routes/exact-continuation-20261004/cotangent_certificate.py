#!/usr/bin/env python3
"""Exact corrected-cotangent matrix and a rational Sturm certificate at M=21."""
from fractions import Fraction as F
from math import gcd
import argparse,json,platform
import sympy as sp
from cotangent_probe import odd_matrix, apply_inverse


def cross_check(M):
    units=[a for a in range(1,(M+1)//2) if gcd(a,M)==1]
    H=sp.zeros(M,len(units))
    for col,a in enumerate(units):
        for j,v in ((1,2),(-1,2),(3,-3),(-3,-3),(5,1),(-5,1)):
            H[(a+j)%M,col]+=v;H[(-a+j)%M,col]-=v
    result=H
    for p in sp.factorint(M):
        A=sp.eye(M)
        for a in range(M):A[a,(p*a)%M]-=sp.Rational(1,p)
        result=A.inv()*result
    K=odd_matrix(M)
    assert K==result[units,:]
    # Direct cyclotomic rational-function check against the original cotangent sum.
    x=sp.symbols('x');phi=sp.Poly(sp.cyclotomic_poly(M,x),x,domain=sp.QQ)
    D=[sp.Poly(0,x,domain=sp.QQ)]
    for j in range(1,M):
        D.append((sp.Poly(1+x**j,x,domain=sp.QQ)*sp.invert(sp.Poly(1-x**j,x,domain=sp.QQ),phi)).rem(phi))
    for col in range(len(units)):
        lhs=sp.Poly(0,x,domain=sp.QQ)
        rhs=sp.Poly(0,x,domain=sp.QQ)
        for j in range(M):lhs+=D[j]*H[j,col]
        # Both the input and the output are odd; each upper-half coefficient has a reflected copy.
        for row,a in enumerate(units):rhs+=2*D[a]*K[row,col]
        assert (lhs-rhs).rem(phi).is_zero
    return K


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--out',default='cotangent_certificate.json');args=ap.parse_args()
    values=[]
    for M in (3,5,7,9,15,21,25,33,35,45):
        K=cross_check(M)
        values.append({'M':M,'dim':K.rows,'det':str(K.det(method='domain-ge'))})
    x=sp.symbols('x');K=odd_matrix(21)
    p=sp.Poly(K.charpoly(x).as_expr(),x)
    expected=(x+9)*(84*x**5-387*x**4-2881*x**3+8967*x**2-947*x+1102)/84
    assert sp.expand(p.as_expr()-expected)==0
    seq=[sp.Poly(f,x) for f in sp.sturm(p.as_expr(),x)]
    signs={};variations={}
    for label,side in (('minus_infinity',-1),('plus_infinity',1)):
        ss=[int(sp.sign(f.LC())*side**f.degree())for f in seq]
        signs[label]=ss;variations[label]=sum(a!=b for a,b in zip(ss,ss[1:]))
    assert variations['minus_infinity']-variations['plus_infinity']==4
    assert sp.gcd(p,p.diff()).degree()==0
    actual105=odd_matrix(105)
    det105=actual105.det(method='domain-ge')
    assert det105==sp.Rational(383377874079931951,10044216000)
    data={'python':platform.python_version(),'sympy':sp.__version__,
          'scope':'Actual corrected local d=2 cotangent map; no assertion on original period independence.',
          'M21_units':[1,2,4,5,8,10], 'M21_matrix':[[str(v)for v in row]for row in K.tolist()],
          'M21_characteristic_polynomial':str(sp.factor(p.as_expr())),
          'sturm_sequence':[str(f.as_expr())for f in seq], 'sturm_signs':signs,'sturm_variations':variations,
          'real_eigenvalues':4,'nonreal_eigenvalues':2,'M105_dim':24,'M105_det':str(det105),
          'independent_inverse_and_cyclotomic_checks':values,'all_passed':True}
    with open(args.out,'w')as f:json.dump(data,f,indent=2)
    print('10 matrix-inverse and direct cyclotomic cross-checks passed. M21: 4 real, 2 nonreal roots; det(K105) nonzero.')

if __name__=='__main__':main()
