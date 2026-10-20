#!/usr/bin/env python3
"""Rational enclosures and finite word checks for the stated radius bounds.

This checks the bound formulas, not a numerical uniformization of the disk.
"""
from fractions import Fraction as Q
from math import isqrt
from itertools import product
from pathlib import Path
import json


def atan_bounds(den,n):
    s=sum((Q((-1)**k,(2*k+1)*den**(2*k+1)) for k in range(n)),Q(0))
    t=Q((-1)**n,(2*n+1)*den**(2*n+1))
    return min(s,s+t),max(s,s+t)


def pi_bounds():
    a,b=atan_bounds(5,60)
    c,d=atan_bounds(239,20)
    return 16*a-4*d,16*b-4*c


def sqrt_bounds(n):
    scale=10**45
    root=isqrt(n*scale*scale)
    return Q(root,scale),Q(root+1,scale)


def outward(x,places,up=False):
    scale=10**places
    z=x*scale
    v=z.numerator//z.denominator
    if up and z.denominator!=1:
        v+=1
    return f'{v//scale}.{v%scale:0{places}d}'


def matmul(A,B):
    a,b,c,d=A
    e,f,g,h=B
    return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h


def main():
    pl,pu=pi_bounds()
    assert pl>3 and pu*pu<10
    entries=[]
    tested=0
    vals=(-3,-2,-1,1,2,3)
    for M in (8,12,16,24,48,96):
        sl,su=sqrt_bounds(M*(M-4))
        ll,lu=(M-2+sl)/2,(M-2+su)/2
        lo=2*pl**4/(3*M*M)
        hi=(2*pu**4/(3*M*M))/(1-(pu*pu/(3*ll))**2)
        assert hi<Q(120,M*M)
        local=0
        for ell in (1,2,3):
            for exponents in product(vals,repeat=2*ell-1):
                W=(1,0,0,1)
                weights=1
                for j,v in enumerate(exponents):
                    W=matmul(W,(1,0,M*v,1) if j%2==0 else (1,v,0,1))
                    weights*=abs(v)
                a,b,c,d=W
                assert a*d-b*c==1
                assert abs(c)>=M*(lu**(ell-1))*weights
                local+=1
        tested+=local
        entries.append({'M':M,'proven_log_radius_lower_bound_at_least':outward(lo,12),'proven_log_radius_upper_bound_at_most':outward(hi,12,True),'coarse_bound':f'log(R_M) < 120/{M*M}','finite_word_samples':local})
    out={'status':'PASS','method':'Rational arithmetic; pi from Machin identity and alternating remainders; square roots from integer-square-root bounds','meaning':'Enclosures for the proven analytic lower/upper bounds, not an approximation to the exact radius','word_samples':tested,'word_scope':'M in {8,12,16,24,48,96}, U-block length 1..3, nonzero exponents in {-3,-2,-1,1,2,3}','entries':entries,'limitations':['Finite word checks are regressions; the all-word lower bound is proved in the report.','No full CDT energy or successful norm certificate is claimed.']}
    path=Path(__file__).with_name('RADIUS_BOUND_CHECKS.json')
    path.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({'status':'PASS','word_samples':tested,'output':str(path)}))


if __name__=='__main__':
    main()
