"""Finite numerical checks only; neither result is used as an infinite-order proof."""
from __future__ import annotations
import json
from math import gcd
from pathlib import Path
import numpy as np
import mpmath as mp

mp.mp.dps = 60

def indices(n: int) -> list[int]:
    return [a for a in range(1, (n+1)//2) if gcd(a,n)==1]

def lamb(theta: mp.mpf) -> mp.mpf:
    return mp.im(mp.polylog(2, mp.exp(2j*theta)))/2

def product_check(n: int, coeff: list[int], t: float) -> dict:
    ii=indices(n)
    if len(ii)!=len(coeff):
        raise ValueError('Coefficient vector length does not match I_N')
    L=sum(q*lamb(mp.pi*a/n) for a,q in zip(ii,coeff))
    C=sum(q*mp.cot(mp.pi*a/n) for a,q in zip(ii,coeff))
    grid=np.arange(1, int(np.ceil(45/t))+1)
    z=0j; kappa=0j
    for a,q in zip(ii,coeff):
        x=np.exp(2j*np.pi*a/n)
        z+=q*np.sum(np.log(1-x*np.exp(-grid*t))-np.log(1-x.conjugate()*np.exp(-grid*t)))
        kappa-=q*(np.log(1-x)-np.log(1-x.conjugate()))/2
    err=z+4j*float(L)/t-kappa+1j*float(C)*t/12
    return dict(N=n,q=coeff,t=t,error_abs=float(abs(err)),error_over_t3=float(abs(err)/t**3),cotangent_form=float(C))

def unit_height_check(n: int, coeff: list[int], p: int) -> dict:
    if p<=3 or p%n!=1:
        raise ValueError('Requires prime p > 3 with p == 1 modulo N')
    ii=indices(n); k=np.arange(1,p,dtype=np.int64)
    cc=k[:,None]
    records=[]
    for b in range(1,n):
        if gcd(b,n)!=1: continue
        logs=np.zeros(p-1)
        for a,q in zip(ii,coeff):
            residue=(a*b*p+cc*k[None,:]*n)%(n*p)
            logu=2*(np.log(2*np.sin(np.pi*residue/(n*p)))@k)
            logB=2*np.log(2*abs(np.sin(np.pi*(a*b%n)/n)))
            logs+=q*(2*n*logu-(n-2*a)*p*logB)
        records.extend(logs.tolist())
    arr=np.asarray(records)
    return dict(N=n,q=coeff,p=p,archimedean_height=float(np.maximum(arr,0).mean()),height_part_over_p=float(np.maximum(arr,0).mean()/p),max_log_embedding=float(arr.max()),mean_log_embedding=float(arr.mean()))

if __name__=='__main__':
    result={
        'status':'Numerical diagnostics only; proofs are in RESEARCH_NOTE_ZH.md.',
        'odd_product': [product_check(n,[1,-1]+[0]*(len(indices(n))-2),t) for n in [5,8,12,15,16] for t in [0.1,0.05,0.025]],
        'N12_unit_height': [unit_height_check(12,[1,-1],p) for p in [13,37,61,109,157,241,337]],
        'height_note':'For N=12 the displayed V_p are units, so the archimedean height part is the full logarithmic Weil height (up to numerical rounding).'
    }
    out=Path(__file__).with_name('DIAGNOSTICS.json')
    out.write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    print(out)
    for row in result['N12_unit_height']: print(row)
    for row in result['odd_product'][:3]: print(row)
