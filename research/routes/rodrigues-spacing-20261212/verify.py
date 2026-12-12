"""Bounded exact checks for the original Rodrigues tails. Python 3.12."""
from fractions import Fraction as Q
from math import comb, factorial, gcd, isqrt, prod
import json


def term(m, k):
    return comb(3*m, k-m)*comb(3*m+k, 3*m) if m <= k <= 4*m else 0


def state(m, a):
    terms = [term(m, k) for k in range(a, 4*m+1)]
    return sum(terms), sum(k*x for k, x in enumerate(terms, a)), terms[0]


def jump(m, a, s, start):
    """Unscaled F, L, t. Evaluate the direct rational jump, including its boundary."""
    f, l, t = start
    ff, ll = f, l
    y = Q(0)
    for j in range(1, 4*s+1):
        y = (2*l + (6*m+2*j)*f + Q(a*(a-m)*t, 4*m-a+j)
             - (j-1)*(7*m+j)*y) / ((3*m+j)*(4*m+j))
        c = Q((-1)**(j-1) * prod(7*m+j+i for i in range(1, 3*s+1))
              * prod(3*m+j-i for i in range(s)), factorial(j-1)*factorial(4*s-j))
        ff += c*y
        ll += c*((4*m+j)*y-f)
    ratio = Q(prod(3*m+a+i for i in range(1, 3*s+1))*prod(a-m-i for i in range(s)),
              prod(4*m-a+i for i in range(1, 4*s+1)))
    return ff, ll, t*ratio


def transfer_checks():
    count = 0
    for m in range(2, 17):
        for s in range(1, min(m, 6)+1):
            for a in range(m+s, 4*m+1):
                assert jump(m, a, s, state(m, a)) == state(m+s, a)
                count += 1

    basis = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    kappas = set()
    for h in range(2, 17):
        r = sum(gcd(n, 2*h) == 1 for n in range(1, h))
        for t in range(1, r+1):
            for p in range(h):
                if gcd(p, h) == 1:
                    kappas.add(Q((r-t*p) % h-r, h))
    assert 0 not in kappas
    matrices = minors = 0
    for a in sorted(kappas):
        for m in (24, 101):
            cols = basis
            rows = []
            for s in range(1, 9):
                cols = [jump(m+s-1, a, 1, v) for v in cols]
                direct = [jump(m, a, s, v) for v in basis]
                assert cols == direct
                matrices += 1
                _, u, v = (col[0] for col in direct)
                for x, y in rows:
                    assert x*v-y*u
                    minors += 1
                rows.append((u, v))
    return {"integer_cutoffs": count, "distinct_kappa": len(kappas),
            "rational_jump_matrices": matrices, "nonzero_observation_minors": minors}


def small_bands():
    """Check the actual endpoints, the lower M=4 two-source ratio and the p layer."""
    primes = [p for p in range(11, 1602) if all(p % i for i in range(2, isqrt(p)+1))]
    counts = {"4": [0, 0, 0], "8_t2": [0, 0]}
    for m in range(4, 201):
        for p in primes:
            if p <= 2*m+1 or p > 8*m+1:
                continue
            a = (p-1)//2
            x = term(m, a)
            if 3*p <= 8*m+1:
                assert x % p and (term(m, a+p)-2*x) % p == 0
                counts["4"][0] += 1
            elif p <= 6*m:
                assert x % p == 0 and x % (p*p)
                counts["4"][1] += 1
            else:
                assert x % p
                counts["4"][2] += 1
            if 3*p > 16*m+2:
                assert (x % p == 0) == (p <= 6*m) and x % (p*p)
                counts["8_t2"][int(p > 6*m)] += 1
    return counts


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    print(json.dumps({"transfer": transfer_checks(), "boundary": small_bands()}, indent=2))
