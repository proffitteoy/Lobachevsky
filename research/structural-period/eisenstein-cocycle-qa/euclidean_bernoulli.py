"""Exact Euclidean Bernoulli sums. No floating-point or C-term scan."""
from fractions import Fraction as Q
from functools import lru_cache

@lru_cache(None)
def moments(n, a, b, m):
    """sum y, sum k*y, sum y*y; y=floor((a*k+b)/m), 0<=k<n."""
    assert n >= 0 and m > 0 and a >= 0 and b >= 0
    if not n:
        return (0, 0, 0)
    qa, ar = divmod(a, m)
    qb, br = divmod(b, m)
    s1 = n*(n-1)//2
    s2 = n*(n-1)*(2*n-1)//6
    if ar == 0:
        base = (0, 0, 0)
    else:
        ymax = (ar*(n-1)+br)//m
        if ymax == 0:
            base = (0, 0, 0)
        else:
            z0, z1, z2 = moments(ymax, m, m-br+ar-1, ar)
            base = (n*ymax-z0, ymax*s1-(z2-z0)//2,
                    n*ymax*ymax-2*z1-z0)
    f0, f1, f2 = base
    return (qa*s1+qb*n+f0,
            qa*s2+qb*s1+f1,
            qa*qa*s2+2*qa*qb*s1+qb*qb*n+2*qa*f1+2*qb*f0+f2)

def alternating(n, inv_a, C):
    """H=sum(-1)^k B1(inv_a*k/C), K=sum(-1)^k k B1(...). n positive even."""
    assert n > 0 and n % 2 == 0 and C % 2 == 0 and inv_a % 2
    e0, e1, _ = moments(n//2, inv_a, 0, C//2)
    o0, o1, _ = moments(n//2, inv_a, (inv_a-1)//2, C//2)
    H = -Q(inv_a*n, 2*C)-e0+o0+Q(1, 2)
    K = -Q(inv_a*n*(n-1), 2*C)-2*e1+2*o1+o0+Q(n, 4)
    return H, K

def bernoulli_column(M, C, inv_a, j):
    assert C % (4*M) == 0 and 0 < 2*j < M
    A = C*j//M
    B = C-A
    HC, KC = alternating(C, inv_a, C)
    HA, KA = alternating(A, inv_a, C)
    HB, KB = alternating(B, inv_a, C)
    return ((Q(4*j, M)-2)*KC+2*(KB-KA+(B-A)*HC+A*HA-B*HB))/C

def blind_matrix(M, d):
    from math import gcd
    N = 4*M
    assert d > 0 and gcd(d, N) == 1
    C = 4*N*d**3
    D = 1+2*N*d
    A = 1-2*N*d+4*N*N*d*d
    assert (A*D-1) % C == 0
    inds = [j for j in range(1, (M+1)//2) if gcd(j, M) == 1]
    return inds, [[bernoulli_column(M, C, inv, j) for j in inds]
                  for inv in (D, A)]
