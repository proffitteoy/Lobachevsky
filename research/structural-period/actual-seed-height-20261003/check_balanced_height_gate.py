#!/usr/bin/env python3
"""Exact finite LCM support check of the general balanced-height proof.
Uses reverse factorial ratios and direct value/derivative products.
"""
from fractions import Fraction as F
from math import gcd,lcm,factorial
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parent

def mul(a,b):return a[0]*b[0],a[1]*b[0]+a[0]*b[1]
def ratio(c,a,u,v):
    z=(F(1),F(0))
    if u>=v:
        for k in range(v+1,u+1):z=mul(z,(a*c+k,F(a)))
    else:
        for k in range(u+1,v+1):
            w=a*c+k
            z=mul(z,(1/w,-F(a)/(w*w)))
    return z

def values(ell,delta,c):
    out=(F(0),F(0))
    for k in range(4*ell+delta+1):
        z=mul(ratio(c,7,7*ell-k,-delta),ratio(c,3,-delta,3*ell-k))
        z=mul(z,ratio(c,4,-delta,4*ell-k))
        a=F(factorial(delta),factorial(k))
        out=(out[0]+a*z[0],out[1]+a*z[1])
    return out

def main():
    cases=0;assertions=0;zero_values=0
    for M in range(10,24,2):
        h=M//2;r=sum(gcd(a,M)==1 for a in range(1,M))//2;D=4*h
        ws={(r-t*u)%D for t in range(1,r+1) for u in range(1,D) if gcd(u,D)==1}
        Ls={ell:lcm(*range(1,20*D*(ell+1)+1)) for ell in range(7)}
        for w in sorted(ws):
            c=F(w-r,D);delta=w//h
            assert 3*c-delta+1!=0;assertions+=1
            for ell in range(7):
                z,dz=values(ell,delta,c)
                zero_values+=z==0
                for x,exp in [(z,7),(dz,9)]:
                    den=x.denominator
                    while (g:=gcd(den,D))>1:den//=g
                    assert pow(Ls[ell],exp,den)==0 if den>1 else True
                    assertions+=1
                cases+=1
    out={'status':'PASS','fixed_residue_sequence_cases':cases,'exact_assertions':assertions,'zero_values':zero_values,
         'range':'even M=10,...,22; every residue class reachable by a unit modulo4h and1<=t<=r; ell=0,...,6',
         'method':'reverse factorial ratios; direct product-rule differentiation; remove only denominator primes dividing4h; check remaining denominator divides L^7 or L^9 exactly',
         'scope':'Finite checks of the proved common-denominator gate; not a height asymptotic proof or diagonal divisibility estimate.'}
    (ROOT/'balanced-height-gate-results.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))

if __name__=='__main__':main()
