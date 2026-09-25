#!/usr/bin/env python3
"""Exact finite regression tests, not a proof of Milnor B.

Standard library + sympy.  The all-order arguments are in REPORT_ZH.md.
"""
from __future__ import annotations
import json
from fractions import Fraction
from math import comb, factorial, gcd
from pathlib import Path
from sympy import isprime, primerange, primitive_root


def weights(s: int) -> list[int]:
    if s < 1:
        raise ValueError('s must be positive')
    def c(n: int, k: int) -> int:
        return comb(n, k) if 0 <= k <= n else 0
    return [(-1)**(m-1)*(c(2*s-1,s-m)-c(2*s-1,s-m-1))
            for m in range(1,s+1)]


def mod_fraction(x: Fraction, p: int) -> int:
    if x.denominator % p == 0:
        raise ValueError('non-p-integral fraction')
    return x.numerator % p * pow(x.denominator, -1, p) % p


def rank_mod(rows: list[list[int]], p: int) -> int:
    if not rows:
        return 0
    a = [[v % p for v in row] for row in rows]
    rank = 0
    for col in range(len(a[0])):
        pivot = next((i for i in range(rank, len(a)) if a[i][col]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        inv = pow(a[rank][col], -1, p)
        a[rank] = [v*inv % p for v in a[rank]]
        for i in range(len(a)):
            if i != rank and a[i][col]:
                b = a[i][col]
                a[i] = [(x-b*y) % p for x,y in zip(a[i],a[rank])]
        rank += 1
        if rank == len(a):
            break
    return rank


def unit_mod(N: int, p: int, ell: int, generator: int,
             a: int, m: int = 1) -> int:
    x = pow(generator, (ell-1)//N*a, ell)
    xi = pow(x, -1, ell)
    eta = pow(generator, (ell-1)//p, ell)
    v = 1
    for k in range(1,p):
        ek = pow(eta, m*k, ell)
        num = (1-x*ek) % ell
        den = (1-xi*ek) % ell
        if not num or not den:
            raise AssertionError('unexpected zero cyclotomic factor')
        v = v * pow(num * pow(den,-1,ell) % ell, k, ell) % ell
    return v


def detector(N: int, p: int) -> dict:
    aa = [a for a in range(1,(N+1)//2) if 2*a<N and gcd(a,N)==1]
    rows: list[list[int]] = []
    primes: list[int] = []
    checked = 0
    first_data = None
    k = 1
    while rank_mod(rows,p) < len(aa):
        ell = k*N*p+1
        k += 1
        if k > 10000:
            raise AssertionError('finite detector search exhausted')
        if not isprime(ell):
            continue
        g = int(primitive_root(ell))
        eta = pow(g,(ell-1)//p,ell)
        logs = {pow(eta,j,ell):j for j in range(p)}
        uu = [unit_mod(N,p,ell,g,a) for a in aa]
        row = [logs[pow(u,(ell-1)//p,ell)] for u in uu]
        for a,u in zip(aa,uu):
            for m in range(1,min(6,p)):
                um = unit_mod(N,p,ell,g,a,m)
                lhs = pow(um,(ell-1)//p,ell)
                rhs = pow(pow(u,(ell-1)//p,ell),pow(m,-1,p),ell)
                assert lhs == rhs
                checked += 1
        rows.append(row)
        primes.append(ell)
        if first_data is None:
            first_data=(ell,g,uu)
    # Check actual products for the two sides of the resonance threshold.
    ell,g,uu=first_data
    filtration=[]
    for s in ((p-1)//2,(p+1)//2):
        ww=weights(s)
        mu=sum((Fraction(w,m) for m,w in enumerate(ww,1)),Fraction())
        scalar=mod_fraction(mu,p)
        images=[]
        for a,u in zip(aa,uu):
            v=1
            for m,w in enumerate(ww,1):
                um=unit_mod(N,p,ell,g,a,m)
                v=v*pow(um,w,ell)%ell
            image=pow(v,(ell-1)//p,ell)
            assert image==pow(pow(u,(ell-1)//p,ell),scalar,ell)
            images.append(image)
        if s==(p+1)//2:
            assert scalar==0 and all(v==1 for v in images)
        else:
            assert scalar!=0
        filtration.append({'s':s,'mu':str(mu),'mu_mod_p':scalar,
                           'finite_field_class_images':images})
    return {'N':N,'p':p,'half_residues':aa,'split_primes':primes,
            'rows':rows,'rank':rank_mod(rows,p),
            'inverse_character_checks':checked,'filters':filtration}


def main() -> None:
    examples=[]
    moment_count=0
    for s in range(1,65):
        w=weights(s)
        assert abs(w[-1])==1
        mu=sum((Fraction(v,m) for m,v in enumerate(w,1)),Fraction())
        assert mu==Fraction(comb(2*s,s),2*s)
        assert sum(w)==comb(2*s-2,s-1)//s
        assert sum(map(abs,w))==comb(2*s,s)//2
        for k in range(1,s):
            assert sum(v*m**(2*k-1) for m,v in enumerate(w,1))==0
            moment_count+=1
        assert sum(v*m**(2*s-1) for m,v in enumerate(w,1))==(-1)**(s-1)*factorial(2*s-1)
        if s<=10:
            examples.append({'s':s,'weights':w,'mu':str(mu)})
    resonance_count=0
    for p in primerange(5,258):
        p=int(p)
        for s in range(1,p):
            mu=Fraction(comb(2*s,s),2*s)
            assert (mod_fraction(mu,p)==0)==(2*s>=p)
            resonance_count+=1
    pairs=[(5,11),(5,31),(8,17),(8,41),(12,13),(12,37),
           (15,31),(15,61),(16,17),(16,97)]
    detectors=[detector(N,p) for N,p in pairs]
    result={'status':'ALL EXACT CHECKS PASS; FINITE REGRESSIONS ONLY',
            'filter_orders':64,'vanishing_moments':moment_count,
            'prime_order_resonance_cases':resonance_count,
            'examples':examples,'detectors':detectors,
            'claims_not_tested':['Milnor B','single-embedding injectivity',
                                  'infinite-order height upper bound']}
    out=Path(__file__).with_name('EXACT_RESULTS.json')
    out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(result['status'])
    print('orders:',64,'vanishing moments:',moment_count,
          'prime/order cases:',resonance_count,'detectors:',len(detectors))
    print('inverse-character checks:',sum(d['inverse_character_checks'] for d in detectors))
    print('full-rank detector matrices:',[d['rank'] for d in detectors])

if __name__=='__main__':
    main()
