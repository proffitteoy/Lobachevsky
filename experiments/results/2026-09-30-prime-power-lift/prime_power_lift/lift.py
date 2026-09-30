"""Exact Rodrigues prime-power lifts. No numerical independence claims.

The polynomial/tail congruences and stabilized numerator jets are proved in
REPORT_ZH.md. An individual p-primary bound is not a global height bound.
"""
from __future__ import annotations
from functools import lru_cache
from math import comb, gcd
from fractions import Fraction
from pathlib import Path
import sys
import sympy as sp

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / '2026-09-30-arithmetic-integration'))
from algorithms import Field, weights_mod, rational_mod, rodrigues_exact, smith_profile
sys.path.pop(0)


def ceil_div(a: int, b: int) -> int:
    return -(-a // b)


def vp(a: int, p: int) -> int:
    if not a:
        raise ValueError('zero has no finite valuation')
    a = abs(a); ans = 0
    while a % p == 0:
        a //= p; ans += 1
    return ans


def require_prime(p: int) -> None:
    if p == 2 or not sp.isprime(p):
        raise ValueError('p must be an odd prime')


def exact_weights(n: int) -> list[int]:
    if n < 1:
        raise ValueError('n must be positive')
    a = comb(4*n,n)
    out = [a]
    for j in range(3*n):
        a, rem = divmod(a*(3*n-j)*(4*n+j+1), (j+1)*(n+j+1))
        if rem:
            raise ArithmeticError('weight recurrence was not integral')
        out.append(a)
    return out


def tail_array(values: list[int] | tuple[int,...], modulus: int) -> list[int]:
    out = [0]*(len(values)+1)
    for j in range(len(values)-1,-1,-1):
        out[j] = (values[j]+out[j+1]) % modulus
    return out


def tail_at(tails: list[int], j: int) -> int:
    return tails[max(0,j)] if j < len(tails) else 0


def fermat_q2(p: int) -> int:
    require_prime(p)
    return ((pow(2,p-1,p*p)-1)//p) % p


def first_tail_lift(n: int, p: int, j: int) -> int:
    """W_{pn}(j) mod p^2, using only base weights and harmonic tails."""
    require_prime(p)
    if n < 1 or not 0 <= j <= 3*n*p+1:
        raise ValueError('invalid n or tail threshold')
    modulus = p*p
    a = exact_weights(n)
    base = tail_array(a,modulus)
    c = [(3*n-i)*a[i] % p for i in range(3*n+1)]
    cs = tail_array(c,p)
    block, digit = divmod(j,p)
    if block > 3*n:
        return 0
    htail = sum((1 if v % 2 else -1)*pow(v,-1,p)
                for v in range(max(1,digit),p)) % p
    corr = c[block]*htail + 2*fermat_q2(p)*tail_at(cs,block+1)
    return (tail_at(base,block+bool(digit))+p*corr) % modulus


def coords_mod(C: Field, element, p: int, alpha: int) -> tuple[int,...]:
    return tuple(rational_mod(z,p,alpha) for z in C.cs(element))


def from_coords(C: Field, coords):
    return sum((C.rat(int(v))*a for v,a in zip(coords,C.pows)),C.z)


def automorphism(C: Field, element, b: int):
    if gcd(b,C.M) != 1:
        raise ValueError('b must be invertible modulo M')
    image_theta = C.u(b+1)-C.u(b-1)
    out = C.z
    for coefficient in reversed(C.cs(element)):
        out = out*image_theta+C.rat(coefficient)
    return out


def stable_jet(C: Field, q: tuple[int,...], k: int, p: int, alpha: int):
    """Twisted p^(2s) A_(kp^s) b_(kp^s), mod p^alpha, for every s>=alpha.

    Cost depends on alpha but NOT on s. Not a uniform algorithm over all m,p.
    """
    require_prime(p)
    if k < 1 or alpha < 1 or p <= 4*C.h*k+C.r:
        raise ValueError('require k,alpha>=1 and p>4hk+r')
    if len(q) != C.r or not any(q):
        raise ValueError('invalid integer direction')
    t = alpha-1
    base_n = k*p**t
    mod = p**alpha
    weights = weights_mod(base_n,p,alpha)
    tails = tail_array(weights,mod)
    ans = [0]*C.r
    for d in range((alpha-1)//2+1):
        pinv = pow(p,-d,C.M)
        U = [coords_mod(C,C.U(q,(pinv*ell)%C.M),p,alpha) for ell in range(C.M)]
        for ell in range(1,4*C.h*k*p**d+1):
            if ell % p == 0:
                continue
            j = ceil_div(ell*p**(t-d),C.h)-base_n
            scalar = p**(2*d)*pow(ell*ell,-1,mod)*tail_at(tails,j) % mod
            for i,v in enumerate(U[ell%C.M]):
                ans[i] = (ans[i]+scalar*v) % mod
    return tuple(ans)


def full_scaled_oracle(C: Field, q: tuple[int,...], k: int, p: int, s: int, alpha: int):
    """Independent full-cutoff loop; does not use the stable-jet compression."""
    require_prime(p)
    if k < 1 or s < 1 or alpha < 1 or p <= 4*C.h*k+C.r:
        raise ValueError('invalid prime-power configuration')
    n = k*p**s
    T = 4*C.h*n+C.r
    mod = p**alpha
    weights = weights_mod(n,p,alpha)
    tails = tail_array(weights,mod)
    U = [coords_mod(C,C.U(q,ell),p,alpha) for ell in range(C.M)]
    coords = [0]*C.r
    contributing = 0
    for ell in range(1,T+1):
        v = vp(ell,p)
        exponent = 2*(s-v)
        if exponent >= alpha:
            continue
        if exponent < 0:
            raise ArithmeticError('cutoff exceeded the proved p-adic scale')
        unit = ell//p**v
        j = ceil_div(ell-C.r,C.h)-n
        scalar = p**exponent*pow(unit*unit,-1,mod)*tail_at(tails,j) % mod
        for i,a in enumerate(U[ell%C.M]):
            coords[i] = (coords[i]+scalar*a) % mod
        contributing += 1
    return dict(A=sum(weights)%mod,B=tuple(coords),contributing_terms=contributing,
                n=n,cutoff=T)


def twist(C: Field, B, p: int, s: int, alpha: int):
    a = pow(p,s,C.M)
    element = from_coords(C,B)/C.u(a)
    return coords_mod(C,automorphism(C,element,pow(a,-1,C.M)),p,alpha)


def leading_coefficient(C: Field, q: tuple[int,...], k: int):
    """C_k^(0): the finite numerator with cutoff h(k+j), without +r."""
    a = exact_weights(k)
    partial = [C.z]
    for ell in range(1,4*C.h*k+1):
        partial.append(partial[-1]+C.U(q,ell)/C.rat(ell*ell))
    return sum((C.rat(v)*partial[C.h*(k+j)] for j,v in enumerate(a)),C.z)


def shifted_pole_oracle(C: Field, q: tuple[int,...], k: int, p: int, s: int, shift: int):
    """Full-cutoff computation of p^(2s)*b_(kp^s+shift) mod p.

    The normalization is inverted only when it is a unit. This function
    does not assume the fixed-shift theorem in calculating its output.
    """
    require_prime(p)
    if shift < 0 or s < 1 or p <= 4*C.h*(k+shift)+C.r+7*shift:
        raise ValueError('configuration does not satisfy the sufficient cutoff bound')
    n=k*p**s+shift; T=4*C.h*n+C.r
    weights=weights_mod(n,p,1); A=sum(weights)%p
    if not A:
        raise ValueError('normalizer is not a local unit')
    tails=tail_array(weights,p)
    U=[coords_mod(C,C.U(q,j),p,1) for j in range(C.M)]
    B=[0]*C.r
    for ell in range(1,T+1):
        v=vp(ell,p)
        if 2*(s-v)>=1:
            continue
        if v>s:
            raise ArithmeticError('unexpected larger p-power in the cutoff')
        unit=ell//p**v
        j=ceil_div(ell-C.r,C.h)-n
        scalar=tail_at(tails,j)*pow(unit*unit,-1,p)%p
        for i,a in enumerate(U[ell%C.M]):
            B[i]=(B[i]+scalar*a)%p
    return tuple(a*pow(A,-1,p)%p for a in B)
