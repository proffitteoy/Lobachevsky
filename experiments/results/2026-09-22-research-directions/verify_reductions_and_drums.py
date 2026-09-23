"""Independent numerical checks of formulas in research_derivations_zh.md.

These are floating-point checks, NOT interval certificates or proofs of
linear independence. Dependencies: mpmath. No network or repository writes.
"""
from __future__ import annotations
import json
from pathlib import Path
import random
import mpmath as mp


def lob(theta):
    return mp.im(mp.polylog(2, mp.exp(2j * theta))) / 2


def bloch(z):
    if z == 0 or z == 1:
        return mp.mpf(0)
    return mp.im(mp.polylog(2, z)) + mp.log(abs(z)) * mp.arg(1 - z)


def drum_volume(n: int, d, theta):
    if n < 3 or d <= 0 or not (0 <= theta <= mp.pi/n):
        raise ValueError('Require n >= 3, d > 0, 0 <= theta <= pi/n.')
    a = mp.exp(2j * mp.pi/n)
    b = mp.exp(d + 1j * theta)
    z2 = (b-a)/(1-a)
    z3 = (a*b-a)/(b-a)
    return n * (bloch(z2) + bloch(z3))


def maximal_d(n: int):
    t = mp.pi/n
    return mp.acosh(mp.cos(t) + 2*mp.sin(t)**2)


def angle_upper_bound(n: int, C):
    t = mp.pi/n
    return (2*lob((mp.pi-C)/2) + lob(C) + lob(C+2*t)
            + 2*lob((mp.pi-C-2*t)/2))


def dirichlet_L2(coefficients):
    q = len(coefficients)
    return sum(mp.mpf(c)*mp.zeta(2, mp.mpf(a)/q)
               for a,c in enumerate(coefficients, 1)) / q**2


def run():
    mp.mp.dps = 65
    fmt = lambda x: mp.nstr(x, 45)
    L3 = dirichlet_L2([1,-1,0])
    L8 = dirichlet_L2([1,0,1,0,-1,0,-1,0])
    A8, B8 = lob(mp.pi/8), lob(3*mp.pi/8)
    A12, B12 = lob(mp.pi/12), lob(5*mp.pi/12)
    errors = {
        'N8_difference': abs(A8-B8-mp.catalan/4),
        'N8_sum': abs(A8+B8-mp.sqrt(2)*L8/2),
        'N12_sum': abs(A12+B12-2*mp.catalan/3),
        'N12_difference': abs(A12-B12-3*mp.sqrt(3)*L3/16),
    }
    derivative_errors=[]
    for n in [3,5,12]:
        t=mp.pi/n; s=mp.sin(t); c=mp.cos(t)
        for r in map(mp.mpf,['1.1','2','5']):
            Q=r*r-2*r*c+1
            derived=2*s/Q*mp.log(4*r*s*s/Q)
            measured=mp.diff(lambda rr: drum_volume(n,mp.log(rr),mp.pi/n)/n,r)
            derivative_errors.append(abs(measured-derived))
    v3=3*lob(mp.pi/3)
    rows=[]
    for n in [3,4,5,6,20,100,1000,10000]:
        t=mp.pi/n; d=maximal_d(n)
        V=drum_volume(n,d,t)
        C=mp.acos(mp.cos(t)-mp.mpf('0.5'))-t
        rows.append({
            'n':n,'d_star':fmt(d),'theta_star':fmt(t),'V_star':fmt(V),
            'angle_formula_error':fmt(abs(V-n*angle_upper_bound(n,C))),
            'n_times_volume_deficit':fmt(n*(2*n*v3-V)),
            'leading_deficit_constant':fmt(mp.sqrt(3)*mp.pi**2/2),
            'fourth_order_scaled_remainder':fmt(n**3*(V-2*n*v3+mp.sqrt(3)*mp.pi**2/(2*n))),
            'fourth_order_constant':fmt(mp.sqrt(3)*mp.pi**4/12),
        })
    rng=random.Random(20260922)
    random_checks=[]
    for n in [3,4,5,8,20]:
        t=mp.pi/n; vmax=drum_volume(n,maximal_d(n),t)
        smallest_gap=mp.inf
        for _ in range(12):
            d=mp.exp(mp.mpf(str(rng.uniform(-5,2))))
            theta=t*mp.mpf(str(rng.random()))
            gap=vmax-drum_volume(n,d,theta)
            smallest_gap=min(smallest_gap,gap)
        random_checks.append({'n':n,'samples':12,'minimum_gap':fmt(smallest_gap)})
    n5_error=abs(drum_volume(5,maximal_d(5),mp.pi/5)
                 -5*(3*lob(mp.pi/5)+lob(2*mp.pi/5)))
    data={
        'status':'Numerical checks only; no interval arithmetic, no new independence theorem.',
        'decimal_precision':mp.mp.dps,
        'reduction_errors':{k:fmt(v) for k,v in errors.items()},
        'max_derivative_error':fmt(max(derivative_errors)),
        'maxima_and_asymptotics':rows,
        'random_comparisons':random_checks,
        'N5_geometric_identity_error':fmt(n5_error),
    }
    target=Path(__file__).with_name('numerical_checks.json')
    target.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(target)
    print('Maximum reduction error:',fmt(max(errors.values())))
    print('Maximum derivative error:',data['max_derivative_error'])
    print('All sampled volumes <= proposed maximum:',all(mp.mpf(x['minimum_gap'])>=0 for x in random_checks))

if __name__=='__main__':
    run()
