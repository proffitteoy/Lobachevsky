"""Explicit integer hypergeometric Hermite-Pade polynomials.

The universal vanishing proof is in docs/N12_RESEARCH_2026-09-23.md.
Exact assertions here are independent finite checks.
"""
from pade import *

def B(k):return comb(2*k,k)**2*comb(3*k,k)

def hp(n,d=None):
    if d is None:d=3*n
    # integer coefficients, ascending powers of x
    qq=[(-1)**(d-j)*comb(d,j)*B(n+d-j)*comb(n+d-j,n)**3 for j in range(d+1)]
    gg=0
    for a in qq:gg=gcd(gg,abs(a))
    qq=[Q(a//gg) for a in qq]
    aa=[Q(0)]+[Q(1,bden(k)) for k in range(1,d+n+2)]
    pp=[]
    for ell in [0,1,2]:
        v=[sum(qq[j]*aa[k-j]*(k-j)**ell for j in range(min(k,d)+1)) for k in range(d+1)]
        if d>=3*n-3+ell+1:
            for k in range(d+1,d+n+1):
                assert sum(qq[j]*aa[k-j]*(k-j)**ell for j in range(d+1))==0,(n,d,ell,k)
        pp.append(v)
    return pp,qq

def hp_evalS(pp,qq,case):
    xx,A,BB=CASES[case-1]
    return div(add(mul(A,peval(pp[1],xx)),scale(mul(BB,peval(pp[0],xx)),-1)),peval(qq,xx))

