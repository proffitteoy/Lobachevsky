"""Exact local verification of the canonical Euler lift to the ORIGINAL d.
Finite coefficient checks accompany the all-order proof in REPORT_ZH.md.
"""
from pathlib import Path
import json
import sympy as s
from return_formula import local_lag_polynomials

def local_coeffs(xi,d,N=12):
    pol=local_lag_polynomials(xi,d);beta=2*d-s.Rational(3,2)
    b=[s.Integer(1)]
    for n in range(1,N):
        rhs=sum(b[n-j]*pol[j].eval(beta+n-j) for j in range(1,min(n,len(pol)-1)+1))
        den=pol[0].eval(beta+n)
        assert den!=0
        b.append(s.cancel(-rhs/den))
    return b

def lift(b,beta,m):
    out=list(b)
    for _ in range(m):
        v=[];previous=s.Integer(0)
        for n,z in enumerate(out):
            previous=s.cancel(previous-z/(beta+n+1));v.append(previous)
        out=v;beta+=1
    return [s.cancel(z/out[0]) for z in out]

rows=[];count=0
for xi,d in [(s.Rational(1,3),3),(s.Rational(2,3),6),(s.Rational(1,4),8)]:
    a=local_coeffs(xi,2);b=local_coeffs(xi,d);c=lift(a,s.Rational(5,2),2*d-4)
    for u,v in zip(b,c):
        assert u==v;count+=1
    rows.append({'xi':str(xi),'d':d,'m':2*d-4,'normalized_coefficients':[str(v) for v in b]})
out={'exact_coefficient_assertions':count,'rows':rows,'status':'passed',
     'scope':'canonical half-branch Euler inverse; not a scalar saddle pairing computation'}
Path(__file__).with_name('euler_checks.json').write_text(json.dumps(out,indent=2)+'\n')
print('Euler lift exact coefficient checks:',count)
