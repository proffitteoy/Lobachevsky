#!/usr/bin/env python3
"""Exact checks for the local-transfer and primitive-projection propositions."""
from pathlib import Path
from fractions import Fraction as F
from math import gcd
import json, sys
import graft_experiments as g

def nu(x):
    vals=[]
    if x[0]:vals.append(2*g.vp(x[0]))
    if x[1]:vals.append(2*g.vp(x[1])+1)
    return min(vals) if vals else None

def main():
    sys.set_int_max_str_digits(0)
    out=Path(__file__).resolve().parents[1]/'results'
    rows=json.loads((out/'structured_families.json').read_text())
    pairs=[(a,b) for a in range(-12,13) for b in range(-12,13) if gcd(a,b)==1]
    log=[];count=0
    for row in rows:
        rs=[tuple(F(x) for x in r) for r in row['exact_R']]
        H=tuple(F(x) for x in row['H']);observed=set();scaled=set()
        assert g.local_tag(*rs)['passes_C_tag']
        assert nu(H)==-1 and g.vp(F(row['norm_H']))==-1
        for a,b in pairs:
            cross=g.sub(g.smul(rs[0],b),g.smul(rs[1],a))
            v=nu(cross);v2=nu(g.mul(H,cross))
            assert v in (1,3,5,6) and v2 in (0,2,4,5)
            observed.add(v);scaled.add(v2);count+=1
        log.append({'family':row['family'],'n1':row['n1'],'n2':row['n2'],
                    'primitive_pairs_checked':len(pairs),'cross_nu_values':sorted(observed),
                    'primitive_integral_cross_nu_values':sorted(scaled)})
    fake=[]
    for j in range(6):
        n=3**j;u=g.powk(g.k(2,-1),6*n)
        assert nu(g.sub(u,g.ONE))==3+2*j
        fake.append({'j':j,'n':n,'nu_tau_6n_minus_1':3+2*j})
    (out/'local_bridge_checks.json').write_text(json.dumps({'families':log,
         'exact_cross_forms_checked':count,'countermodel_ray_checks':fake},indent=2))
    print(f'{count} exact primitive cross-form valuations checked in 17 families.')
    print('All have nu in {1,3,5,6}; after primitive ideal scaling: {0,2,4,5}.')
    print('Six 3-power ray checks of the countermodel completed.')
if __name__=='__main__':main()
