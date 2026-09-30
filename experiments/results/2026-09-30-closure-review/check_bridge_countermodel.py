"""Exact countermodel to an insufficient GENERAL proof criterion.

This does not concern the actual Lobachevsky values or Rodrigues weights.
No floating-point evidence is used for the identities or denominator norm.
"""
from __future__ import annotations
import json, math, platform
from pathlib import Path
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form


def pell_pair(n:int)->tuple[int,int]:
    a,b=1,0
    for _ in range(n):
        a,b=99*a+140*b,70*a+99*b
    return a,b


def period(modulus:int)->int:
    state=(1,0)
    for count in range(1,modulus*modulus+1):
        a,b=state
        state=((99*a+140*b)%modulus,(70*a+99*b)%modulus)
        if state==(1,0):
            return count
    raise AssertionError('invertible finite-state recurrence failed to return')


def run():
    rows=[]
    for n in range(1,65):
        a,b=pell_pair(n)
        assert a*a-2*b*b==1
        assert a%2==1 and b>0 and math.gcd(a,4)==1
        # Positivity and epsilon <= 1/a^2, by squaring nonnegative quantities.
        assert a*a>2*b*b
        assert (a*a-1)**2<=2*a*a*b*b
        # 3*x_n-y_n = 4*(a-b*sqrt(2))/a.
        multiplication=sp.Matrix([[4*a,-8*b],[-4*b,4*a]])
        snf=smith_normal_form(multiplication,domain=sp.ZZ)
        s=[abs(int(snf[i,i])) for i in range(2)]
        assert s==[4,4]
        den=math.prod(a//math.gcd(a,v) for v in s)
        norm=sp.Rational(int(multiplication.det()),a*a)
        assert den==a*a and den*norm==16
        rows.append({'n':n,'a':str(a),'b':str(b),'denominator_ideal_norm':str(den),'norm_integer':16})
    modular=[];checks=0
    for p in (2,3,5,7):
        for alpha in (1,2,3):
            mod=p**alpha;k=period(mod)
            vanish_after=p**((alpha+1)//2)
            for n in range(vanish_after,vanish_after+64):
                a,b=pell_pair(n)
                T=16*n+2;e=0
                while p**(e+1)<=T:e+=1
                factor=p**(2*e)
                assert factor*a%mod==0 and factor*b%mod==0
                checks+=1
            modular.append({'p':p,'alpha':alpha,'recurrence_period':k,'conservative_vanishing_threshold':vanish_after})
    out={'description':'Countermodel to automaticity + uniform exponential approximation + Galois matrix nonsingularity; NOT a Milnor counterexample.',
         'lambda':'99+70*sqrt(2)','target':[1,3],'exact_rational_relation':[3,-1],
         'exact_SNF_cases':len(rows),'fixed_precision_checks':checks,'rows':rows,'modular_periods':modular,
         'python':platform.python_version(),'sympy':sp.__version__}
    Path(__file__).with_name('bridge_countermodel.json').write_text(json.dumps(out,indent=2),encoding='utf8')
    print('Exact SNF cases:',len(rows),'Fixed precision checks:',checks)
    print('All norm integers are 16. This refutes the proposed general bridge, not the target conjecture.')

if __name__=='__main__':run()
