"""Independent exact-arithmetic checks for the rational-product bridge.

These checks audit formulas and factors. They are not proofs of independence.
Only Python's standard library is used.
"""

from collections import defaultdict
from decimal import Decimal, localcontext
from fractions import Fraction
from math import comb, gcd, log
import json


def indices(N):
    return [a for a in range(1, (N + 1) // 2) if gcd(a, N) == 1]


def factor(n):
    out = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def valuations(N, q, M):
    out = defaultdict(int)
    for a, qa in q.items():
        for n in range(M):
            for z, sign in [(N*n + N-a, 1), (N*n+a, -1)]:
                for p, e in factor(z).items():
                    out[p] += sign * qa * z * e
        for p, e in factor(N*M).items():
            out[p] -= qa * (N-2*a) * M * e
    return {p: e for p, e in out.items() if e}


def dec(fr):
    fr = Fraction(fr)
    return Decimal(fr.numerator) / Decimal(fr.denominator)


def xlogx(x):
    return x*x.ln() if x else Decimal(0)


def block(x, n):
    x = dec(x)
    n = Decimal(n)
    delta = 1 - 2*x
    return (xlogx(n+1-x) - xlogx(n+x)
            + delta*(xlogx(n)-xlogx(n+1)))


def block_series(x, n, terms=100):
    x = dec(x)
    delta = 1 - 2*x
    m = Decimal(2*n+1)
    return delta/2*sum((1-delta**(2*j)) /
                       (Decimal(j*(2*j+1))*m**(2*j))
                       for j in range(1, terms+1))


def bernoullis(n):
    vals = [Fraction(1)]
    for m in range(1, n+1):
        vals.append(-sum(Fraction(comb(m+1, k))*vals[k]
                         for k in range(m))/(m+1))
    return vals


def bern_poly(k, x, numbers):
    return sum(Fraction(comb(k, j))*numbers[j]*x**(k-j)
               for j in range(k+1))


def main():
    counts = {"prime_valuations": 0, "height_bounds": 0,
              "moment_triangularity": 0, "log_identities": 0,
              "block_series": 0, "bernoulli_laplace": 0,
              "scaled_prime_valuations": 0}
    samples = []
    bs = bernoullis(65)
    with localcontext() as ctx:
        ctx.prec = 85
        for N in range(3, 32):
            S = indices(N)
            q = {a: (-1)**i*(i+1) for i, a in enumerate(S)}
            for a in S:
                x = Fraction(a, N)
                d = dec(1-2*x)
                for n in (1, 3, 9):
                    assert abs(block(x,n)-block_series(x,n)) < Decimal('1e-70')
                    counts["block_series"] += 1
                tt = Decimal('0.01')
                def sinh(t):
                    return (t.exp()-(-t).exp())/2
                actual = d-sinh(d*tt/2)/sinh(tt/2)
                series = sum(2*dec(bern_poly(2*m+1,x,bs))*tt**(2*m)/
                             Decimal(__import__('math').factorial(2*m+1))
                             for m in range(1, 12))
                assert abs(actual-series) < Decimal('1e-64')
                counts["bernoulli_laplace"] += 1
            for M in (3, 7, 20):
                X = N*M
                vals = valuations(N, q, M)
                for p in range(X//2+1, X):
                    if factor(p) != {p:1}:
                        continue
                    expected = 0
                    for a,qa in q.items():
                        if p % N == a:
                            expected = -qa*p
                        if p % N == N-a:
                            expected = qa*p
                    assert vals.get(p,0) == expected
                    counts["prime_valuations"] += 1
                loga = sum(e*log(p) for p,e in vals.items() if e>0)
                logb = sum(-e*log(p) for p,e in vals.items() if e<0)
                psi = sum(log(p) for p in range(2,X+1)
                          if factor(p)=={p:1}
                          for k in range(1, X.bit_length()) if p**k <= X)
                bound = sum(abs(v) for v in q.values())*X*(psi+log(X))
                assert max(loga,logb) <= bound
                counts["height_bounds"] += 1
                logr = sum(Decimal(e)*Decimal(p).ln() for p,e in vals.items())
                prefix = N*sum(qa*block(Fraction(a,N),n)
                               for a,qa in q.items() for n in range(M))
                assert abs(logr-prefix) < Decimal('1e-70')
                counts["log_identities"] += 1
                if N in (5,12,24) and M==20:
                    samples.append({"N":N,"M":M,"q":q,
                                    "log_numerator":loga,"log_denominator":logb,
                                    "prime_lower_asymptotic_coefficient":
                                    3*N*N*sum(abs(v) for v in q.values())/(8*2*len(S)),
                                    "log_R":str(logr)})
            # Canonical moment-annihilating direction with exact Fractions.
            zs = {a: Fraction((N-2*a)**2,N*N) for a in S}
            canonical = {}
            for a in S:
                d = Fraction(N-2*a,N)
                product = Fraction(1)
                for b in S:
                    if b != a:
                        product *= zs[a]-zs[b]
                canonical[a] = 1/(d*(1-zs[a])*product)
            r = len(S)
            for j in range(1,r):
                assert sum(canonical[a]*Fraction(N-2*a,N)*(1-zs[a]**j)
                           for a in S) == 0
                assert sum(canonical[a]*bern_poly(2*j+1,Fraction(a,N),bs)
                           for a in S) == 0
            mj = sum(canonical[a]*Fraction(N-2*a,N)*(1-zs[a]**r) for a in S)
            bj = sum(canonical[a]*bern_poly(2*r+1,Fraction(a,N),bs) for a in S)
            assert mj != 0 and bj == mj/Fraction(2**(2*r+1))
            counts["moment_triangularity"] += 1
            scales,weights = (1,2,3),(3,-3,1)
            M = 9
            merged = defaultdict(int)
            for c,k in zip(scales,weights):
                for p,e in valuations(N,q,c*M).items():
                    merged[p] += k*e
            X = N*M
            for p in range(2*X+1,3*X):
                if factor(p) != {p:1}:
                    continue
                expected = sum(-qa*p if p%N==a else qa*p if p%N==N-a else 0
                               for a,qa in q.items())
                assert merged.get(p,0) == expected
                counts["scaled_prime_valuations"] += 1
    print(json.dumps({"status":"all_passed", "checks":counts,
                      "samples":samples},ensure_ascii=False,indent=2))


if __name__ == '__main__':
    main()
