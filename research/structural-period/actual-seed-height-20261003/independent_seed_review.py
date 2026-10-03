#!/usr/bin/env python3
"""Independent reverse-endpoint factorial ratios; no producer import.
Second-order congruence uses a p-step finite difference, not differentiation.
"""
from fractions import Fraction as F
from math import comb, factorial, gcd, isqrt
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parent

def ratio(x,a,u,v):
    ans=F(1)
    if u>=v:
        for k in range(v+1,u+1):ans*=a*x+k
    else:
        for k in range(u+1,v+1):ans/=a*x+k
    return ans

def reverse_seed(l,d,x):
    ans=F(0)
    for k in range(4*l+d+1):
        ans+=F(factorial(d),factorial(k))*ratio(x,7,7*l-k,-d)*ratio(x,3,-d,3*l-k)*ratio(x,4,-d,4*l-k)
    return ans

def residue(x,N):
    assert gcd(x.denominator,N)==1
    return x.numerator*pow(x.denominator,-1,N)%N

def prime(p):return p>=2 and all(p%j for j in range(2,isqrt(p)+1))
def phi(M):return sum(gcd(a,M)==1 for a in range(1,M))
def exact_tail(m,a):return sum(comb(3*m,k)*comb(7*m-k,3*m) for k in range(4*m-a+1))

def main():
    counts={'reverse_factorial_identity':0,'residue_class_identity':0,'mod_p':0,'mod_p2_finite_difference':0}
    for M in range(10,32,2):
        h=M//2;r=phi(M)//2
        for t in range(1,r+1):
            for m in range(1,9):
                T=4*h*m+r
                for p in range(T//(t+1)+1,T//t+1):
                    if not prime(p) or gcd(p,4*h)!=1:continue
                    a=(t*p-r+h-1)//h;n=(a+3)//4;d=4*n-a;l=m-n
                    if not (m<a<=4*m and 3*m+a<p):continue
                    base=comb(3*n,d)*comb(7*n-d,3*n);f=exact_tail(m,a)
                    assert reverse_seed(l,d,F(n))*base==f
                    counts['reverse_factorial_identity']+=1
                    w=(r-t*p)%(4*h);c=F(w-r,4*h)
                    assert d==w//h and n==c+F(t*p,4*h)
                    counts['residue_class_identity']+=1
                    z=reverse_seed(l,d,c);zp=reverse_seed(l,d,c+p)
                    assert residue(z,p)==f*pow(base,-1,p)%p
                    counts['mod_p']+=1
                    # For a rational p-integral function, R(c+p)-R(c)
                    # is p R'(c) modulo p²; no derivative implementation.
                    candidate=z+F(t,4*h)*(zp-z)
                    assert residue(candidate,p*p)==f*pow(base,-1,p*p)%(p*p)
                    counts['mod_p2_finite_difference']+=1
    actual=json.loads((ROOT/'exact-diagonal-seed-result.json').read_text())['published_actual_example']
    z=reverse_seed(3,0,F(-1,12))
    assert z==F(actual['R'])
    zp=reverse_seed(3,0,F(-1,12)+193)
    assert residue((zp-z)/193,193)==residue(F(actual['R_prime']),193)
    out={'status':'PASS','counts':counts,'published_M18_seed_exact_match':True,
         'published_M18_derivative_mod_p_match':True,
         'method':'reverse-endpoint factorial ratios; p-step finite difference for second p-adic layer; original finite binomial tail',
         'scope':'Finite exact verification plus independent proof review; not a horizontal defect bound.'}
    (ROOT/'independent-seed-review-results.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))

if __name__=='__main__':main()
