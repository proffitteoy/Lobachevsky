#!/usr/bin/env python3
"""Exact checks for the Lobachevsky cross-field note.

Run: python verify.py --output verification_results.json
Requires Python >= 3.10, sympy, mpmath.

The resultant calculations and cyclotomic-point checks are exact. The last
section contains numerical sanity checks only; it is not interval arithmetic.
Completeness of the torsion classification also uses the Beukers--Smyth
seven-transform lemma, explained in the accompanying mathematical note.
No test here proves Milnor's rational linear independence conjecture.
"""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction
import json
import math
from pathlib import Path
import platform

import mpmath as mp
import sympy as sp


def run_exact_checks() -> dict:
    x, y, k, z = sp.symbols('x y k z')
    f = x*x*y + y - x*y*y - x + x*y
    transforms = [
        f.subs(y, -y),
        f.subs(x, -x),
        f.subs({x: -x, y: -y}, simultaneous=True),
        f.subs({x: x*x, y: y*y}, simultaneous=True),
        f.subs({x: x*x, y: -y*y}, simultaneous=True),
        f.subs({x: -x*x, y: y*y}, simultaneous=True),
        f.subs({x: -x*x, y: -y*y}, simultaneous=True),
    ]
    expected = [
        4*x**2*(x*x+x+1)**2,
        4*x**2*(x*x+1)**2,
        4*x**4,
        4*x**6*(x*x+1)**2,
        4*x**4*(x**4+x**3+x*x+x+1)**2,
        4*x**4*(x+1)**4*(x*x-x+1)**2,
        4*x**6*(x*x+x+1)**2,
    ]
    resultant_output = []
    for idx, (g, target) in enumerate(zip(transforms, expected), 1):
        result = sp.factor(sp.resultant(f, g, y))
        assert sp.expand(result-target) == 0, (idx, result)
        resultant_output.append({'index': idx, 'resultant': str(result)})

    quartic = (y*y-k*y+1)**2-4*y*y
    disc = sp.factor(sp.discriminant(quartic, y))
    assert sp.expand(disc-256*k*k*(k-4)*(k+4)) == 0
    quartic1 = sp.expand(quartic.subs(k, 1))
    assert sp.expand(quartic1-(y*y-3*y+1)*(y*y+y+1)) == 0
    assert sp.discriminant(quartic1, y) == -3840
    # The factorization underlying the K_2/regulator identity.
    assert sp.expand(x*((1-x*y)*(1-y/x)-y)+f) == 0

    # Exact enumeration of the 60th-root grid in Q[z]/Phi_60.
    # The resultants first bound ord(X) to 2,3,4,5,6. Substitution in the
    # original quadratic then bounds ord(Y) to 1,3,4,6,10; thus 60 suffices.
    phi = sp.Poly(sp.cyclotomic_poly(60, z), z, domain=sp.QQ)
    powers = [sp.Poly(z**i, z, domain=sp.QQ).rem(phi) for i in range(60)]
    points = []
    for a in range(60):
        for b in range(60):
            value = (powers[(2*a+b) % 60] + powers[b]
                     - powers[(a+2*b) % 60] - powers[a]
                     + powers[(a+b) % 60])
            if value.is_zero:
                points.append({
                    'a': a, 'b': b, 'common_root_order': 60,
                    'order_X': 60//math.gcd(a, 60),
                    'order_Y': 60//math.gcd(b, 60),
                    'u_over_pi': str(Fraction(a, 30)),
                    't_over_pi': str(Fraction(b, 30)),
                })
    assert len(points) == 20, len(points)
    counts = Counter((p['order_X'], p['order_Y']) for p in points)
    assert dict(counts) == {(2, 3): 2, (3, 4): 4, (4, 6): 4, (5, 10): 8, (6, 1): 2}
    arc_points = [p for p in points if 10 < p['a'] <= 15 and 0 < p['b'] <= 10]
    assert {(p['a'], p['b']) for p in arc_points} == {(12, 6), (15, 10)}

    # Monge--Ampere Hessian: cot(gamma)=(1-cot(alpha)cot(beta))/(cot(alpha)+cot(beta)).
    A, B = sp.symbols('A B')
    C = (1-A*B)/(A+B)
    hessian = sp.Matrix([[A+C, C], [C, B+C]])
    assert sp.factor(hessian.det()) == 1

    # The rational-kernel derivative of the angular logarithm.
    r, c, s = sp.symbols('r c s', real=True)
    # d/dr Arg(1-r exp(i theta)) = -sin(theta)/(1-2r cos(theta)+r^2).
    # The first identity below is the equivalent Cauchy-kernel normalization.
    xi = (r+1/r)/2
    assert sp.factor(r*s/(2*(1-2*r*c+r*r)) - s/(4*(xi-c))) == 0

    return {
        'polynomial': str(f),
        'resultants_eliminating_Y': resultant_output,
        'quartic': str(quartic1),
        'quartic_discriminant': -3840,
        'family_discriminant': str(disc),
        'toric_torsion_point_count': len(points),
        'toric_torsion_order_counts': [
            {'order_X': a, 'order_Y': b, 'count': count}
            for (a, b), count in sorted(counts.items())
        ],
        'toric_torsion_points': points,
        'drum_arc_points': arc_points,
        'monge_ampere_determinant': 1,
        'multiplicative_curve_identity_verified': True,
        'cauchy_kernel_normalization_verified': True,
    }


def run_numerical_sanity_checks() -> dict:
    mp.mp.dps = 70
    lam = lambda t: mp.im(mp.polylog(2, mp.exp(2j*t)))/2
    volume = lambda a,b: lam(a)+lam(b)+lam(mp.pi-a-b)
    max_hessian_error = mp.mpf('0')
    max_radial_error = mp.mpf('0')
    max_H_error = mp.mpf('0')
    max_H_second_error = mp.mpf('0')
    for a,b in [(mp.mpf('0.4'),mp.mpf('0.8')),
                (mp.mpf('0.9'),mp.mpf('0.7')),
                (mp.pi/3,mp.pi/3)]:
        H = mp.matrix([[-mp.diff(lambda u: volume(u,b), a, 2),
                        -mp.diff(lambda u: mp.diff(lambda v: volume(u,v), b), a)],
                       [-mp.diff(lambda u: mp.diff(lambda v: volume(u,v), b), a),
                        -mp.diff(lambda v: volume(a,v), b, 2)]])
        max_hessian_error = max(max_hessian_error, abs(mp.det(H)-1))
    for theta in [mp.pi/5,2*mp.pi/5,3*mp.pi/4]:
        f = lambda r: mp.im(mp.polylog(2,r*mp.exp(1j*theta)))/2
        for r in [mp.mpf('0.2'),mp.mpf('0.7'),mp.mpf('1')]:
            lhs = r*mp.diff(f,r)+r*r*mp.diff(f,r,2)
            rhs = r*mp.sin(theta)/(2*(1-2*r*mp.cos(theta)+r*r))
            max_radial_error = max(max_radial_error, abs(lhs-rhs))
    def simple_H(t):
        u = mp.acos(mp.cos(t)-mp.mpf('0.5'))
        return 2*lam((u-t)/2)+2*lam((u+t)/2)
    for n in [3,4,5,7,12,50]:
        t = mp.pi/n
        u = mp.acos(mp.cos(t)-mp.mpf('0.5'))
        C = u-t
        old = (2*lam((mp.pi-C)/2)+lam(C)+lam(C+2*t)
               +2*lam((mp.pi-C-2*t)/2))
        max_H_error = max(max_H_error, abs(old-simple_H(t)))
        rhs = -(4*mp.cos(t)-1)/mp.sqrt(3+4*mp.cos(t)-4*mp.cos(t)**2)
        max_H_second_error = max(max_H_second_error, abs(mp.diff(simple_H,t,2)-rhs))
    errors = {
        'hessian_determinant_error': mp.nstr(max_hessian_error, 8),
        'radial_kernel_error': mp.nstr(max_radial_error, 8),
        'simplified_maximum_volume_error': mp.nstr(max_H_error, 8),
        'maximum_volume_second_derivative_error': mp.nstr(max_H_second_error, 8),
    }
    assert all(mp.mpf(v) < mp.mpf('1e-55') for v in errors.values()), errors
    return {'precision_decimal_digits': mp.mp.dps,
            'method': 'mpmath; non-interval sanity checks only',
            'errors': errors}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=Path('verification_results.json'))
    args = parser.parse_args()
    report = {
        'python_version': platform.python_version(),
        'sympy_version': sp.__version__,
        'mpmath_version': mp.__version__,
        'exact_checks': run_exact_checks(),
        'numerical_sanity_checks': run_numerical_sanity_checks(),
        'limitations': [
            'No assertion of literature priority.',
            'Toric torsion is not elliptic-curve group-law torsion.',
            'The completeness proof additionally uses the seven-transform lemma.',
            'No Milnor rational linear independence assertion follows from these checks.',
            'Numerical sanity checks are not rigorous interval certificates.',
        ],
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(f'Exact symbolic checks passed; {report["exact_checks"]["toric_torsion_point_count"]} toric torsion points.')
    print('Numerical sanity checks passed (not interval certificates).')
    print(f'Results: {args.output.resolve()}')

if __name__ == '__main__':
    main()
