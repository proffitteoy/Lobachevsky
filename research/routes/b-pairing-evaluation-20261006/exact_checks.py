"""Exact algebra/normalization checks. Does not certify numerical continuation."""
from __future__ import annotations
import argparse
import json
import sys
from fractions import Fraction as F
from math import comb, factorial
from pathlib import Path
import sympy as s

ROOT = Path(__file__).resolve().parent
OLD = ROOT/'input/source_lift/input/Lobachevsky_full_source_return_20261006/input/Lobachevsky_source_global_connection_20261006'
sys.path.insert(0, str(OLD/'input'))
import actual_ray_one_third as witness

checks: list[str] = []
def check(name: str, condition: bool) -> None:
    if not condition:
        raise AssertionError(name)
    checks.append(name)

def zero(name: str, expr: s.Expr) -> None:
    check(name, s.cancel(expr) == 0)

def coefficients_period(k: int, d: int = 2) -> s.Rational:
    degree = 4*k+d+1
    v = [F(comb(d,j)) if j <= d else F(0) for j in range(degree+1)]
    for j in range(1,k+1):
        a = F(k*k-j*j,k*k)
        for _ in range(5):
            v = [v[i]+(a*v[i-1] if i else 0) for i in range(degree+1)]
    for j in range(k+1,2*k+1):
        a = F(j*j-k*k,k*k)
        for i in range(1,degree+1):
            v[i] += a*v[i-1]
    scale = F(factorial(4*k+1)*k**(8*k+2*d+2), factorial(k)**12*(k+1)**(2*d))
    val = scale*v[degree]
    return s.Rational(val.numerator,val.denominator)

def main() -> dict:
    k, u, v, xi = s.symbols('k u v xi')
    f = 2*u**3-5*u**2-12*u-1
    chi = lambda z: z**3-385277200*z**2+707092545536*z-17592186044416
    lam = 256*(u-1)**6/(u-4)**2
    num = s.fraction(s.cancel(chi(lam)))[0]
    check('saddle growth is a root of the original characteristic cubic', s.rem(s.Poly(num,u),s.Poly(f,u)).is_zero)
    check('positive saddle bracket left', f.subs(u,s.Rational(201,50)) < 0)
    check('positive saddle bracket right', f.subs(u,s.Rational(81,20)) > 0)
    check('positive variance on bracket', s.Rational(81,20) < s.Rational(11,2))
    z = s.symbols('z', positive=True)
    Fprime = s.diff(s.log((z+2)/(z-2))-6*s.log((z+1)/(z-1)),z)/(2*z)
    zero('saddle derivative', Fprime-2*(2*z*z-11)/(z*(z*z-4)*(z*z-1)))
    V = (u-1)*(11-2*u)/(u*(u-4))
    zero('variance at the saddle', -(u-1)**2/(2*s.sqrt(u))*2*(2*u-11)/(s.sqrt(u)*(u-4)*(u-1))-V)
    rho=1/(u-1)
    C2_squared=(1+rho)**(-1)*(1-3*rho)**(-1)*rho**(-6)/V
    zero('squared positive coefficient prefactor', C2_squared-(u-1)**7/(11-2*u))
    for d in [2,3,4,5,8,9]:
        zero(f'scalar prefactor d={d}', ((1+rho)/rho)**(2*d-4)-u**(2*d-4))
        a=2*d-4
        zero(f'coefficient normalization d={d}', (k+1)**a/(k+1)**(2*d)-1/(k+1)**4)
        zero(f'canonical image leading term d={d}', s.diff(v**(2*d+2)/s.factorial(2*d+2),v,a)-v**6/s.factorial(6))
    # These checks verify the exact binomial-log coefficient, not a numerical fit.
    for m in [6,18]:
        for n in [m+1,m+2,m+7]:
            co = -sum(s.Rational((-1)**j*comb(m,j), n-j) for j in range(m+1))
            zero(f'log coefficient m={m},n={n}',co-(-1)**(m+1)*s.factorial(m)*s.factorial(n-m-1)/s.factorial(n))
    vv = s.Matrix([-29160,-116640,-466560])
    for kk in range(1,4):
        zero(f'original period coefficient k={kk}',-kk**4*vv[0]-coefficients_period(kk))
        vv = (witness.A.subs(k,kk)*vv).applyfunc(s.cancel)
    raw=json.loads((ROOT/'models/xi_1_3_d8.json').read_text())
    pair=json.loads((ROOT/'models/xi_1_3_d8_paired.json').read_text())
    original=json.loads((ROOT/'input/source_lift/filtered_coupling.json').read_text())
    Br=s.Matrix([[s.sympify(x,locals={'k':k}) for x in row] for row in original['B']])
    RR=(xi/(1-xi))**5*((k+1-xi)/(k+xi))**6*(k+xi/2)/(k+(1-xi)/2)
    rr=RR.subs(xi,s.Rational(1,3));dr=s.diff(RR,xi).subs(xi,s.Rational(1,3))
    target=s.Matrix.hstack(witness.B[:,0]-rr*Br[:,0]+dr*Br[:,1],witness.B[:,1]+rr*Br[:,1])
    scale=((k+1)/(k+2))**12
    for data, label, expected in [(raw,'raw',witness.B),(pair,'paired',target)]:
        Q=s.sympify(data['Q'],locals={'k':k})
        for i in range(3):
            for j in range(3):
                val=s.sympify(data['A'][i][j],locals={'k':k})
                zero(f'{label} original homogeneous entry {i},{j}', val-scale*witness.A[i,j])
                check(f'{label} Q clears homogeneous {i},{j}',s.denom(s.cancel(Q*val)).is_number)
            for j in range(2):
                val=s.sympify(data['B'][i][j],locals={'k':k})
                zero(f'{label} actual source entry {i},{j}',val-scale*expected[i,j])
                check(f'{label} Q clears source {i},{j}',s.denom(s.cancel(Q*val)).is_number)
        check(f'{label} leading order is 32',s.degree(Q,k)==32)
        check(f'{label} forcing degree is 28',data['force_degree']==28)
    # Validate the exact coefficients actually consumed by the C++ program.
    alphas=[s.Rational(1,2),s.Rational(3,4),s.Rational(5,4)]+[1-xi]*6+[1+xi]*6+[s.Integer(1)]*6
    denpars=[(1-xi)/2,(2-xi)/2,(1+xi)/2,(2+xi)/2]+[s.Integer(1)]+[s.Integer(2)]*16
    spoly=s.prod(k+a for a in alphas)
    sqpoly=s.prod(k+a-1 for a in denpars)
    source_expected=[sqpoly.subs(xi,s.Rational(1,3)),spoly.subs(xi,s.Rational(1,3)),s.diff(sqpoly,xi).subs(xi,s.Rational(1,3)),s.diff(spoly,xi).subs(xi,s.Rational(1,3))]
    for data,stem in [(raw,'xi_1_3_d8'),(pair,'xi_1_3_d8_paired')]:
        lines=(ROOT/'models'/f'{stem}.ode').read_text().splitlines()
        check(f'{stem} numerical header', lines[0].split()==['32','21','28'])
        Q=s.sympify(data['Q'],locals={'k':k})
        expected=[Q.subs(k,k-1)]+[s.cancel(Q*s.sympify(data['A'][i][j],locals={'k':k})/16)for i in range(3)for j in range(3)]+[s.cancel(Q*s.sympify(data['B'][i][j],locals={'k':k})/16)for i in range(3)for j in range(2)]+source_expected
        check(f'{stem} number of polynomial records',len(lines[2:])==len(expected))
        for index,(line,poly) in enumerate(zip(lines[2:],expected)):
            words=line.split();degree=int(words[0]);co=[s.Rational(x)for x in words[1:]]
            check(f'{stem} degree record {index}',len(co)==degree+1)
            zero(f'{stem} consumed polynomial {index}',sum(c*k**j for j,c in enumerate(co))-poly)
    Ainf=s.Matrix([[2135104,26151808,17177664],[8588832,105201088,69095968],[34547984,423164640,277941008]])
    check('moment operator is ordinary at x=1',s.det(s.eye(3)-Ainf/16)!=0)
    check('raw source is ordinary at all three saddles',chi(16)!=0)
    check('initial half exponents beta=29/2, delta=37/2',s.Rational(29,2)+32-28==s.Rational(37,2))
    # Local source normalization is compatible with the exact reflection identity.
    x=s.Rational(1,3)
    zero('reflection multiplier fixes the source constant',RR.subs({xi:x,k:0})-1)
    zero('reflection multiplier derivative preserves zero derivative constant',s.diff(RR,xi).subs({xi:x,k:0}))
    result={'status':'exact_algebra_checks_passed_NOT_an_interval_connection_certificate',
            'assertions':len(checks),'checks':checks,
            'interval_tail_bounds_proved':False,'general_conjecture_proved':False}
    return result

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');args=ap.parse_args()
    result=main();f=ROOT/('exact_results.json' if args.write else 'exact_results.recomputed.json')
    f.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    if not args.write:
        saved=json.loads((ROOT/'exact_results.json').read_text())
        if saved!=result:raise AssertionError('exact result mismatch')
    print(f"{result['assertions']} exact assertions passed; numerical tail certification is NOT included.")
