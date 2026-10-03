"""Exact arithmetic integration; no numerical independence claims.

Reuses the frozen Mellin field, moment and change-of-basis implementations.
See REPORT_ZH.md for all-order statements, hypotheses, and remaining gaps.
"""
from __future__ import annotations

from fractions import Fraction as F
from functools import lru_cache
from math import comb, gcd, lcm
from pathlib import Path
import sys

import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form
from sympy.polys.rings import ring

LEGACY = Path(__file__).resolve().parent.parent / '2026-09-30-pascal-mellin'
sys.path.insert(0, str(LEGACY))
from core import Field, frac, fs, lf, poly_mul, hyperbola_basis, mellin_bounds
from verify_mellin import partials, moment, construct as legacy_construct
sys.path.pop(0)


def check_direction(C, q):
    if len(q) != C.r or not all(isinstance(v, int) for v in q) or not any(q):
        raise ValueError('q must be a nonzero integer vector of length phi(M)/2')


def coefficients(C, P):
    if not P:
        return [C.z]
    return [P.get((i,), C.z) for i in range(P.degree() + 1)]


def field_norm(C, a):
    return frac(C.mulmat(a).det())


def joint_cost(C, gamma, delta):
    """1/N((gamma,delta)), computed without factoring or forming gamma/delta."""
    if gamma == C.z or delta == C.z:
        raise ValueError('the norm certificate requires gamma and delta nonzero')
    D = lcm(*(v.denominator for a in (gamma, delta) for v in C.cs(a)))
    G = C.mulmat(C.rat(D) * gamma)
    E = C.mulmat(C.rat(D) * delta)
    if any(v.q != 1 for v in G.row_join(E)):
        raise ArithmeticError('power-basis integral lattice was not integral')
    H = hermite_normal_form(G.row_join(E))
    index = abs(int(H.det()))
    return F(D**C.r, index)


def bezout_regularizer(C, q):
    """Integral, period-preserving regularizer, for every even conductor.

    G=R/D, Z=R*S, S>=1 on [0,1] in every real embedding,
    Z=lam (mod D), with lam a positive rational integer.
    The positivity assertion uses the explicit rational bound in the report.
    """
    check_direction(C, q)
    Kt, t = ring('t', C.K)
    P = sum((Kt(C.U(q, v)) * t**(v-1) for v in range(1, C.h)), Kt.zero)
    full = 1 + t**C.h
    common = P.gcd(full)
    R, D = P.exquo(common), full.exquo(common)
    S0, T0, one = R.gcdex(D)
    if one != Kt.one or R*S0 + D*T0 != Kt.one:
        raise ArithmeticError('failed coprime Bezout certificate')
    support = sum(v != 0 for v in q)
    if D.degree() != 2*support or D.LC != C.o:
        raise ArithmeticError('unexpected reduced denominator')
    lam = lcm(*(v.denominator for a in S0.values() for v in C.cs(a)))
    S1 = lam*S0
    bound = C.polybound(coefficients(C, S1))
    lower = F(16, C.M*C.M)**support
    needed = (bound + 1)/lower
    shift = -(-needed.numerator // needed.denominator)
    S = S1 + shift*D
    Z = R*S
    correction = (Z-lam).exquo(D)*R
    for poly in (R, D, S, Z, correction):
        if any(v.denominator != 1 for a in poly.values() for v in C.cs(a)):
            raise ArithmeticError('non-integral polynomial coefficient')
    if Z.rem(D) != Kt(lam) or Z*R != lam*R + correction*D:
        raise ArithmeticError('failed period-preserving identity')
    if shift*lower-bound < 1:
        raise ArithmeticError('failed positivity lower bound')
    return dict(ring=Kt, t=t, R=R, D=D, S=S, Z=Z, lam=lam,
                support=support, D_lower=lower, S1_bound=bound, shift=shift,
                correction=correction)


def make_mellin(C, q, n, m):
    """New all-conductor family, with its own moments and analytic bounds."""
    if n < 1 or m < 0:
        raise ValueError('require n>=1 and m>=0')
    reg = bezout_regularizer(C, q)
    Kt, t = reg['ring'], reg['t']
    x = t**C.h
    filter_poly = (x*x*(1-x)**2*(1-2*x)**2)**m
    numerator = reg['Z']*filter_poly*reg['R']
    lam = reg['lam']*36**m
    polynomial = (numerator-lam*reg['R']).exquo(reg['D'])
    pc = coefficients(C, polynomial)
    S1, S2 = partials(C, q, 2*C.M*n)
    data = {}
    for a in range(2*n+1):
        for b in range(2*n+1):
            cc, vv = moment(C, S1, S2, C.M*a, C.M*b)
            if cc != (C.o if a == b else C.z):
                raise ArithmeticError('unexpected period coefficient')
            algebraic = sum((z/C.rat((j+1+C.M*a)*(j+1+C.M*b))
                             for j, z in enumerate(pc) if z != C.z), C.z)
            data[a, b] = C.rat(lam)*vv + algebraic
    indices = [(i,j) for i in range(n+1) for j in range(n+1)]
    H = [[data[i+k,j+l] for k,l in indices] for i,j in indices]
    T = hyperbola_basis(C, n)
    Hnew = C.mm(C.mm(T,H), C.trans(T))
    s = 2*n+1
    interior = [row[s:] for row in Hnew[s:]]
    polynomial_interior = ((t**C.M-1)**2*numerator).exquo(reg['D'])
    interior_coeffs = coefficients(C, polynomial_interior)
    independent = interior_from_polynomial(C, interior_coeffs, n)
    if interior != independent:
        raise ArithmeticError('interior polynomial identity failed')
    Zbound = C.polybound(coefficients(C, reg['Z']))
    # Existing conservative tensor bound remains valid: Zbound >= lam_base.
    if Zbound < reg['lam']:
        raise ArithmeticError('residue height was not paid for')
    aid, old_other, _ = mellin_bounds(n, F(C.M*sum(map(abs,q))), Zbound, m)
    a0, an = 1, 3
    for _ in range(2,n+1):
        a0, an = an, 6*an-a0
    ratio = F(reg['lam'])/Zbound * 3888**m * an**4
    other = aid*sum((F(comb((n+1)**2,j))*ratio**j for j in range(2*n+2)),F(0))
    if other > old_other:
        raise ArithmeticError('split residue bound exceeded the old bound')
    return dict(H=H, Hnew=Hnew, interior=interior, interior_coeffs=interior_coeffs,
                regularizer=reg, period_coefficient=lam, aid=aid, other=other,
                cutoff=max(2*C.M*n, polynomial.degree()+1+2*C.M*n),
                degree_interior=polynomial_interior.degree())


def interior_from_polynomial(C, cs, n):
    inds = [(i,j) for i in range(n) for j in range(n)]
    data = {(a,b): sum((c/C.rat((v+1+C.M*a)*(v+1+C.M*b))
                        for v,c in enumerate(cs) if c != C.z), C.z)
            for a in range(2*n-1) for b in range(2*n-1)}
    return [[data[i+k,j+l] for k,l in inds] for i,j in inds]


def valuation(n, p):
    if not n:
        raise ValueError('zero has no finite valuation')
    n = abs(int(n)); v = 0
    while n % p == 0:
        n //= p; v += 1
    return v


def rational_mod(a, p, exponent):
    a = frac(a)
    if a.denominator % p == 0:
        raise ValueError('only p-adic unit denominators may be inverted')
    modulus = p**exponent
    return a.numerator*pow(a.denominator, -1, modulus) % modulus


def smith_profile(A, p, precision):
    """Sorted min(v_p(s_i),precision), including zero Smith factors at the cap.

    Generalizes the repository's two-layer unit-pivot/Schur algorithm.
    A zero residue at the cap is NOT asserted to have infinite valuation.
    """
    if not sp.isprime(p) or precision < 1:
        raise ValueError('p must be prime and precision positive')
    if not A or not A[0]:
        return []
    if any(len(row) != len(A[0]) for row in A):
        raise ValueError('ragged matrix')
    a = [[int(v) % (p**precision) for v in row] for row in A]
    result = []
    for depth in range(precision):
        mod = p**(precision-depth)
        rows, cols = len(a), len(a[0]); k = 0
        while k < min(rows,cols):
            pivot = next(((i,j) for i in range(k,rows) for j in range(k,cols)
                          if a[i][j] % p), None)
            if pivot is None:
                break
            i,j = pivot; a[k],a[i] = a[i],a[k]
            if j != k:
                for row in a:
                    row[k],row[j] = row[j],row[k]
            inv = pow(a[k][k],-1,mod)
            a[k] = [(v*inv) % mod for v in a[k]]
            for i in range(k+1,rows):
                c = a[i][k]
                if c:
                    a[i] = [(a[i][j]-c*a[k][j]) % mod for j in range(cols)]
            k += 1
        result.extend([depth]*k)
        if k == min(rows,cols):
            return result
        residual = [row[k:] for row in a[k:]]
        if any(v % p for row in residual for v in row):
            raise ArithmeticError('non-divisible Smith residual')
        a = [[v//p for v in row] for row in residual]
    return result + [precision]*min(len(a),len(a[0]))


@lru_cache(maxsize=8192)
def multiplication_coordinates(C, element):
    return tuple(tuple(frac(v) for v in row) for row in C.mulmat(element).tolist())


def regular_mod(C, H, p, precision, scale=0):
    rows, cols = len(H), len(H[0]); r = C.r
    out = [[0]*(r*cols) for _ in range(r*rows)]
    for i in range(rows):
        for j in range(cols):
            block = multiplication_coordinates(C,H[i][j])
            for u in range(r):
                for v in range(r):
                    out[r*i+u][r*j+v] = rational_mod(block[u][v]*p**scale,p,precision)
    return out


def high_prime_blocks(C, cs, n, p):
    """Exact first pole layer as 2n-1 Hankel blocks (repeated sizes recorded)."""
    T = len(cs) + 2*C.M*(n-1)
    if not sp.isprime(p) or 2*p <= T or p <= 2*C.M*(n-1):
        raise ValueError('prime is outside the proved single-pole interval')
    if any(v.denominator != 1 for a in cs for v in C.cs(a)):
        raise ValueError('polynomial coefficients must be integral')
    result = []
    for d in range(n):
        size = n-d
        H = [[cs[k] if 0 <= (k := p-1-C.M*(d+i+j)) < len(cs) else C.z
              for j in range(size)] for i in range(size)]
        result.append((1 if d == 0 else 2, H))
    return result


def retained_smith_lower(profile, field_degree, interior_size, boundary_size):
    """Uniform lower bound on the common integral determinant-ideal norm at p.

    For a common locally integral matrix scaling, retain the smallest
    degree*(interior_size-boundary_size) rational Smith exponents.
    A capped profile gives a lower bound, not an exact valuation.
    """
    k = field_degree*max(0,interior_size-boundary_size)
    if len(profile) != field_degree*interior_size:
        raise ValueError('profile dimension does not match the interior block')
    return sum(sorted(profile)[:k])


@lru_cache(maxsize=2048)
def weights_mod(m, p, precision):
    """All Rodrigues weights mod p^precision; every division is by a unit."""
    if m < 1 or precision < 1 or not sp.isprime(p):
        raise ValueError('invalid Rodrigues modular parameters')
    modulus = p**precision
    v, unit = 0, 1
    for k in range(1,m+1):  # binomial(4m,m), the weight a_0
        a,b = 3*m+k,k
        va,vb = valuation(a,p),valuation(b,p)
        v += va-vb
        unit = unit*(a//p**va)*pow(b//p**vb,-1,modulus) % modulus
    out = []
    for j in range(3*m+1):
        if v < 0:
            raise ArithmeticError('integral binomial weight acquired a pole')
        out.append(unit*p**v % modulus if v < precision else 0)
        if j == 3*m:
            break
        a,b = (3*m-j)*(4*m+j+1),(j+1)*(m+j+1)
        va,vb = valuation(a,p),valuation(b,p)
        v += va-vb
        unit = unit*(a//p**va)*pow(b//p**vb,-1,modulus) % modulus
    return tuple(out)


@lru_cache(maxsize=1024)
def normalizer_valuation(m, p):
    precision = 1
    while True:
        residue = sum(weights_mod(m,p,precision)) % (p**precision)
        if residue:
            return valuation(residue,p), precision
        precision *= 2  # Terminates since the exact A_m is a positive integer.


def rodrigues_local(C, q, m, p):
    """Exact exponent v_p(N d(b_m(q))), including ramified and higher layers.

    This is a finite-precision algorithm valid at every order. It is NOT
    claimed to be a bounded-state automaton as m varies.
    """
    check_direction(C,q)
    if m < 1 or not sp.isprime(p):
        raise ValueError('require m>=1 and p prime')
    T = 4*C.h*m+C.r
    e=0; pp=p
    while pp <= T:
        e += 1; pp *= p
    va, lifted_to = normalizer_valuation(m,p)
    precision = 2*e+va
    if precision == 0:
        return dict(exponent=0, precision=0, A_valuation=va,
                    A_lift_precision=lifted_to, profile=[0]*C.r, numerator=[0]*C.r)
    modulus = p**precision
    weights = weights_mod(m,p,precision)
    suffix = [0]*(3*m+2)
    for j in range(3*m,-1,-1):
        suffix[j] = (suffix[j+1]+weights[j]) % modulus
    U = [C.cs(C.U(q,k)) for k in range(C.M)]
    coords = [0]*C.r
    for k in range(1,T+1):
        j = max(0,(k-C.r+C.h-1)//C.h-m)
        vk = valuation(k,p); unit = k//p**vk
        scalar = suffix[j]*pow(p,2*(e-vk),modulus)*pow(unit*unit,-1,modulus) % modulus
        for i,z in enumerate(U[k % C.M]):
            if z.denominator != 1:
                raise ArithmeticError('U_q is not in the supplied integral basis')
            coords[i] = (coords[i]+scalar*z.numerator) % modulus
    element = sum((C.rat(v)*b for v,b in zip(coords,C.pows)),C.z)
    matrix = C.mulmat(element)
    profile = smith_profile(matrix.tolist(),p,precision)
    return dict(exponent=sum(precision-v for v in profile),precision=precision,
                A_valuation=va,A_lift_precision=lifted_to,profile=profile,numerator=coords)


def rodrigues_exact(C, q, m):
    """Independent rational oracle using the old partial-sum implementation."""
    check_direction(C,q)
    if m < 1:
        raise ValueError('m must be positive')
    weights = [comb(3*m,j)*comb(4*m+j,3*m) for j in range(3*m+1)]
    A = sum(weights); T=4*C.h*m+C.r
    _, S2 = partials(C,q,T)
    value = sum((C.rat(w)*S2[C.h*(m+j)+C.r] for j,w in enumerate(weights)),C.z)/C.rat(A)
    return value,A,T
