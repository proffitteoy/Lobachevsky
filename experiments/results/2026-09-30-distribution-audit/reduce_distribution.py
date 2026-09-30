#!/usr/bin/env python3
"""Exact rational primitive-angle reduction; no numerical period evaluations."""
from fractions import Fraction
from functools import lru_cache
from math import gcd
import json


def prime_divisors(n):
    out=[]
    p=2
    while p*p<=n:
        if n%p==0:
            out.append(p)
            while n%p==0: n//=p
        p+=1
    if n>1: out.append(n)
    return out


def add_scaled(out, pairs, c):
    for k,v in pairs:
        out[k]=out.get(k,Fraction(0))+c*v
        if not out[k]: del out[k]


@lru_cache(None)
def reduce_symbol(a,d,N):
    """Return tuple (j,q_j), with [a/d]=sum q_j[j/N], j in I_N."""
    if d<=0 or N<=0 or N%d: raise ValueError('Require positive d|N')
    a%=d
    g=gcd(a,d)
    a//=g; d//=g
    if d<=2: return ()
    if 2*a>d:
        return tuple((j,-q) for j,q in reduce_symbol(d-a,d,N))
    if d==N: return ((a,Fraction(1)),)
    p=prime_divisors(N//d)[0]
    out={}
    if d%p==0:
        for j in range(p):
            add_scaled(out,reduce_symbol(a+j*d,p*d,N),Fraction(p))
    else:
        pinv=pow(p,-1,d)
        order=1; z=p%d
        while z!=1:
            z=z*p%d; order+=1
        b=a
        for k in range(order):
            c=Fraction(p**(k+1),1-p**order)
            for j in range(p):
                if (b+j*d)%p:
                    add_scaled(out,reduce_symbol(b+j*d,p*d,N),c)
            b=b*pinv%d
    return tuple(sorted(out.items()))


def verify(max_N=160):
    symbols=odd=distribution=primitive=0
    for N in range(1,max_N+1):
        vals=[reduce_symbol(a,N,N) for a in range(N)]
        symbols+=N
        for a in range(N):
            test={}; add_scaled(test,vals[a],1); add_scaled(test,vals[(-a)%N],1)
            assert not test,(N,a,'odd',test)
            odd+=1
            if 0<a<N/2 and gcd(a,N)==1:
                assert vals[a]==((a,Fraction(1)),)
                primitive+=1
        for p in prime_divisors(N):
            for b in range(N//p):
                test={}; add_scaled(test,vals[(p*b)%N],1)
                for j in range(p): add_scaled(test,vals[b+j*(N//p)],-p)
                assert not test,(N,p,b,'distribution',test)
                distribution+=1
    examples={}
    for a,d,N in [(1,3,6),(1,3,12),(1,5,15),(1,4,12),(1,8,24),(1,12,60),(2,15,105)]:
        examples[f'{a}/{d} -> denominator {N}']={str(j):str(c) for j,c in reduce_symbol(a,d,N)}
    return {'method':'fractions.Fraction exact rational arithmetic',
            'tested_N':[1,max_N],'symbol_reductions':symbols,'odd_relations':odd,
            'prime_distribution_relations':distribution,'primitive_basis_checks':primitive,
            'result':'all exact checks passed','examples':examples,
            'scope':'finite implementation verification only; all-N theorem uses REPORT_ZH.md proof'}

if __name__=='__main__':
    print(json.dumps(verify(),ensure_ascii=False,indent=2))
