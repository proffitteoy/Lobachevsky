#!/usr/bin/env python3
"""Certified algebraic approximants from the shared factor, N a power of two.
The bound is |beta_m(q)| + delta_m ||q||_1, both algebraically certified.
No irrationality or independence is assumed by the construction.
"""
from __future__ import annotations
import argparse,json,math
from fractions import Fraction as F
from pathlib import Path
import sympy as sp
import shared_factor as sf
import cancellation_refinement as cr
HERE=Path(__file__).resolve().parent

def moment(h:int,v:int,m:int)->F:
    j=sum((F((-1)**k*math.comb(m,k),(h*k+v)**2) for k in range(m+1)),F(0))
    product=F(math.factorial(m)*h**m,math.prod(v+h*k for k in range(m+1)))
    alternate=product*sum((F(1,v+h*k) for k in range(m+1)),F(0))
    assert j==alternate and j>0
    return j

def certificate_model(f,data):
    if f.N<8 or f.N&(f.N-1):raise ValueError('N=2^k, k>=3 required')
    r=f.r;h=2*r;m=data['model']['m'];assert data['model']['s']==1
    U=[[cr.anp(f,x) for x in row] for row in data['model']['U']]
    sin0=f.v[f.N//4-1]/f.rational(2)
    jr=moment(h,r,m);tail=moment(h,r+1,m)
    beta=[]
    for ell in range(r):
        b=-sin0/f.rational(2)*f.rational(jr.numerator,jr.denominator)*sum((f.u[(a*r)%f.N]*U[j][ell] for j,a in enumerate(f.I)),f.zero)
        beta.append(b)
    delta=F(f.N,8*2**m)*tail
    iv=[[cr.eval_interval(b,f.root) for b in beta]]
    for j in range(r):iv.append([(F(i==j),F(i==j)) for i in range(r)])
    return {'iv':iv,'weights':[F(1)]+[delta]*r,'beta':beta,'delta':delta,'moment_r':jr,'moment_r_plus_one':tail}

def main():
    p=argparse.ArgumentParser();p.add_argument('--N',nargs='+',type=int,default=[8,16]);p.add_argument('--m',nargs='+',type=int,default=[1,2,4,8,16]);a=p.parse_args()
    (HERE/'shared_models').mkdir(exist_ok=True)
    out=HERE/'POWER_TWO_CERTIFICATES.json';rows=json.loads(out.read_text()) if out.exists() else []
    for N in a.N:
        f=sf.RealCyclotomic(N)
        for m in a.m:
            path=HERE/'shared_models'/f'N{N}_m{m}_s1.json'
            data=json.loads(path.read_text()) if path.exists() else sf.construct_shared(f,m)
            path.write_text(json.dumps(data,indent=2),encoding='utf-8')
            model=certificate_model(f,data);best,trials=cr.choose_lattice(model,sp.eye(f.r).tolist())
            rec={'N':N,'m':m,'r':f.r,'s':1,'n':data['model']['n'],
                 'delta_exact':str(model['delta']),'beta_algebraic_power_basis':[f.serial(b) for b in model['beta']],
                 'J_r':str(model['moment_r']),'J_r_plus_one':str(model['moment_r_plus_one']),
                 'best_certificate':best,'LLL_trials':trials,
                 'status':'finite rational certificate; selection heuristic; no all-order integer-frame theorem'}
            rows=[x for x in rows if (x['N'],x['m'])!=(N,m)]+[rec]
            out.write_text(json.dumps(rows,indent=2),encoding='utf-8')
            print(N,m,'delta',float(model['delta']),'Xi',best['score_diagnostic'],'H',best['height'],flush=True)
if __name__=='__main__':main()
