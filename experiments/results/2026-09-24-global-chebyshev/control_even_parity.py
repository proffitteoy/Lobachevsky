#!/usr/bin/env python3
"""A control INSIDE the filtered Li_2 class, NOT a Milnor-B counterexample.
For N=12, even Li_2 parts have values (13,-11)*pi^2/72.
All-degree normality and bounded conjugate matrices still hold.
"""
from fractions import Fraction as F
from pathlib import Path
import json,math,sys
import sympy as sp
import mpmath as mp
import general_filter as gf
sys.set_int_max_str_digits(0)
HERE=Path(__file__).resolve().parent

def construct(d):
    M=12;h=6;r=2;f=gf.field_with_precision(M,int(1.2*d)+120)
    R,A,D=gf.chebyshev_filter(d);L=h*d+r
    cum=[];z=0
    for a in A:z+=a;cum.append(z)
    residues=[F(0)]*M
    for k in range(1,L+1):residues[k%M]+=F(cum[min(d,(L-k)//h)],D*k*k)
    coeff=[gf.coeff_asc(v,r) for v in f.v[:M]]
    B=[[sum((residues[k]*coeff[(a*k)%M][j] for k in range(M)),F(0)) for j in range(r)] for a in [1,5]]
    J=[sum((F(c,(6*k+v)**2) for k,c in enumerate(R)),F(0)) for v in [1,2,3]]
    assert all(x>0 for x in J)
    S=[[f.v[(a*v)%12] for a in [1,5]] for v in [1,2]]
    _,det,_=gf.solve_exact(S,[[f.one,f.zero],[f.zero,f.one]],f)
    assert det==f.rational(2)*f.T
    model={'N':12,'M':12,'r':2,'d':d,'kernel':'even-parity control, not original target',
           'beta_power_basis_ascending':[[str(x) for x in row] for row in B],
           'root_interval':[str(x) for x in f.root],
           'beta_intervals':[[str(x) for x in gf.interval_eval_asc(row,f.root)] for row in B],
           'deltas':[str(4*J[-1]/D)]*2,
           'exact_target':'(13,-11)*pi^2/72','fixed_integer_relation':[11,13],
           'exact_lattice_criterion_lower_bound':'pi^2/72, for EVERY full-rank integer Q',
           'all_degree_normality_factorization':'diag(J(1),J(2))*[[sqrt(3),-sqrt(3)],[1,1]]'}
    Q=[[11,13],[6,7]]
    rec=gf.score(Q,model)
    assert int(rec['excluded_relation_height'])<=12
    mp.mp.dps=int(d*.8)+80
    root=mp.sqrt(3)
    actual=[13*mp.pi**2/72,-11*mp.pi**2/72]
    approx=[]
    for row in B:approx.append(sum(mp.mpf(c.numerator)/c.denominator*root**j for j,c in enumerate(row)))
    delta=mp.mpf((4*J[-1]/D).numerator)/(4*J[-1]/D).denominator
    assert max(abs(x-y) for x,y in zip(actual,approx))<delta
    model['certificate']=rec
    model['diagnostic_Xi_over_pi2_over_72']=str(mp.mpf(F(rec['Xi_upper']).numerator)/F(rec['Xi_upper']).denominator/(mp.pi**2/72))
    return model

def main():
    rows=[construct(d) for d in [1,3,7,15,31,63,127]]
    (HERE/'CONTROL_EVEN_PARITY.json').write_text(json.dumps(rows,indent=2))
    for row in rows:print(row['d'],row['certificate']['Xi_display'],row['certificate']['excluded_relation_height'])
if __name__=='__main__':main()
