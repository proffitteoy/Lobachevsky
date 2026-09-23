#!/usr/bin/env python3
"""Independent exact checks and rational-interval certificates for selected forms.
No transcendental floating-point estimate is used in the interval certificates.
"""
from __future__ import annotations
from fractions import Fraction as F
from pathlib import Path
import argparse,json,math,sys,time
import mpmath as mp
from attack_a import (X,A,B,mul,evalk,hp,binC,constants,run,norm)
from shared_parameter import series
from unit_bridge import unit_power


def addk(a,b):return (a[0]+b[0],a[1]+b[1])
def scalek(a,c):return (a[0]*c,a[1]*c)
def partial_pair(i,m):
    term=scalek(X[i],F(1,12));total=(F(0),F(0))
    for k in range(1,m+2):
        weight=(A[i][0]*k-B[i][0],A[i][1]*k-B[i][1])
        total=addk(total,mul(weight,term))
        if k==m:previous=total
        term=scalek(mul(term,X[i]),F(k**3,6*(2*k+1)*(3*k+1)*(3*k+2)))
    return previous,total

def eval_interval(z,lo,hi):
    a,b=z
    return (a+b*lo,a+b*hi) if b>=0 else (a+b*hi,a+b*lo)
def scale_interval(c,I):
    return (c*I[0],c*I[1]) if c>=0 else (c*I[1],c*I[0])
def form_interval(P,Q,S):
    a=scale_interval(Q,S[0]);b=scale_interval(-P,S[1]);return(a[0]+b[0],a[1]+b[1])
def abs_lower(I):
    return I[0] if I[0]>0 else (-I[1] if I[1]<0 else F(0))
def abs_upper(I):return max(abs(x) for x in I)

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--output',default='results');args=ap.parse_args();p=Path(args.output)
    start=time.monotonic();checks={}
    tau=(2,-1)
    assert evalk([0,-12,0,12],tau)==X[0]
    assert evalk([0,0,0,-27,54,27],tau)==X[1]
    assert evalk([1,-4,1],tau)==(0,0)
    checks['exact_parameter_identities']=True
    R=F(27,25)
    assert 12*R*(1+R*R)<108
    assert R**6*(1+R*R)**2<8
    def poly(t):return t**5+2*t**4-t**3-4
    assert poly(F(115,100))<0<poly(F(116,100))
    assert 12*(F(116,100)**3-F(116,100))<108
    assert 81+F(51,2)*(1/F(116,100)-F(116,100))>0
    checks['rational_analytic_radius_and_real_singularity_checks']=True
    items=json.loads((p/'pole_recurrence_exact.json').read_text());maxn=max(x['n'] for x in items)
    ss=series(maxn);old=[[F(0),F(0)],[F(0),F(0)]]
    for item in items:
        n=item['n'];u,v=F(item['u']),F(item['v'])
        for j,val in enumerate((u,v)):
            assert val==ss[j][n]+4*old[j][1]-old[j][0]
            old[j]=[old[j][1],val]
        P,Q=int(item['P']),int(item['Q']);lam=F(item['scale'])
        assert P==lam*u and Q==lam*v and math.gcd(P,Q)==1
    checks['recurrence_and_primitive_integrality_orders']=list(range(maxn+1))
    units=json.loads((p/'unit_bridge_exact.json').read_text());hpdata=json.loads((p/'projective_exact.json').read_text())
    for data,u in zip(hpdata,units):
        assert data['n']==u['n'];W=[tuple(map(int,x)) for x in data['primitive_coefficients']]
        pairs=[tuple(map(int,x)) for x in u['integer_pairs']];delta=int(u['delta'])
        assert delta==W[0][0]*W[1][1]-W[0][1]*W[1][0]!=0
        assert pairs[0][0]*pairs[1][1]-pairs[1][0]*pairs[0][1]==-delta
        for offset in (0,1):
            e=unit_power(u['unit_exponent']+offset)
            assert pairs[offset]==tuple(mul(e,w)[1] for w in W)
        hn=tuple(map(int,data['H_numerator_coordinates']));hd=int(data['H_denominator'])
        assert F(norm(hn),hd*hd)==F(int(data['norm_H_numerator']),int(data['norm_H_denominator']))
    checks['unit_identity_and_nonzero_determinant_orders']=[x['n'] for x in units]
    # Independent finite check of all three HP vanishing intervals.
    for n in range(1,11):
        q,_,_,_=hp(n);d=3*n
        for ell in range(3):
            for k in range(d+1,4*n+1):
                val=sum(F(q[j]*(k-j)**ell,(k-j)**3*binC(k-j)) for j in range(d+1))
                assert val==0
    checks['independent_three_function_hp_vanishing_orders']=list(range(1,11))
    # Exact sqrt(3) bracket; alternating-series adjacent sums give certified S bounds.
    digits=2048;D=10**digits;t=math.isqrt(3*D*D);lo,hi=F(t,D),F(t+1,D)
    assert lo*lo<3<hi*hi
    S=[]
    for i,m in enumerate((600,350)):
        pair=partial_pair(i,m);ints=[eval_interval(z,lo,hi) for z in pair]
        S.append((min(v[0] for v in ints),max(v[1] for v in ints)))
        assert S[-1][0]<S[-1][1]<0
    cert=[]
    unit50=next(u for u in units if u['n']==50)
    for j,pair in enumerate(unit50['integer_pairs']):
        P,Q=map(int,pair);I=form_interval(P,Q,S)
        assert abs_lower(I)>0
        cert.append({'family':'unit_projection','n':50,'pair_offset':j,
                     'sign':1 if I[0]>0 else -1,
                     'abs_strictly_above_10_power':874 if abs_lower(I)>10**874 else 873,
                     'abs_strictly_below_10_power':876})
        assert abs_lower(I)>10**cert[-1]['abs_strictly_above_10_power']
        assert abs_upper(I)<10**876
    item=items[-1];I=form_interval(int(item['P']),int(item['Q']),S)
    assert abs_lower(I)>10**405 and abs_upper(I)<10**406
    cert.append({'family':'quadratic_pole','n':150,'sign':1 if I[0]>0 else -1,
                 'abs_strictly_above_10_power':405,'abs_strictly_below_10_power':406})
    checks['rational_interval_certificates']={'sqrt3_decimal_bracket_digits':digits,
         'adjacent_partial_sum_orders':[600,350],'certificates':cert,
         'endpoints_saved':False,'endpoints_recomputed_by_this_script':True}
    # High-precision cross-check of the displayed, otherwise non-certified budget.
    r,_=run(50,4000)
    assert abs(r['log_primitive_budget_over_n']-80.538889976317)<1e-11
    checks['budget_order50_precision_crosscheck']={'decimal_digits':4000,
       'log_primitive_budget_over_n':r['log_primitive_budget_over_n'],
       'is_interval_certificate':False}
    checks['elapsed_seconds']=round(time.monotonic()-start,3)
    checks['ratio_irrationality_proved']=False
    (p/'validation_summary.json').write_text(json.dumps(checks,indent=2))
    print(json.dumps({k:v for k,v in checks.items() if not k.endswith('_orders')},indent=2))
if __name__=='__main__':main()
