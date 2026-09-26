from __future__ import annotations
from fractions import Fraction as Q
from math import gcd,lcm,log,comb
from pathlib import Path
import json,time,hashlib,sys
import sympy as sp
import mpmath as mp
from denominator_rates import (moment_pair,coefficient_sequence,rates,derivative_rate_closed,
                               prefix_rates,first_exponents,pieces)
from rhin_viola import GROUP,GEN,PICK,LABELS,rational_orbit,four_ratios
ROOT=Path(__file__).resolve().parent
OUT=ROOT/'results';OUT.mkdir(exist_ok=True)
counts={}
def check(name,condition):
    if not condition:raise AssertionError(name)
    counts[name]=counts.get(name,0)+1

def vprime(x,p):
    x=abs(x);ans=0
    if x==0:return 10**9
    while x%p==0:x//=p;ans+=1
    return ans

def main():
    t0=time.time();mp.mp.dps=40
    # Independent finite expansion checks, not only recurrence against itself.
    for h in range(2,13):
      for a in range(1,h):
       s=Q(a,h);seq=coefficient_sequence(12,s)
       for m in range(0,7):
        n,L=3*m,m
        aa=[(-1)**j*comb(n,j)*comb(n+L+j,n) for j in range(n+1)]
        vv=sum((Q(c)/(L+s+j) for j,c in enumerate(aa)),Q(0))
        dd=-sum((Q(c)/(L+s+j)**2 for j,c in enumerate(aa)),Q(0))
        check('finite_moment_identity',(vv,dd)==moment_pair(m,s))
        check('moment_recurrence',seq[m]==(vv,dd))
        check('primitive_kernel',sum(aa)==(-1)**n)
    rate_rows=[]
    for h in [2,3,4,5,6,7,8,9,10,12,15,16]:
      exactK,closed=derivative_rate_closed(h);v,d=rates(h)
      check('derivative_slope_closed',abs(d-closed)<mp.mpf('1e-32'))
      pv,pd=prefix_rates(h)
      seq=coefficient_sequence(500,Q(1,h))
      dv=dd=1
      for v0,d0 in seq:dv=lcm(dv,v0.denominator);dd=lcm(dd,d0.denominator)
      rate_rows.append({'h':h,'rational_K':str(exactK),'value_den_slope':str(v),
        'derivative_den_slope':str(d),'prefix_value_slope':str(pv),'prefix_derivative_slope':str(pd),
        'at_m_500':{'value':log(seq[-1][0].denominator)/500,
          'derivative':log(seq[-1][1].denominator)/500,'prefix_value':log(dv)/500,'prefix_derivative':log(dd)/500}})
    family_rows=[]
    for h in range(2,17):
      N=96;DV=DD=1;seqs={}
      for a in range(1,h):
        seq=coefficient_sequence(N,Q(a,h));seqs[a]=seq
        for v,d in seq:DV=lcm(DV,v.denominator);DD=lcm(DD,d.denominator)
      ell=lcm(*range(1,4*h*N+h))
      check('uniform_lcm_upper_value',ell%DV==0)
      check('uniform_lcm_upper_derivative',ell**2%DD==0)
      for p in sp.primerange(16*h+1,4*h*N+1):
        if p%h==0:continue
        a=p%h;j=(p-a)//h;m=(j+3)//4
        check('prefix_witness_range',1<=a<h and 1<=m<=N)
        v,d=seqs[a][m]
        check('prefix_witness_value',vprime(v.denominator,p)==1)
        check('prefix_witness_derivative',vprime(d.denominator,p)==2)
      family_rows.append({'h':h,'N':N,'value_log_prefix_over_N':log(DV)/N,
         'derivative_log_prefix_over_N':log(DD)/N,'limits':[4*h,8*h]})
    # Verify finite event arithmetic even where discontinuities coincide.
    for h in range(2,15):
      for a in range(1,h):
       if gcd(a,h)>1:continue
       for b in range(1,12*h):
        if gcd(b,12*h)>1:continue
        tv,td=first_exponents(h,a,b)
        check('prefix_event_nonnegative',all(x>0 for x in [*tv.values(),*td.values()]))
    # The entire group and exact, derivative-compatible rational suborbit.
    check('group_order',len(GROUP)==120)
    check('gamma_normalization_orbits',len({tuple(sorted(p[i] for i in PICK)) for p in GROUP})==12)
    orbit_rows=[]
    for m in range(1,9):
      for k in range(3*m+1):
       for s in [Q(1,3),Q(3,4),Q(5,7)]:
        rr=rational_orbit(3*m,m,k,s)
        check('rational_group_count',len(rr)==40)
        got={(z['ratio'],z['derivative']) for z in rr}
        check('four_rational_quotients',got==set(four_ratios(3*m,m,k,s)))
        if k==3*m:check('endpoint_identity',got=={(Q(1),Q(0))})
        if m in [1,2] and s==Q(3,4):
          orbit_rows.append({'m':m,'k':k,'s':str(s),
            'ratios':[{'R':str(a),'dR':str(b)} for a,b in four_ratios(3*m,m,k,s)]})
    # Rational gamma jet denominators: exact bounds, complete parameter set.
    gamma_prefix=[]
    for h in range(2,11):
      N=20;D=1
      for m in range(1,N+1):
       ell=lcm(*range(1,4*h*m+h+1))
       for a in range(1,h):
        for k in range(3*m+1):
          rr=four_ratios(3*m,m,k,Q(a,h))
          for R,dR in rr:
            check('gamma_value_lcm',ell%R.denominator==0)
            check('gamma_jet_lcm',ell**2%dR.denominator==0)
            D=lcm(D,R.denominator,dR.denominator)
      gamma_prefix.append({'h':h,'N':N,'joint_log_prefix_over_N':log(D)/N,'limit':8*h})
    # Exact critical points. No quadratic-cover capacity is assumed.
    u=sp.symbols('u');zeta=u**3/((1+u)**4*(2+u)**3)
    check('critical_points',sp.factor(sp.diff(zeta,u)).subs(u,1)==0 and sp.factor(sp.diff(zeta,u)).subs(u,-sp.Rational(3,2))==0)
    check('critical_values',zeta.subs(u,1)==sp.Rational(1,432) and zeta.subs(u,-sp.Rational(3,2))==-432)
    result={'status':'passed','elapsed_seconds':time.time()-t0,'assertions':counts,'total_assertions':sum(counts.values()),
      'coefficient_rates':rate_rows,'full_parameter_prefix':family_rows,'rational_orbits':orbit_rows,
      'gamma_prefix':gamma_prefix,'limitations':[
        'All asymptotic statements use proofs in REPORT_ZH.md, not finite tests.',
        'Minimal scalar common-denominator slopes are not CDT denominator-type matrices.',
        'No Milnor B proof and no bound forcing the complete norm certificate to zero.']}
    (OUT/'exact_checks.json').write_text(json.dumps(result,indent=2,ensure_ascii=False))
    print(json.dumps({'status':'passed','total':sum(counts.values()),'seconds':time.time()-t0,'categories':counts},indent=2),flush=True)
if __name__=='__main__':main()
