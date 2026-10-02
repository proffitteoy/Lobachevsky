#!/usr/bin/env python3
"""Exact implementation regressions for the accompanying uniform proof.

No finite rank sweep is used. Fractions verify the corrected resolvent itself.
"""
from fractions import Fraction as F
from math import gcd
import json
from pathlib import Path


def apply_resolvent(h, prime):
    """Return (I-P_prime/prime)^(-1)h via exact finite orbit sums."""
    N = len(h)
    out = []
    for u in range(N):
        seen = {}
        orbit = []
        v = u
        while v not in seen:
            seen[v] = len(orbit)
            orbit.append(v)
            v = (prime * v) % N
        start = seen[v]
        period = len(orbit) - start
        prefix = sum((F(h[a], prime**i) for i, a in enumerate(orbit[:start])), F(0))
        cycle = sum((F(h[a], prime**i) for i, a in enumerate(orbit[start:], start)), F(0))
        out.append(prefix + cycle / (1 - F(1, prime**period)))
    assert all(out[u] - out[prime*u % N]/prime == h[u] for u in range(N))
    return out


def check_case(e, p, a, r, b):
    M = 2**e * p**a * r**b
    N, m = 2*M, M//2
    # Q has odd symmetry and support 2 mod4. Deliberately impose no odd-prime
    # primitive support: the stronger theorem permits these nonunit inputs.
    v = [((13*i*i+7*i+3) % 19)-9 for i in range(m)]
    q = [v[i]-v[(-i-1) % m] for i in range(m)]
    Q = [0]*N
    for i, c in enumerate(q):
        Q[4*i+2] = c
    assert all(Q[-i % N] == -Q[i] for i in range(N))
    stencil = {-5:1, -3:-3, -1:2, 1:2, 3:-3, 5:1}
    H = [sum(c*Q[(j-s) % N] for s,c in stencil.items()) for j in range(N)]
    d = [q[i]-q[(i-1) % m] for i in range(m)]
    H1 = [d[(i+1) % m]+3*d[i] for i in range(m)]
    H3 = [-3*d[(i+1) % m]-d[i] for i in range(m)]
    assert all(H[4*i+1] == H1[i] and H[4*i+3] == H3[i] for i in range(m))
    assert all(H[2*i % N] == 0 for i in range(N))
    D = max(map(abs,d))
    units = [u for u in range(N) if gcd(u,N) == 1]
    delta = max(abs(H[u]) for u in units)
    assert 2*D <= 5*delta
    assert max(map(abs,H)) <= 4*D
    RpH = apply_resolvent(H,p)
    RH = apply_resolvent(RpH,r)
    RrH = apply_resolvent(H,r)
    reversed_RH = apply_resolvent(RrH,p)
    assert RH == reversed_RH
    # Verify the full inverse, including all mixed terms, coefficientwise.
    A_RH = [RH[u]-RH[p*u % N]/p-RH[r*u % N]/r+RH[p*r*u % N]/(p*r) for u in range(N)]
    assert A_RH == H
    tau = F(p+r-1,(p-1)*(r-1))
    max_tail = max(abs(RH[u]-H[u]) for u in units)
    assert max_tail <= 4*tau*D
    covered = 10*tau < 1
    if covered and D:
        assert any(RH[u] != 0 for u in units)
    return dict(M=M, N=N, primes=[p,r], contraction_factor=str(10*tau),
                covered=covered, D=D, delta=delta,
                max_exact_tail=str(max_tail),
                mixed_resolvent_verified=True)


def check_uniform_local_algebra():
    # Exact inverse of the anchor channel system [[3,1],[-1,-3]].
    for x,y in [(F(1),F(0)), (F(0),F(1))]:
        h1,h3=3*x+y,-x-3*y
        assert (3*h1+h3)/8 == x
        assert -(h1+3*h3)/8 == y
    # Differences used when p|(4b+1), r|(4b-1). Each has no prime divisor >=5.
    differences = (2,4,6,4,6,8)
    for n in differences:
        while n % 2 == 0: n //= 2
        while n % 3 == 0: n //= 3
        assert n == 1
    for p,r in [(13,67),(17,31),(19,29),(23,29)]:
        tau=F(p+r-1,(p-1)*(r-1))
        assert 10*tau < 1
        assert (p-11)*(r-11) > 110
    return True


if __name__ == '__main__':
    result={'uniform_local_algebra':check_uniform_local_algebra(),
            'regressions':[check_case(2,5,1,7,1), check_case(1,17,1,31,1)],
            'scope':'Exact implementation regressions; the accompanying symbolic norm proof supplies uniformity.'}
    path=Path(__file__).with_name('check-results.json')
    path.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
