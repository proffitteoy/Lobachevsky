#!/usr/bin/env python3
"""Explicit direct integer forms from a quadratic-pole recurrence.
Integrality and infinitely many nonzero forms have analytic proofs in the report.
This baseline does NOT prove decay after primitive denominator clearing.
"""
from __future__ import annotations
from fractions import Fraction as F
from pathlib import Path
import argparse,csv,json,math,time
import mpmath as mp
from shared_parameter import series
from attack_a import constants

def recurrence(N):
    ss=series(N);out=[]
    for h in ss:
        v=[]
        for n in range(N+1):v.append(h[n]+(4*v[-1] if n>=1 else 0)-(v[-2] if n>=2 else 0))
        out.append(v)
    return ss,out

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--max-order',type=int,default=150);ap.add_argument('--output',default='results');args=ap.parse_args()
    out=Path(args.output);out.mkdir(parents=True,exist_ok=True);start=time.monotonic();N=args.max_order;ss,uv=recurrence(N)
    print('coefficients finished',round(time.monotonic()-start,3),flush=True)
    rows=[];ex=[];prec=max(200,4*N)
    with mp.workdps(prec):
        S=constants(prec)
        for n in range(N+1):
            u,v=uv[0][n],uv[1][n];D=math.lcm(u.denominator,v.denominator);a=int(D*u);b=int(D*v);g=math.gcd(a,b)
            if not g:continue
            P=a//g;Q=b//g;lam=F(D,g)
            rr=mp.mpf(v.numerator)/v.denominator*S[0]-mp.mpf(u.numerator)/u.denominator*S[1]
            LL=Q*S[0]-P*S[1]
            assert mp.almosteq(LL,mp.mpf(lam.numerator)/lam.denominator*rr,rel_eps=mp.power(10,-prec//3))
            row={'n':n,'precision':prec,'log_clearing_scale':float(mp.log(mp.mpf(lam.numerator)/lam.denominator)),
                 'log_uncleared_form':float(mp.log(abs(rr))),'log_integer_form':float(mp.log(abs(LL))),
                 'log_coefficient_height':float(mp.log(max(abs(P),abs(Q),1)))}
            if n:
                for a0 in ('log_clearing_scale','log_uncleared_form','log_integer_form','log_coefficient_height'):row[a0+'_over_n']=row[a0]/n
            else:
                for a0 in ('log_clearing_scale','log_uncleared_form','log_integer_form','log_coefficient_height'):row[a0+'_over_n']=None
            rows.append(row);ex.append({'n':n,'u':str(u),'v':str(v),'P':str(P),'Q':str(Q),'scale':str(lam)})
            if n in (5,10,20,30,50,75,100,150,200,300):print(json.dumps(row),flush=True)
    with (out/'pole_recurrence.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    (out/'pole_recurrence_exact.json').write_text(json.dumps(ex,indent=2))
    (out/'pole_recurrence_summary.json').write_text(json.dumps({'max_order':N,'precision':prec,'seconds':time.monotonic()-start,'after_clearing_decay_proved':False},indent=2))
if __name__=='__main__':main()
