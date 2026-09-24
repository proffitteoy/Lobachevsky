#!/usr/bin/env python3
"""A new common-parameter, common-denominator HP prototype; finite tests only."""
from __future__ import annotations
from fractions import Fraction as F
from pathlib import Path
import argparse,csv,json,math,time
import mpmath as mp
from attack_a import (ZERO,add,sub,mul,scale,norm,conj,gcdk,divexact,evalk,binC,mpk,constants)
T=(2,-1)

def conv(a,b,N):
    c=[0]*(N+1)
    for i,x in enumerate(a):
        if not x:continue
        for j,y in enumerate(b[:N+1-i]):
            if y:c[i+j]+=x*y
    return c

def series(N):
    out=[];L=N+1
    for which,x in enumerate([[0,-12,0,12],[0,0,0,-27,54,27]]):
        y0=[F(0)]*(L+1);y1=[F(0)]*(L+1);power=[1]+[0]*L
        for k in range(1,L+1):
            power=conv(power,x,L)
            if not any(power):break
            den=k**3*binC(k)
            for j,z in enumerate(power):
                if z:y0[j]+=F(z,den);y1[j]+=F(k*z,den)
        ca,da,cb,db=(7,F(3,2),2,F(1,2)) if which==0 else (81,F(51,2),27,F(8))
        h=[]
        for j in range(N+1):
            val=ca*y1[j]-cb*y0[j]+da*y1[j+1]-db*y0[j+1]
            if j>0:val-=da*y1[j-1]-db*y0[j-1]
            h.append(val)
        out.append(h)
    return out

def solve_integer_rows(rows):
    # Integer Bareiss elimination of M q=b; rows carry their last column b.
    m=len(rows);a=[r[:] for r in rows];prev=1
    for k in range(m-1):
        if a[k][k]==0:
            r=next((i for i in range(k+1,m) if a[i][k]),None)
            if r is None:raise ValueError('singular coefficient matrix')
            a[k],a[r]=a[r],a[k]
        p=a[k][k]
        for i in range(k+1,m):
            for j in range(k+1,m+1):
                z=p*a[i][j]-a[i][k]*a[k][j]
                assert z%prev==0
                a[i][j]=z//prev
            a[i][k]=0
        prev=p
    if a[-1][-2]==0:raise ValueError('singular coefficient matrix')
    q=[F(0)]*m
    for i in range(m-1,-1,-1):q[i]=(F(a[i][-1])-sum(a[i][j]*q[j] for j in range(i+1,m)))/a[i][i]
    return q

def pade(n,ss):
    d=2*n;rows=[]
    for s in ss:
        for k in range(d+1,3*n+1):
            row=[s[k-j] for j in range(1,d+1)]+[-s[k]]
            l=math.lcm(*(v.denominator for v in row));row=[int(v*l) for v in row]
            g=math.gcd(*row);rows.append([v//g for v in row])
    qr=[F(1)]+solve_integer_rows(rows)
    L=math.lcm(*(v.denominator for v in qr));q=[int(v*L) for v in qr];g=math.gcd(*q);q=[v//g for v in q]
    pr=[]
    for s in ss:
        pp=[sum(q[j]*s[k-j] for j in range(min(k,d)+1)) for k in range(d+1)]
        for k in range(d+1,3*n+1):assert sum(q[j]*s[k-j] for j in range(d+1))==0
        pr.append(pp)
    D=math.lcm(*(v.denominator for p in pr for v in p));ps=[[int(v*D) for v in p] for p in pr]
    return q,ps,D

def test(n):
    start=time.monotonic();ss=series(3*n);q,ps,D=pade(n,ss);qq=evalk(q,T);U=[evalk(p,T) for p in ps]
    assert qq!=ZERO
    g=gcdk(*U);red=[divexact(u,g) for u in U];hn=F(D*D*norm(qq),norm(g))
    prec=max(150,45*n)
    with mp.workdps(prec):
        S=constants(prec);R=[mpk(u)/(D*mpk(qq)) for u in U];Rp=[mpk(u,True)/(D*mpk(qq,True)) for u in U]
        err=[S[i]-R[i] for i in range(2)]
        loghn=mp.log(abs(mp.mpf(hn.numerator)/hn.denominator))
        budget=loghn+mp.log(sum(abs(x) for x in err))+mp.log(sum(abs(x) for x in Rp))
        row={'n':n,'degree_Q':2*n,'order_residual':3*n+1,'precision':prec,
             'log_D_over_n':float(mp.log(D)/n),'log_norm_Q_over_n':float(mp.log(abs(norm(qq)))/n),
             'log_norm_gcd_over_n':float(mp.log(abs(norm(g)))/n),
             'log_primitive_scale_norm_over_n':float(loghn/n),
             'log_error1_over_n':float(mp.log(abs(err[0]))/n),'log_error2_over_n':float(mp.log(abs(err[1]))/n),
             'log_primitive_budget_over_n':float(budget/n),'seconds':round(time.monotonic()-start,3)}
    exact={'n':n,'Q':[str(v) for v in q],'D':str(D),'P_numerators':[[str(v) for v in p] for p in ps],
           'norm_H_num':str(hn.numerator),'norm_H_den':str(hn.denominator),
           'primitive_coefficients':[[str(a),str(b)] for a,b in red]}
    return row,exact

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--orders',default='1,2,3,4,5,6,8,10');ap.add_argument('--output',default='results');args=ap.parse_args()
    out=Path(args.output);out.mkdir(parents=True,exist_ok=True);rows=[];exs=[]
    for n in map(int,args.orders.split(',')):
        r,e=test(n);rows.append(r);exs.append(e);print(json.dumps(r),flush=True)
        with (out/'shared_parameter.csv').open('w',newline='') as f:
            w=csv.DictWriter(f,fieldnames=list(r));w.writeheader();w.writerows(rows)
        (out/'shared_parameter_exact.json').write_text(json.dumps(exs,indent=2))
    (out/'shared_parameter_first_coefficients.json').write_text(json.dumps([[str(x) for x in v] for v in series(15)],indent=2))
if __name__=='__main__':main()
