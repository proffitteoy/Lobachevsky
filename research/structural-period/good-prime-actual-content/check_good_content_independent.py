#!/usr/bin/env python3
"""Independent stdlib exact audit. No author code imported or executed here."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import permutations
from math import comb, factorial, gcd, lcm
from collections import Counter
import json


def trim(a):
    a = list(a)
    while len(a) > 1 and not a[-1]:
        a.pop()
    return a


def add(a, b):
    r = [F(0)] * max(len(a), len(b))
    for i, x in enumerate(a): r[i] += x
    for i, x in enumerate(b): r[i] += x
    return trim(r)


def mul(a, b):
    r = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i+j] += x*y
    return trim(r)


def scale(a, x):
    return trim([v*x for v in a])


def divrem(a, b):
    r = list(map(F, trim(a)))
    q = [F(0)] * max(1, len(r)-len(b)+1)
    while r != [0] and len(r) >= len(b):
        j, z = len(r)-len(b), r[-1]/b[-1]
        q[j] += z
        for i, x in enumerate(b): r[i+j] -= z*x
        r = trim(r)
    return trim(q), r


def ev(a, x):
    r = F(0)
    for v in reversed(a): r = r*x+v
    return r


def derivative(a):
    return [i*a[i] for i in range(1, len(a))] or [F(0)]


def differences(a, start=0):
    row = [ev(a, start+j) for j in range(len(a))]
    out = []
    while row:
        out.append(row[0])
        row = [b-a for a, b in zip(row, row[1:])]
    return out


def integral_valued(a):
    return all(x.denominator == 1 for x in differences(a))


def bino_poly(n):
    a = [F(1)]
    for j in range(n): a = mul(a, [-j, 1])
    return scale(a, F(1, factorial(n)))


def lc(n):
    r = 1
    for i in range(1, n+1): r = lcm(r, i)
    return r


def vp(a, p):
    a = F(a)
    if not a: return 10**9
    n, d, v = abs(a.numerator), a.denominator, 0
    while n % p == 0: n //= p; v += 1
    while d % p == 0: d //= p; v -= 1
    return v


def ell(n, p):
    r = 0
    while n >= p: n //= p; r += 1
    return r


def primes_to(n):
    return [p for p in range(2, n+1) if all(p%d for d in range(2, int(p**0.5)+1))]


@lru_cache(None)
def phi_poly(m):
    a = [-1] + [0]*(m-1) + [1]
    for d in range(1, m):
        if m % d == 0:
            a, r = divrem(a, phi_poly(d))
            assert r == [0]
    return tuple(a)


class Field:
    def __init__(self, m):
        self.m, self.phi = m, phi_poly(m)
        self.n = len(self.phi)-1
        self.zero, self.one = self.elem([]), self.elem([1])
        self.z = self.elem([0, 1])
        self.powers = [self.one]
        for _ in range(1, m): self.powers.append(self.times(self.powers[-1], self.z))
    def elem(self, a):
        if not a: return (F(0),)*self.n
        r = divrem(a, self.phi)[1]
        return tuple(r+[F(0)]*(self.n-len(r)))
    def plus(self, a, b): return tuple(x+y for x, y in zip(a, b))
    def scaled(self, a, s): return tuple(x*s for x in a)
    def times(self, a, b): return self.elem(mul(a, b))
    def summation(self, seq):
        out = self.zero
        for a in seq: out = self.plus(out, a)
        return out
    def determinant(self, mat):
        out, h = self.zero, len(mat)
        for pi in permutations(range(h)):
            z = self.one
            for i in range(h): z = self.times(z, mat[i][pi[i]])
            sign = (-1)**sum(pi[i]>pi[j] for i in range(h) for j in range(i+1,h))
            out = self.plus(out, self.scaled(z, sign))
        return out


def cv(a, p): return min(vp(x,p) for x in a)


@lru_cache(None)
def bernoullis(n):
    a = [F(1)]
    for k in range(1, n+1):
        a.append(-sum(F(comb(k+1,j))*a[j] for j in range(k))/(k+1))
    return tuple(a)


def bernpoly(n, x):
    B = bernoullis(n)
    return sum(comb(n,j)*B[j]*x**(n-j) for j in range(n+1))


def nodepoly(M, n):
    a = [F(1)]
    for k in range(1,n+1): a = mul(a, [(M*k)**2,1])
    return a


def infinity_quotient(a, b):
    """Independent reverse-series method, including the t^-1 coefficient."""
    degree = len(a)-len(b)
    aa, bb = list(reversed(a)), list(reversed(b))
    out = []
    for k in range(max(0,degree+2)):
        z = (aa[k] if k < len(aa) else 0)
        z -= sum(bb[j]*out[k-j] for j in range(1,min(k,len(bb)-1)+1))
        out.append(z/bb[0])
    Q = list(reversed(out[:degree+1])) if degree >= 0 else [F(0)]
    return Q, (out[degree+1] if degree >= -1 else F(0))


counts = Counter()
maxima = dict(M=0, T=0, polynomial_degree=0)

# General integer-valued quotient lemma: verify every Newton coefficient of
# the normalized quotient and of its normalized derivative, not sample values.
for degree in range(0,19):
    for variant in range(3):
        C = (variant+1)*factorial(3)
        W = [F(0)]
        for k in range(degree+1):
            W = add(W, scale(bino_poly(k), C*((k*7+variant*5)%13-6)))
        for s in range(1,degree+3):
            b = -s//2-variant
            P = [F(1)]
            for j in range(s): P = mul(P, [-b-j,1])
            Q, R = divrem(W,P)
            normalized = scale(Q,F(factorial(s)*lc(degree),C))
            assert integral_valued(normalized)
            counts['general_quotient_newton_certificates'] += 1
            assert integral_valued(scale(derivative(normalized),lc(max(0,len(Q)-1))))
            counts['general_derivative_newton_certificates'] += 1
            assert add(mul(P,Q),R) == trim(W)
            counts['general_division_identities'] += 1

M_values = [3,4,5,6,7,8,9,10,12,15,16,18,20,21,24,30]
parameters = [(0,1,0),(0,2,0),(0,3,0),(0,4,1),(1,1,0),(1,2,2),
              (1,3,0),(1,4,3),(2,2,0),(2,3,2),(3,3,1)]
directions = []
for M in M_values:
    fld = Field(M)
    primitive = [a for a in range(1,(M+1)//2) if gcd(a,M)==1]
    qs = [{primitive[0]:1}]
    if len(primitive)>1: qs += [{primitive[0]:1,primitive[-1]:-2}]
    if len(primitive)>2: qs += [{a:(a%5)-2 or 1 for a in primitive}]
    cosine = fld.plus(fld.powers[1],fld.powers[-1])
    sins = [fld.zero, fld.one]
    for k in range(1,M):
        sins.append(fld.plus(fld.times(cosine,sins[-1]),fld.scaled(sins[-2],-1)))
    for q in qs:
        directions.append({'M':M,'q':q})
        c = [fld.summation(fld.scaled(sins[(a*k)%M],v) for a,v in q.items()) for k in range(M)]
        assert c[0] == fld.zero
        for k in range(M):
            assert c[(-k)%M] == fld.scaled(c[k],-1)
        moments = [fld.scaled(fld.summation(fld.scaled(c[b],bernpoly(2*e+1,F(b,M)))
                                           for b in range(M)),(-1)**(e+1)*M**(2*e)) for e in range(28)]
        H, z = [fld.zero], fld.zero
        for k in range(1,M*7+1):
            z = fld.plus(z,fld.scaled(c[k%M],F(1,k*k)))
            if k%M == 0: H.append(z)
        for N,h,d in parameters:
            J = N+h
            T = max(M*J,2*d+4*h+12*N-3,1)
            maxima['M'] = max(maxima['M'],M)
            maxima['T'] = max(maxima['T'],T)
            good = [p for p in primes_to(T+7) if M%p]
            D = nodepoly(M,J)
            base = [F(1)]
            for _ in range(6): base = mul(base,nodepoly(M,N))
            transformed = [[None]*h for _ in range(h)]
            original = [[None]*h for _ in range(h)]
            Bs = [[None]*h for _ in range(h)]
            for i in range(h):
                for j in range(i,h):
                    numerator = [F(0)]*d+mul(mul(base,nodepoly(M,i)),nodepoly(M,j))
                    Q,R = divrem(numerator,D)
                    E, C = d+6*N+i+j, factorial(N)**12*factorial(i)**2*factorial(j)**2
                    maxima['polynomial_degree'] = max(maxima['polynomial_degree'],E)
                    poly = fld.summation(fld.scaled(moments[e],v) for e,v in enumerate(Q))
                    tail, recon, sumrho = fld.zero, mul(Q,D), F(0)
                    for k in range(1,J+1):
                        s = -(M*k)**2
                        divisor = (-1)**(k-1)*M**(2*J-2)*F(factorial(J-k)*factorial(J+k),2*k*k)
                        assert divisor == ev(derivative(D),s)
                        assert F(M**(2*J-2)*factorial(2*J),divisor).denominator == 1
                        counts['residue_denominator_identities'] += 1
                        rho = ev(numerator,s)/divisor
                        summand, remainder = divrem(D,[-s,1])
                        assert remainder == [0]
                        recon = add(recon,scale(summand,rho))
                        tail = fld.plus(tail,fld.scaled(H[k],-rho))
                        sumrho += rho
                    assert recon == trim(numerator)
                    counts['complete_partial_fraction_identities'] += 1
                    val = fld.plus(poly,tail)
                    transformed[i][j] = transformed[j][i] = val
                    rr = E-J
                    DD = 2*E+1
                    substitute = [F(0)]*(2*(len(Q)-1)+1)
                    for e,v in enumerate(Q): substitute[2*e] = v*(-M*M)**e
                    Kfactor = F(factorial(2*J+1)*lc(DD),C)
                    # Include M^(2J) exactly as in the quotient identity.
                    normalized = scale(substitute,Kfactor*M**(2*J))
                    assert integral_valued(normalized)
                    counts['square_quotient_newton_certificates'] += 1
                    G = [F(0)]+normalized
                    assert integral_valued(scale(derivative(G),lc(max(1,len(G)-1))))
                    counts['square_derivative_newton_certificates'] += 1
                    for p in good:
                        common = vp(C,p)
                        if rr >= 0:
                            assert cv(poly,p) >= common-vp(factorial(2*J+1),p)-ell(DD,p)-ell(2*rr+1,p)
                        else: assert poly == fld.zero
                        counts['polynomial_actual_local_bounds'] += 1
                        assert cv(tail,p) >= common-vp(factorial(2*J),p)-2*ell(M*J,p)
                        counts['pole_actual_local_bounds'] += 1
                        assert cv(val,p) >= common-vp(factorial(2*J+1),p)-2*ell(T,p)
                        counts['actual_entry_local_bounds'] += 1
            for ij in range(2*h-1):
                numerator = [F(0)]*(d+ij)+base
                QQ,beta = infinity_quotient(numerator,D)
                total = fld.summation(fld.scaled(moments[e],v) for e,v in enumerate(QQ))
                for k in range(1,J+1):
                    s = -(M*k)**2
                    rho = ev(numerator,s)/ev(derivative(D),s)
                    total = fld.plus(total,fld.scaled(H[k],-rho))
                for i in range(h):
                    j = ij-i
                    if 0 <= j < h:
                        original[i][j], Bs[i][j] = total, fld.scaled(fld.one,beta)
            determinant = fld.determinant(transformed)
            assert determinant == fld.determinant(original)
            counts['unimodular_determinant_equalities'] += 1
            exact_bdet = F((-1)**(h*(h-1)//2))
            for k in range(N+1,J+1):
                s = -(M*k)**2
                exact_bdet *= s**d * ev(nodepoly(M,N),s)**5
            assert fld.determinant(Bs) == fld.scaled(fld.one,exact_bdet)
            counts['full_rank_period_determinants'] += 1
            for p in good:
                bound = (12*h*vp(factorial(N),p)+4*sum(vp(factorial(i),p) for i in range(h))
                         -h*vp(factorial(2*J+1),p)-2*h*ell(T,p))
                assert cv(determinant,p) >= bound
                counts['determinant_local_bounds'] += 1
                if p == 2: counts['good_prime_two_determinant_bounds'] += 1
            S = F(factorial(N)**(12*h),factorial(2*J+1)**h*lc(T)**(2*h))
            for i in range(h): S *= factorial(i)**4
            Sgood, cond = S, 1
            r0 = d+5*N-h
            for p in primes_to(M):
                if M%p: continue
                a, m = 0,M
                while m%p == 0: a += 1; m //= p
                Sgood /= F(p)**vp(S,p)
                if m == 1:
                    beta = min(-a+(a-1)*min(0,2*r0+1),-2*a+1)
                else:
                    fiber = [0]*m
                    for k,v in q.items(): fiber[k%m] += v; fiber[-k%m] -= v
                    if not any(fiber): beta = 2*(a-1)*min(r0,0)
                    else: beta = min(2*a*r0-vp(factorial(2*J),p)-2*ell(m*J,p),2*(a-1)*min(r0,0))
                cond *= p**max(0,-h*beta)
            cleared = fld.scaled(determinant,F(cond)/Sgood)
            assert all(x.denominator == 1 for x in cleared)
            counts['global_integrality_power_basis'] += 1
            # Exact h-dependent row/column scaling, tested on actual constants.
            if N == 0 and h <= 2:
                normalized = [[fld.scaled(original[i][j],F(M*h)**(-2*(d+5*N-h+i+j+1)))
                               for j in range(h)] for i in range(h)]
                assert fld.determinant(normalized) == fld.scaled(determinant,F(M*h)**(-2*h*(d+5*N)))
                counts['exact_actual_determinant_scalings'] += 1

print(json.dumps({'status':'passed','counts':dict(sorted(counts.items())),
                  'directions':directions,'parameters':parameters,'maxima':maxima,
                  'method':'Independent Fraction and cyclotomic integral power basis; exact Newton coefficient tests, long division versus reverse Laurent division, full principal parts, all finite-place clearing.',
                  'limitations':['Finite exact QA is not a proof of all parameters.',
                                 'Power-basis coefficient valuations certify the stated integer lower bounds at every place; no individual ramified valuation is asserted.',
                                 'No numerical real periods, no p-adic identification of a real zero, no analytic rate or negative budget proved.']},ensure_ascii=False,indent=2))
