#!/usr/bin/env python3
"""Exact rational interval certificates for saved, primitive, unit-projected forms.
The intervals certify only the finite saved candidates; no asymptotic conclusion.
"""
from pathlib import Path
from fractions import Fraction as F
from math import isqrt, gcd
import json, sys
import graft_experiments as g

def add(I,J):return I[0]+J[0],I[1]+J[1]
def smul(I,a):
    u,v=I[0]*a,I[1]*a
    return (u,v) if u<=v else (v,u)
def evaluate(x,s):return add((F(x[0]),F(x[0])),smul(s,F(x[1])))
def abs_interval(I):
    a,b=I
    return (min(abs(a),abs(b)) if a*b>0 else F(0),max(abs(a),abs(b)))
def interval_json(I):return list(map(str,I))

def certify(row,scan):
    n=max(row['n1'],row['n2'])
    M=2*n+40 # even; the odd partial sum is the lower bound.
    if row['family']=='scalar_pade_derivative':M=4*n+40
    targets=[tuple(map(int,r['primitive_target'])) for r in scan['best_two']]
    digits=5*M+max(len(str(abs(v))) for t in targets for v in t)+120
    D=10**digits;u=isqrt(3*D*D);s=(F(u,D),F(u+1,D))
    assert s[0]**2<3<s[1]**2
    SI=[]
    for i in range(2):
        lo=evaluate(g.taylor(i,M+1),s)[0]
        hi=evaluate(g.taylor(i,M),s)[1]
        assert lo<hi<0
        SI.append((lo,hi))
    forms=[add(smul(SI[0],a),smul(SI[1],b)) for a,b in targets]
    assert all(abs_interval(I)[0]>1 for I in forms)
    det=targets[0][0]*targets[1][1]-targets[0][1]*targets[1][0]
    assert det and all(gcd(*t)==1 for t in targets)
    # A certified interval for the scalar norm budget, using exact algebraic R,H.
    rs=[tuple(F(x) for x in r) for r in row['exact_R']]
    eps=(F(0),F(0));cp=(F(0),F(0))
    for i,r in enumerate(rs):
        eps=add(eps,abs_interval(add(SI[i],smul(evaluate(r,s),-1))))
        cp=add(cp,abs_interval(evaluate(g.conj(r),s)))
    H=tuple(F(x) for x in row['H']);normH=abs(g.norm(H))
    budget=(normH*eps[0]*cp[0],normH*eps[1]*cp[1])
    assert budget[0]>1
    return {'family':row['family'],'n1':row['n1'],'n2':row['n2'],
            'partial_sum_even_order':M,'sqrt3_enclosure_decimal_digits':digits,
            'exact_integer_determinant':str(det),'both_primitive_forms_abs_gt_1':True,
            'norm_budget_gt_1':True,'S_intervals':[interval_json(I) for I in SI],
            'form_intervals':[interval_json(I) for I in forms],
            'norm_budget_interval':interval_json(budget)}

def main():
    sys.set_int_max_str_digits(0)
    out=Path(__file__).resolve().parents[1]/'results'
    rows=json.loads((out/'structured_families.json').read_text())
    scans=json.loads((out/'primitive_projection_scan.json').read_text())
    assert len(rows)==len(scans)==17
    res=[]
    for row,sc in zip(rows,scans):
        r=certify(row,sc);res.append(r)
        print(r['family'],r['n1'],r['n2'],'exact intervals: both |L|>1, norm budget>1',flush=True)
        (out/'exact_finite_certificates.json').write_text(json.dumps(res,indent=2))
    print('17 pairs / 34 primitive forms certified with exact rational intervals.',flush=True)
if __name__=='__main__':main()
