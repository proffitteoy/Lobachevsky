#!/usr/bin/env python3
"""Separate exact checks: polynomial division/integration, Bareiss, and Smith ideals."""
from fractions import Fraction as F
from math import gcd, lcm
import json, random, platform, argparse
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
import tensor_probe as t


def div_Q(poly, source):
    # Independent sparse division in Q(sqrt(3))[x,y], lex order, Q=1-zxy+x^2y^2.
    p={(12*i,12*j):(v,0) for (i,j),v in poly.items()}
    quotient={}; z=(0,1 if source==1 else -1)
    while p:
        i,j=max(p); a=p.pop((i,j))
        if i<2 or j<2:
            raise ArithmeticError('g is not divisible by Q')
        key=i-2,j-2
        quotient[key]=t.add(quotient.get(key,t.Z),a)
        for loc,coef in (((i-1,j-1),t.mul(z,a)), ((i-2,j-2),t.neg(a))):
            val=t.add(p.get(loc,t.Z),coef)
            if val==t.Z:p.pop(loc,None)
            else:p[loc]=val
    return {key:v for key,v in quotient.items() if v!=t.Z}


def polynomial_integral(g, other, q):
    answer=(F(0),F(0))
    for source, qi in zip((1,5),q):
        if not qi:continue
        shift=0 if qi>0 else 6
        quotient=div_Q(g,source)
        for (a,b),coef in quotient.items():
            for (i,j),w in other.items():
                answer=t.add(answer,t.scale(coef,F(abs(qi)*w,(a+12*i+shift+1)*(b+12*j+shift+1))))
    return answer


def finite_integral(p,r,q):
    val=(F(0),F(0))
    period=0
    for (a,b),v in p.items():
        for (c,d),w in r.items():
            val=t.add(val,t.scale(t.finite_moment(a+c,b+d,q),v*w))
            if a+c==b+d:period+=v*w
    return val,period


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--out',default='tensor_validation.json');args=ap.parse_args()
    integral_checks=0
    for k in (2,3,4):
        gs=[t.correction(i,n-i) for n in (k,k-1) for i in range(1,n)]
        boundary=[{(0,0):1}]+[{(i,0):1} for i in range(1,k+1)]+[{(0,i):1} for i in range(1,k+1)]
        for q in ((1,-1),(1,-2),(2,3),(-2,1),(0,1)):
            for g in gs:
                for other in boundary+gs:
                    direct=polynomial_integral(g,other,q)
                    finite,period=finite_integral(g,other,q)
                    assert period==0 and direct==finite,(k,q,direct,finite,period)
                    integral_checks+=1
    # Fraction-free determinant checked against a different exact algebraic-field implementation.
    rng=random.Random(20261004);sqrt3=sp.sqrt(3);field=sp.QQ.algebraic_field(sqrt3)
    determinant_checks=0
    for n in range(1,7):
        for case in range(5):
            A=[[(rng.randrange(-5,6),rng.randrange(-5,6)) for _ in range(n)] for _ in range(n)]
            ours=t.det(A)
            exact=sp.polys.matrices.DomainMatrix.from_Matrix(sp.Matrix([[a+b*sqrt3 for a,b in row]for row in A])).convert_to(field).det()
            assert field.to_sympy(exact).expand()==ours[0]+ours[1]*sqrt3
            determinant_checks+=1
    smith_checks=0
    for a in range(-4,5):
        for b in range(-4,5):
            if not(a or b):continue
            S=smith_normal_form(sp.Matrix([[a,3*b],[b,a]]),domain=sp.ZZ)
            for d in range(1,19):
                expected=1
                for i in range(2):expected*=d//gcd(d,abs(int(S[i,i])))
                assert t.den_norm(a,b,d)==expected
                if d<=8:
                    kernel=sum((a*x+3*b*y)%d==0 and (b*x+a*y)%d==0 for x in range(d)for y in range(d))
                    assert d*d//kernel==expected
                smith_checks+=1
    data={'python':platform.python_version(),'sympy':sp.__version__,
          'direct_polynomial_integrals':integral_checks,'determinant_cross_checks':determinant_checks,
          'smith_cross_checks':smith_checks,'all_passed':True,
          'scope':'Independent computational routes, not an independent human mathematical audit.'}
    with open(args.out,'w')as f:json.dump(data,f,indent=2)
    print(data)

if __name__=='__main__':main()
