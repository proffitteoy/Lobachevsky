#!/usr/bin/env python3
"""Exact rational one-auxiliary Type-I lifts and independent certificates.

The target pairs are finite rational-interval continued-fraction candidates.
The separate mathematical theorem proves the WEAK all-order criterion only:
nonzero target vector and a vanishing analytic bound do not ensure a nonzero
real linear form. No irrationality claim is made.
"""
from __future__ import annotations
from fractions import Fraction as F
from pathlib import Path
import json, math, sys, time
from certify_restored import (target_intervals, h_coefficients, root_interval,
                              sup_bounds, scaled_interval, mod_mu, enc)
if hasattr(sys,'set_int_max_str_digits'): sys.set_int_max_str_digits(0)
ROOT=Path(__file__).resolve().parent.parent

def convergents(x: F, limit: int):
    n,d=x.numerator,x.denominator
    p0,p1,q0,q1=0,1,1,0
    out=[]
    while d:
        a,r=divmod(n,d)
        p2,q2=a*p1+p0,a*q1+q0
        if q2>limit: break
        out.append((p2,q2))
        p0,p1,q0,q1=p1,p2,q1,q2
        n,d=d,r
    return out

def floor_tau_inverse_power(n: int)->int:
    # (2+sqrt(3))^n+(2-sqrt(3))^n is an integer s_n.
    if n==0: return 1
    s0,s1=2,4
    for _ in range(1,n): s0,s1=s1,4*s1-s0
    return s1-1

def sci_upper(x:F,digits=14)->str:
    if x<=0: raise ValueError('positive bound required')
    e=len(str(x.numerator))-len(str(x.denominator))
    while x<F(10)**e:e-=1
    while x>=F(10)**(e+1):e+=1
    v=x*F(10)**(digits-1-e)
    z=(v.numerator+v.denominator-1)//v.denominator
    if z>=10**digits:z//=10;e+=1
    s=str(z).zfill(digits)
    return s[0]+'.'+s[1:]+'e'+str(e)

def build(m:int,a:int,b:int,hs,Ss):
    if math.gcd(a,b)!=1: raise ValueError('primitive target required')
    h=[a*x+b*y for x,y in zip(*hs)]
    c=[]
    for k,x in enumerate(h):c.append(x+(4*c[-1] if k>=1 else 0)-(c[-2] if k>=2 else 0))
    g=math.lcm(*(x.denominator for x in c))
    U=[-int(g*x) for x in c]
    d=m+1
    ps=[[0]*(d+1) for _ in range(3)]
    for k,x in enumerate(U):
        ps[0][k]+=x;ps[0][k+1]-=4*x;ps[0][k+2]+=x
    ps[1][0]=g*a;ps[2][0]=g*b
    assert [mod_mu(p) for p in ps]==[(0,0),(g*a,0),(g*b,0)]
    for k in range(m): assert F(ps[0][k])+g*h[k]==0
    rt2=root_interval(2,40);rt3=root_interval(3,40)
    H=sup_bounds(F(1),rt2)
    MW=sum(abs(x) for x in ps[0])+H[0]*g*abs(a)+H[1]*g*abs(b)
    bound=MW/g*(2-rt3[0])**m
    la,ua=scaled_interval(a,Ss[0]);lb,ub=scaled_interval(b,Ss[1]);lo,hi=la+lb,ua+ub
    assert lo<hi and (lo>0 or hi<0)
    assert max(abs(lo),abs(hi))<bound
    return dict(m=m,d=d,a=str(a),b=str(b),g=str(g),U0=list(map(str,U)),
        U1_zero=True,U2_zero=True,radius='1',projection_verified=True,
        vanishing_order_verified=m,strictly_nonzero_finite=True,
        bound_upper=enc(bound),bound_display_upper=sci_upper(bound),
        form_lower=enc(lo),form_upper=enc(hi),
        abs_form_display_upper=sci_upper(max(abs(lo),abs(hi))),
        target_height=str(max(abs(a),abs(b))),g_digits=len(str(g)))

def main():
    start=time.monotonic()
    Ss=target_intervals()
    alpha=(Ss[0][1]/Ss[1][0],Ss[0][0]/Ss[1][1])
    assert 1<alpha[0]<alpha[1]<2
    center=(alpha[0]+alpha[1])/2
    report=dict(source='N12 one-auxiliary rational Taylor lift, 2026-09-24',
        arithmetic='Python integer and Fraction only for all assertions',
        N12_irrationality_proved=False,weak_all_order_theorem_in_companion_note=True,cases=[])
    for m in [16,32,64,96,128]:
        Q=floor_tau_inverse_power(m//2)
        cf=convergents(center,Q)
        assert len(cf)>=2
        hs=h_coefficients(m)
        cs=[build(m,q,-p,hs,Ss) for p,q in cf[-2:]]
        det=int(cs[0]['a'])*int(cs[1]['b'])-int(cs[1]['a'])*int(cs[0]['b'])
        assert abs(det)==1
        for c in cs:
            # Every selected fraction is provably a convergent of the actual
            # ratio: both ends of its isolating interval share that prefix.
            p,q=-int(c['b']),int(c['a'])
            assert (p,q) in convergents(alpha[0],Q)
            assert (p,q) in convergents(alpha[1],Q)
        report['cases'].append(dict(m=m,d=m+1,Q=str(Q),determinant=det,candidates=cs))
        print(json.dumps({'d':m+1,'m':m,'Q':str(Q),'det':det,
             'candidates':[{k:c[k] for k in ['a','b','bound_display_upper','abs_form_display_upper','g_digits']} for c in cs]}),flush=True)
        (ROOT/'results/projected_typei_certificates.json').write_text(json.dumps(report,indent=2)+'\n')
    report['seconds']=time.monotonic()-start
    (ROOT/'results/projected_typei_certificates.json').write_text(json.dumps(report,indent=2)+'\n')
    print('seconds',report['seconds'],flush=True)
if __name__=='__main__':main()
