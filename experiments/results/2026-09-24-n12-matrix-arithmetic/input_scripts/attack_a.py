#!/usr/bin/env python3
"""Exact projective ideal reduction of the repository's N=12 HP baseline.
No claim of irrationality: every assertion tested here is finite.
"""
from __future__ import annotations
import argparse, csv, json, math, sys, time
from pathlib import Path
from fractions import Fraction
import mpmath as mp

ZK = tuple[int, int]
ZERO=(0,0); ONE=(1,0)
def add(x:ZK,y:ZK)->ZK:return (x[0]+y[0],x[1]+y[1])
def sub(x:ZK,y:ZK)->ZK:return (x[0]-y[0],x[1]-y[1])
def mul(x:ZK,y:ZK)->ZK:return (x[0]*y[0]+3*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def scale(x:ZK,c:int)->ZK:return(x[0]*c,x[1]*c)
def norm(x:ZK)->int:return x[0]*x[0]-3*x[1]*x[1]
def conj(x:ZK)->ZK:return(x[0],-x[1])
def nearest(a:int,b:int)->int:
    if b<0:a,b=-a,-b
    return (2*a+b)//(2*b)
def divrem(x:ZK,y:ZK)->tuple[ZK,ZK]:
    d=norm(y)
    if not d:raise ZeroDivisionError
    v=mul(x,conj(y))
    q=(nearest(v[0],d),nearest(v[1],d))
    r=sub(x,mul(q,y))
    assert abs(norm(r))*4<=3*abs(d)
    return q,r
def gcdk(x:ZK,y:ZK)->ZK:
    while y!=ZERO:
        _,r=divrem(x,y);x,y=y,r
    return x
def divexact(x:ZK,y:ZK)->ZK:
    d=norm(y);v=mul(x,conj(y))
    assert v[0]%d==0 and v[1]%d==0
    return(v[0]//d,v[1]//d)
def evalk(coeff:list[int],x:ZK)->ZK:
    v=ZERO
    for c in reversed(coeff):v=add(mul(v,x),(c,0))
    return v
def binC(k:int)->int:return math.comb(2*k,k)**2*math.comb(3*k,k)
def hp(n:int):
    d=3*n
    qdesc=[(-1)**j*math.comb(d,j)*binC(n+j)*math.comb(n+j,j)**3 for j in range(d+1)]
    content=math.gcd(*qdesc)
    q=[v//content for v in reversed(qdesc)]
    hs=[1]+[k**3*binC(k) for k in range(1,d+1)]
    D=math.lcm(*hs)
    p0=[0]*(d+1);p1=[0]*(d+1)
    for k in range(1,d+1):
        v=D//hs[k]
        for j in range(d+1-k):
            w=q[j]*v;p0[j+k]+=w;p1[j+k]+=k*w
    common=math.gcd(D,math.gcd(*p0),math.gcd(*p1))
    D//=common;p0=[v//common for v in p0];p1=[v//common for v in p1]
    return q,p0,p1,D
X=[(288,-168),(14310,-8262)]
A=[(7,3),(81,51)];B=[(2,1),(27,16)]
def mpk(x:ZK,conjugate=False):
    a,b=x
    if conjugate:b=-b
    if a*b<0:
        return mp.mpf(a*a-3*b*b)/(mp.mpf(a)-mp.mpf(b)*mp.sqrt(3))
    return mp.mpf(a)+mp.mpf(b)*mp.sqrt(3)
def constants(dps):
    with mp.workdps(dps+30):
        out=[]
        for i in range(2):
            x,a,b=map(mpk,(X[i],A[i],B[i]))
            tk=x/12;total=mp.mpf(0);k=1
            while True:
                term=(a*k-b)*tk;total+=term
                if abs(term)<mp.power(10,-dps-15):break
                tk*=x*k**3/(6*(2*k+1)*(3*k+1)*(3*k+2));k+=1
            out.append(+total)
        return out

def run(n:int,prec:int):
    start=time.monotonic();q,p0,p1,D=hp(n)
    qs=[evalk(q,x) for x in X]
    Us=[sub(mul(A[i],evalk(p1,X[i])),mul(B[i],evalk(p0,X[i]))) for i in range(2)]
    V=[mul(Us[0],qs[1]),mul(Us[1],qs[0])]
    icontent=math.gcd(*V[0],*V[1])
    evaluated_common_factor=math.gcd(D,icontent)
    evaluated_cross_denominator=D//evaluated_common_factor
    g=gcdk(*V);red=[divexact(v,g) for v in V]
    assert abs(norm(gcdk(*red)))==1
    # The common scale H = D*q1*q2/g is algebraic, its norm is rational.
    HN=Fraction(D*D*norm(qs[0])*norm(qs[1]),norm(g))
    with mp.workdps(prec):
        vals=constants(prec)
        R=[mpk(Us[i])/(D*mpk(qs[i])) for i in range(2)]
        Rp=[mpk(Us[i],True)/(D*mpk(qs[i],True)) for i in range(2)]
        errs=[vals[i]-R[i] for i in range(2)]
        lhn=mp.log(abs(mp.mpf(HN.numerator)/HN.denominator))
        lerror=mp.log(sum(abs(e) for e in errs));lrp=mp.log(sum(abs(r) for r in Rp))
        old=2*mp.log(D)+sum(mp.log(abs(norm(v))) for v in qs)+lerror+lrp
        gain=mp.log(abs(norm(g)))
        row={'n':n,'precision':prec,'log_D_over_n':float(mp.log(D)/n),
             'log_e1_over_n':float(mp.log(abs(errs[0]))/n),'log_e2_over_n':float(mp.log(abs(errs[1]))/n),
             'log_unreduced_budget_over_n':float(old/n),
             'log_repo_style_cross_budget_over_n':float((old-2*mp.log(evaluated_common_factor))/n),
             'log_evaluated_cross_denominator_over_n':float(mp.log(evaluated_cross_denominator)/n),
             'log_integer_content_gain_over_n':float(2*mp.log(icontent)/n),
             'log_ideal_gain_over_n':float(gain/n),
             'log_primitive_scale_norm_over_n':float(lhn/n),
             'log_primitive_budget_over_n':float((lhn+lerror+lrp)/n),
             'seconds':round(time.monotonic()-start,3)}
    exact={'n':n,'D':str(D),'norm_gcd':str(norm(g)),'integer_content':str(icontent),
           'norm_H_numerator':str(HN.numerator),'norm_H_denominator':str(HN.denominator),
           'primitive_coefficients':[[str(a),str(b)] for a,b in red],
           'q_evaluations':[[str(a),str(b)] for a,b in qs],
           'gcd_coordinates':[str(g[0]),str(g[1])],
           'H_numerator_coordinates':[str(v) for v in mul(scale(mul(qs[0],qs[1]),D),conj(g))],
           'H_denominator':str(norm(g))}
    return row,exact

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--orders',default='1,2,3,5,10,15,20,30,40,50');ap.add_argument('--output',default='results');args=ap.parse_args()
    out=Path(args.output);out.mkdir(parents=True,exist_ok=True);rows=[];exacts=[]
    for n in map(int,args.orders.split(',')):
        row,ex=run(n,max(150,40*n));rows.append(row);exacts.append(ex);print(json.dumps(row),flush=True)
        with (out/'projective_reduction.csv').open('w',newline='') as f:
            w=csv.DictWriter(f,fieldnames=list(row));w.writeheader();w.writerows(rows)
        (out/'projective_exact.json').write_text(json.dumps(exacts,indent=2))
if __name__=='__main__':main()
