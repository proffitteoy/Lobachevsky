#!/usr/bin/env python3
"""Finite norm-one interpolation attempt Q(x_i)=Q(x_i')=1."""
from __future__ import annotations
from fractions import Fraction as F
import argparse,csv,json,math,time
from pathlib import Path
import mpmath as mp
from attack_a import *
from shared_parameter import solve_integer_rows, conv
# M is the product of the two exact minimal polynomials.
M=conv([-1728,-576,1],[-5832,-28620,1],4)

def test(n):
    start=time.monotonic();m=3*n;d=m+3;L=d+n
    aa=[F(0)]+[F(1,k**3*binC(k)) for k in range(1,L+1)]
    rows=[]
    for ell in range(3):
        for k in range(d+1,L+1):
            rr=[]
            for j in range(m):
                rr.append(sum(F(c)*aa[k-j-r]*(k-j-r)**ell for r,c in enumerate(M) if k-j-r>=1))
            rr.append(-aa[k]*k**ell)
            den=math.lcm(*(v.denominator for v in rr));rr=[int(v*den) for v in rr];g=math.gcd(*rr);rows.append([v//g for v in rr])
    T=solve_integer_rows(rows);q=conv(M,T,d);q[0]+=1
    P=[]
    for ell in (0,1):
        pp=[sum(q[j]*aa[k-j]*(k-j)**ell for j in range(k)) for k in range(d+1)]
        for k in range(d+1,L+1):assert sum(q[j]*aa[k-j]*(k-j)**ell for j in range(min(k,d+1)))==0
        P.append(pp)
    # Independent verification of the third function, beyond the solved system.
    for k in range(d+1,L+1):
        assert sum(q[j]*aa[k-j]*(k-j)**2 for j in range(min(k,d+1)))==0
    qden=math.lcm(*(v.denominator for v in q));qint=[int(v*qden) for v in q]
    assert all(evalk(qint,x)==(qden,0) for x in X)
    D=math.lcm(*(v.denominator for p in P for v in p));ps=[[int(v*D) for v in p] for p in P]
    U=[sub(mul(A[i],evalk(ps[1],X[i])),mul(B[i],evalk(ps[0],X[i]))) for i in range(2)]
    g=gcdk(*U);red=[divexact(v,g) for v in U];hn=F(D*D,norm(g))
    prec=max(200,100*n)
    with mp.workdps(prec):
        S=constants(prec);R=[mpk(v)/D for v in U];Rp=[mpk(v,True)/D for v in U];err=[S[i]-R[i] for i in range(2)]
        lhn=mp.log(abs(mp.mpf(hn.numerator)/hn.denominator))
        budget=lhn+mp.log(sum(abs(x) for x in err))+mp.log(sum(abs(x) for x in Rp))
        row={'n':n,'degree_Q':d,'order_residual':L+1,'precision':prec,
             'log_P_coefficient_denominator_over_n':float(mp.log(D)/n),
             'log_Q_coefficient_denominator_over_n':float(mp.log(qden)/n),
             'log_primitive_scale_norm_over_n':float(lhn/n),
             'log_error1_over_n':float(mp.log(abs(err[0]))/n),'log_error2_over_n':float(mp.log(abs(err[1]))/n),
             'log_primitive_budget_over_n':float(budget/n),'seconds':round(time.monotonic()-start,3)}
    exact={'n':n,'Q_denominator':str(qden),'Q_numerators':[str(v) for v in qint],
           'P_denominator':str(D),'primitive_coefficients':[[str(a),str(b)] for a,b in red]}
    return row,exact

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--orders',default='1,2,3,4,5,6,8');ap.add_argument('--output',default='results');args=ap.parse_args()
    out=Path(args.output);out.mkdir(parents=True,exist_ok=True);rows=[];exs=[]
    for n in map(int,args.orders.split(',')):
        r,e=test(n);rows.append(r);exs.append(e);print(json.dumps(r),flush=True)
        with (out/'norm_anchored.csv').open('w',newline='') as f:
            w=csv.DictWriter(f,fieldnames=list(r));w.writeheader();w.writerows(rows)
        (out/'norm_anchored_exact.json').write_text(json.dumps(exs,indent=2))
if __name__=='__main__':main()
