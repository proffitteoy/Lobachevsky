"""Exact independent Rodrigues checks; Python standard library only.

The finite checks validate formulas, never asymptotic or independence claims.
Coefficients use the power basis of theta=zeta_M+zeta_M**(-1).
"""
from fractions import Fraction as F
from functools import lru_cache
from math import comb, gcd, lcm
from itertools import combinations
from pathlib import Path
import json


def trim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def divide_monic(a, b):
    a = trim(a)
    b = trim(b)
    q = [0] * max(1, len(a) - len(b) + 1)
    while len(a) >= len(b) and any(a):
        j = len(a) - len(b)
        t = a[-1]
        q[j] = t
        for k, c in enumerate(b):
            a[j+k] -= t*c
        a = trim(a)
    return trim(q), trim(a)


@lru_cache(None)
def cyclotomic(M):
    a = [-1] + [0]*(M-1) + [1]
    for d in range(1, M):
        if M % d == 0:
            a, rem = divide_monic(a, cyclotomic(d))
            assert rem == [0]
    return tuple(a)


@lru_cache(None)
def real_cyclotomic(M):
    ph = cyclotomic(M)
    r = (len(ph)-1)//2
    a = list(ph)
    psi = [0]*(r+1)
    for k in range(r, -1, -1):
        c = a[r+k]
        psi[k] = c
        for j in range(k+1):
            a[r+k-2*j] -= c*comb(k, j)
    assert not any(a)
    assert psi[-1] == 1
    return tuple(psi)


class RealField:
    def __init__(self, M):
        self.M = M
        self.poly = real_cyclotomic(M)
        self.r = len(self.poly)-1
        self.zero = [0]*self.r
        self.one = [1]+[0]*(self.r-1)
        self.u = [self.zero, self.one]
        for k in range(1, M):
            xu = self.reduce([0]+self.u[-1])
            self.u.append([x-y for x, y in zip(xu, self.u[-2])])
        assert self.u[M] == self.zero
        for k in range(1, M):
            assert self.u[M-k] == [-x for x in self.u[k]]

    def reduce(self, a):
        a = list(a)
        while len(a) > self.r:
            c = a.pop()
            j = len(a)-self.r
            for k in range(self.r):
                a[j+k] -= c*self.poly[k]
        return a+[0]*(self.r-len(a))

    def multiply(self, a, b):
        c = [0]*(2*self.r-1)
        for i, ai in enumerate(a):
            for j, bj in enumerate(b):
                c[i+j] += ai*bj
        return self.reduce(c)

    def mult_matrix(self, a):
        cols = [self.reduce([0]*j+list(a)) for j in range(self.r)]
        return [list(row) for row in zip(*cols)]


def determinant(A):
    A = [list(row) for row in A]
    n = len(A)
    sign, prev = 1, 1
    for k in range(n-1):
        if A[k][k] == 0:
            j = next((j for j in range(k+1, n) if A[j][k]), None)
            if j is None:
                return 0
            A[k], A[j] = A[j], A[k]
            sign = -sign
        pivot = A[k][k]
        for i in range(k+1, n):
            for j in range(k+1, n):
                val = A[i][j]*pivot - A[i][k]*A[k][j]
                assert val % prev == 0
                A[i][j] = val//prev
            A[i][k] = 0
        prev = pivot
    return sign*A[-1][-1]


def weights(n, L):
    return [comb(n, j)*comb(n+L+j, n) for j in range(n+1)]


def scaled_columns(C, m, shift=None):
    M, r = C.M, C.r
    h = M//2
    if shift is None:
        shift = r
    aw = weights(3*m, m)
    A = sum(aw)
    T = 4*h*m+shift
    L = lcm(*range(1, T+1))
    d = L*L
    tails = [0]*(3*m+2)
    for j in range(3*m, -1, -1):
        tails[j] = tails[j+1]+aw[j]
    I = [a for a in range(1, h) if gcd(a, M) == 1]
    cols = []
    for a in I:
        v = [0]*r
        for k in range(1, T+1):
            J = max(0, (k-shift+h-1)//h-m)
            factor = (L//k)**2*tails[J]
            for j, c in enumerate(C.u[(a*k)%M]):
                v[j] += c*factor
        cols.append(v)
    return A, d, cols


def direct_column(C, m, a, shift=None):
    r, h = C.r, C.M//2
    if shift is None:
        shift = r
    aw = weights(3*m, m)
    v = [F(0)]*r
    for j, w in enumerate(aw):
        partial = [F(0)]*r
        for k in range(1, h*(m+j)+shift+1):
            for t, c in enumerate(C.u[(a*k)%C.M]):
                partial[t] += F(c, k*k)
        for t in range(r):
            v[t] += w*partial[t]
    return v


def smith_diagonal(A):
    A = [list(row) for row in A]
    n = len(A)
    for k in range(n):
        positions = [(i,j) for i in range(k,n) for j in range(k,n) if A[i][j]]
        if not positions:
            break
        i,j = min(positions, key=lambda ij: abs(A[ij[0]][ij[1]]))
        A[k],A[i] = A[i],A[k]
        for row in A:
            row[k],row[j] = row[j],row[k]
        while True:
            changed = False
            for i in range(k+1,n):
                if A[i][k]:
                    q = A[i][k]//A[k][k]
                    A[i] = [x-q*y for x,y in zip(A[i],A[k])]
                    if A[i][k]:
                        A[k],A[i] = A[i],A[k]
                    changed = True
                    break
            if changed:
                continue
            for j in range(k+1,n):
                if A[k][j]:
                    q = A[k][j]//A[k][k]
                    for row in A:
                        row[j] -= q*row[k]
                    if A[k][j]:
                        for row in A:
                            row[k],row[j] = row[j],row[k]
                    changed = True
                    break
            if changed:
                continue
            bad = next(((i,j) for i in range(k+1,n) for j in range(k+1,n)
                        if A[i][j] % A[k][k]), None)
            if bad is None:
                break
            i,j = bad
            A[k] = [x+y for x,y in zip(A[k],A[i])]
        if A[k][k] < 0:
            A[k] = [-x for x in A[k]]
    ans = [A[i][i] for i in range(n)]
    assert all(not A[i][j] for i in range(n) for j in range(n) if i != j)
    assert all(ans[i] == 0 or ans[i+1] % ans[i] == 0 for i in range(n-1))
    return ans


def denominator_norm(C, v, D):
    sd = smith_diagonal(C.mult_matrix(v))
    ans = 1
    for s in sd:
        ans *= D//gcd(D, s)
    return ans


def D_certificate(n, L, s):
    p, dp = F(1), F(0)
    S = F(1, 2**n)
    T = F(0)
    for j in range(1,n+1):
        dp, p = dp*(j-s)/j-p/j, p*(j-s)/j
        S += F(2**j,2**n)*abs(p)
        T += F(2**j,2**n)*abs(dp)
    beta, H = F(1), F(0)
    for j in range(n+1):
        beta /= L+s+j
        H += 1/(L+s+j)
    for j in range(1,n+1):
        beta *= j
    return beta*(S*H+T)


def delta(C,m):
    h,r,M=C.M//2,C.r,C.M
    A=sum(weights(3*m,m))
    return F(M,4*h*h*A)*sum(D_certificate(3*m,m,F(k,h))
                          for k in range(r+1,r+h+1) if k%h)


def run():
    counts = {"matrix_cases":0,"direct_coefficient_checks":0,
              "weight_cases":0,"smith_minor_checks":0,
              "normalization_cases":0}
    matrices=[]
    for M in [4,6,8,10,12,14,16,18,20,24,30,32]:
        C=RealField(M)
        I=[a for a in range(1,M//2) if gcd(a,M)==1]
        assert len(I)==C.r
        for m in [1,2,3]:
            A,D,cols=scaled_columns(C,m)
            mat=[list(row) for row in zip(*cols)]
            det=determinant(mat)
            assert det != 0
            counts["matrix_cases"]+=1
            matrices.append({"M":M,"m":m,"r":C.r,
                             "theta_polynomial":C.poly,
                             "scaled_determinant":str(det),"scale":str(A*D)})
            if m <= 2:
                for a,v in zip(I,cols):
                    direct=direct_column(C,m,a)
                    assert direct==[F(x,D) for x in v]
                    counts["direct_coefficient_checks"]+=C.r
            if C.r <= 4:
                q=[1]+[-2]+[1]*(C.r-2) if C.r >= 2 else [1]
                v=[sum(q[j]*cols[j][i] for j in range(C.r)) for i in range(C.r)]
                den_B=denominator_norm(C,v,D)
                den_b=denominator_norm(C,v,A*D)
                raw_num=abs(determinant(C.mult_matrix(v)))*den_B
                assert raw_num % D**C.r == 0
                N_num=raw_num//D**C.r
                content=den_B*A**C.r//den_b
                assert den_B*A**C.r == den_b*content
                assert content >= 1 and N_num%content==0
                counts["normalization_cases"]+=1
    for n in range(1,21):
        for L in range(0,21):
            aw=weights(n,L)
            assert sum((-1)**j*w for j,w in enumerate(aw))==(-1)**n
            assert gcd(*aw)==1
            assert sum(aw)%2==1
            assert sum(aw)>=2**n*comb(n+L,n)
            assert sum(aw)*comb(n+L,n)<=8**(n+L)
            counts["weight_cases"]+=1
    for M in [8,10,12,18]:
        C=RealField(M)
        for k in range(1,7):
            v=[k+2*i+(-1)**i for i in range(C.r)]
            mat=C.mult_matrix(v)
            sd=smith_diagonal(mat)
            for size in range(1,C.r+1):
                g=0
                for rows in combinations(range(C.r),size):
                    for cs in combinations(range(C.r),size):
                        sub=[[mat[i][j] for j in cs] for i in rows]
                        g=gcd(g,abs(determinant(sub)))
                product=1
                for s in sd[:size]:product*=s
                assert product==g
                counts["smith_minor_checks"]+=1
    assert F(20,9)*sum(F(w,129)/F(1+j-F(1,3)) for j,w in enumerate([4,30,60,35]))==F(1370,1419)
    output={"source_commit":"c1415b65b05e3f5e670587fd0ad5226419b377ad",
            "status":"finite_exact_verification_only_conjecture_unproved",
            "counts":counts,"matrices":matrices}
    path=Path(__file__).with_name('rodrigues_exact_results.json')
    path.write_text(json.dumps(output,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({"status":"passed","counts":counts,"output":str(path)},ensure_ascii=False))


if __name__=='__main__':
    run()
