#!/usr/bin/env python3
"""Heuristic LLL selection, followed by exact rational endpoint error certificates.
The LLL input approximates a real coefficient map; the output bounds do not.
No all-order lattice estimate or optimality claim is made.
"""
from __future__ import annotations
from pathlib import Path
from fractions import Fraction as F
import itertools, json, math
import sympy as sp
from global_cyclotomic import RealCyclotomic, construct, coeff_intervals, beta_tail, bound_from_intervals

BASE=Path(__file__).resolve().parent

def certify(field,model,rows):
    Q=sp.Matrix(rows); r=field.r
    assert Q.shape==(r,r) and Q.det()!=0
    iv,w=coeff_intervals(field,model,field.root)
    tail=beta_tail(model['M']-model['n'],model['m'])
    bs=[bound_from_intervals(q,iv,w,tail) for q in rows]
    C=1 if r==2 else max(abs(int(Q.extract(ii,jj).det())) for ii in itertools.combinations(range(r),r-2) for jj in itertools.combinations(range(r),r-2))
    delta=math.gcd(*(abs(int(Q.extract(ii,jj).det())) for ii in itertools.combinations(range(r),r-1) for jj in itertools.combinations(range(r),r-1)))
    eps=max(bs); score=C*eps/delta
    return {'rows':[[int(x) for x in row] for row in rows],'H':max(abs(int(x)) for x in Q),'det_Q':str(Q.det()),
            'epsilon_upper_rational':str(eps),'epsilon_upper_diagnostic':float(eps),
            'C_r_minus_2':C,'Delta_r_minus_1':delta,'score_rational':str(score),'score_diagnostic':float(score),
            'row_bounds_rational':[str(x) for x in bs]},score

def main():
    report=[]
    for N in [5,8,12,15,16]:
        field=RealCyclotomic(N); r=field.r
        for n,m in [(3,1),(4,1),(6,2),(8,2)]:
            model=construct(field,n,m); iv,w=coeff_intervals(field,model,field.root)
            # Approximation only for row selection. Coefficients are quantized by rational arithmetic.
            mids=[[(lo+hi)/2*weight for lo,hi in row] for row,weight in zip(iv,w)]
            scale=10**24
            right=[[round(scale*row[i]) for row in mids] for i in range(r)]
            old=json.loads((BASE/'results'/f'N{N}_n{n}_m{m}.json').read_text())
            best,bestscore=certify(field,model,old['certificate']['rows']); strategy='box_8_baseline'
            trials=[]
            for exponent in [-12,-8,-4,0,4,8,12]:
                penalty=10**(24+exponent)
                B=sp.Matrix([[penalty*(i==j) for j in range(r)]+right[i] for i in range(r)])
                try:
                    reduced,U=B.lll_transform(delta=sp.Rational(3,4))
                except Exception as exc:
                    trials.append({'penalty_exponent':exponent,'error':str(exc)}); continue
                assert U*B==reduced and abs(U.det())==1
                cert,score=certify(field,model,U.tolist())
                trials.append({'penalty_exponent':exponent,'H':cert['H'],'score_diagnostic':cert['score_diagnostic']})
                if score<bestscore: best,bestscore,strategy=cert,score,f'LLL_penalty_10^{exponent}'
            item={'N':N,'n':n,'m':m,'r':r,'chosen_strategy':strategy,'certificate':best,'selection_trials':trials,
                  'status':'finite exact output bound; heuristic lattice selection; no limiting assertion'}
            report.append(item)
            print(json.dumps({'N':N,'n':n,'m':m,'strategy':strategy,'H':best['H'],'score':best['score_diagnostic']},ensure_ascii=False),flush=True)
    (BASE/'LLL_CERTIFICATES.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')

if __name__=='__main__':main()
