#!/usr/bin/env python3
"""Independent Lagrange evaluation of actual diagonal interpolation.
Does not import producer interpolation or use its difference-table method.
"""
from pathlib import Path
from fractions import Fraction as F
from math import gcd,lcm,comb,isqrt
import importlib.util,json
ROOT=Path(__file__).resolve().parent
# Independently reviewed reverse-factorial derivative implementation.
source=ROOT/'inputs'/'check_balanced_height_gate.py'
spec=importlib.util.spec_from_file_location('seed',source);seed=importlib.util.module_from_spec(spec);spec.loader.exec_module(seed)

def prime(p):return p>1 and all(p%j for j in range(2,isqrt(p)+1))
def res(x,p):
    assert gcd(x.denominator,p)==1
    return x.numerator*pow(x.denominator,-1,p)%p
def vp(x,p):
    n=0
    while x and x%p==0:x//=p;n+=1
    return n
def lagrange(a,b,x):
    L=len(a)-1;P=F(0);Q=F(0);dP=F(0)
    for j in range(L+1):
        w=F(1);s=F(0)
        for k in range(L+1):
            if k==j:continue
            w*=F(x-k,j-k);s+=1/(x-k)
        P+=w*a[j];Q+=w*b[j];dP+=w*s*a[j]
    return P,Q-dP

def main():
    counts={'prefix_unit_values':0,'prefix_unit_derivatives':0,'mod_p':0,'mod_p2':0,'numerator_square_divisibility':0,'second_layer_gcd':0}
    classes=0
    for M in [10,12,14,18]:
        h=M//2;r=sum(gcd(a,M)==1 for a in range(1,M))//2;D=4*h
        for t in range(1,r+1):
            for m in [4*(t+1),6*(t+1)]:
                L=m//(t+1);T=D*m+r;groups={}
                for p in range(T//(t+1)+1,T//t+1):
                    if prime(p)and gcd(p,D)==1:groups.setdefault((r-t*p)%D,[]).append(p)
                for w,ps in groups.items():
                    c=F(w-r,D);delta=w//h;x=m-c
                    ab=[seed.values(j,delta,c)for j in range(L+1)]
                    P,E=lagrange([z[0]for z in ab],[z[1]for z in ab],x)
                    C=lcm(P.denominator,E.denominator);N=int(C*P);W=int(C*E)
                    assert N!=0
                    partial=sum(vp(N,p)*(N//p)for p in ps if N%p==0)
                    product=1;rad1=1;rad2=1
                    for p in ps:
                        for a,b in ab:
                            assert gcd(a.denominator,p)==1;counts['prefix_unit_values']+=1
                            assert gcd(b.denominator,p)==1;counts['prefix_unit_derivatives']+=1
                        a=(t*p-r+h-1)//h;n=(a+3)//4;ell=m-n
                        assert 0<=ell<=L and p>L
                        base=comb(3*n,4*n-a)*comb(3*n+a,3*n)
                        f=sum(comb(3*m,k)*comb(7*m-k,3*m)for k in range(4*m-a+1))
                        assert res(P,p)==f*pow(base,-1,p)%p;counts['mod_p']+=1
                        assert res(P+F(t*p,D)*E,p*p)==f*pow(base,-1,p*p)%(p*p);counts['mod_p2']+=1
                        tau=min(vp(f,p),2);product*=p**tau
                        if N%p==0:rad1*=p
                        if gcd(N,D*partial+t*W)%p==0:rad2*=p
                    assert P.numerator**2%product==0;counts['numerator_square_divisibility']+=1
                    assert product==rad1*rad2;counts['second_layer_gcd']+=1
                    classes+=1
    out={'status':'PASS','classes':classes,'counts':counts,
         'method':'Lagrange basis values and derivative; reverse factorial seed values; original finite binomial tail; partial arithmetic derivative',
         'scope':'Finite exact checks; no small anomaly constant or original conjecture proof.'}
    (ROOT/'independent-lagrange-review-results.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))

if __name__=='__main__':main()
