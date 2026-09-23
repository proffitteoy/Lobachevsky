#!/usr/bin/env python3
"""Finite exact determinant checks for the all-order unit-projection theorem."""
from __future__ import annotations
import argparse,csv,json,math
from pathlib import Path
import mpmath as mp
from attack_a import mul,norm,mpk,constants

def unit_power(k):
    base=(2,1) if k>=0 else (2,-1);k=abs(k);out=(1,0)
    while k:
        if k&1:out=mul(out,base)
        base=mul(base,base);k//=2
    assert norm(out)==1
    return out

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--output',default='results');args=ap.parse_args();out=Path(args.output)
    items=json.loads((out/'projective_exact.json').read_text());rows=[];exact=[]
    for item in items:
        n=item['n'];W=[tuple(map(int,v)) for v in item['primitive_coefficients']]
        delta=W[0][0]*W[1][1]-W[1][0]*W[0][1];assert delta!=0
        Hnum=tuple(map(int,item['H_numerator_coordinates']));Hden=int(item['H_denominator'])
        with mp.workdps(max(150,40*n)):
            H=mpk(Hnum)/Hden;Hp=mpk(Hnum,True)/Hden
            R=[mpk(w)/H for w in W];Rp=[mpk(w,True)/Hp for w in W];S=constants(mp.mp.dps)
            E=sum(abs(S[i]-R[i]) for i in range(2));C=sum(abs(r) for r in Rp);eta=2+mp.sqrt(3)
            balance=mp.sqrt(abs(Hp)*C/(abs(H)*E));k=int(mp.floor(mp.log(balance)/mp.log(eta)))
            coeff=[];values=[]
            for j in (k,k+1):
                e=unit_power(j);ps=[mul(e,w)[1] for w in W]
                P,Q=ps;coeff.append((P,Q));values.append(Q*S[0]-P*S[1])
            det=coeff[0][0]*coeff[1][1]-coeff[0][1]*coeff[1][0];assert det==-delta
            B=abs(H*Hp)*E*C;bound=2*max(abs(s) for s in S)/mp.sqrt(3)*mp.sqrt(B)
            assert max(abs(x) for x in values)<=bound*(1+mp.mpf('1e-60'))
            row={'n':n,'unit_exponent':k,'determinant_nonzero':True,
                 'log_max_form_over_n':float(mp.log(max(abs(x) for x in values))/n),
                 'log_bound_over_n':float(mp.log(bound)/n),
                 'log_primitive_budget_over_n':float(mp.log(B)/n)}
        rows.append(row);exact.append({'n':n,'delta':str(delta),'unit_exponent':k,'integer_pairs':[[str(p),str(q)] for p,q in coeff]})
    with (out/'unit_bridge.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    (out/'unit_bridge_exact.json').write_text(json.dumps(exact,indent=2))
    print(json.dumps({'orders':len(rows),'all_determinants_nonzero':True,'last':rows[-1]},indent=2))
if __name__=='__main__':main()
