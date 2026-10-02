#!/usr/bin/env python3
"""Independent exact audit, without importing or running the author's checker.

1. Compute deleted Bloch determinants directly from twisted shift matrices.
2. Expand the original sine product in Q[X]/Phi_(2M), without cotangents,
   and compute its column rank.
3. Compute the full rational cotangent kernel directly in Q[X]/Phi_M,
   and test the unit-fiber consequence on every basis vector.
"""
from math import gcd
from time import perf_counter
import sympy as sp
from sympy.polys.matrices import DomainMatrix

X, lam = sp.symbols('X lam')


def w(z):
    return (z - z**-1)**4 * (z + z**-1)


def N(p, t):
    eps = (-1)**((p-1)//2)
    return eps*p*(1-t)**2 + sp.Rational(7*p*p-p**4, 6)*t*(1-t) + p**4*t


def check_bloch(p):
    E = sp.zeros(p)
    for j in range(p-1):
        E[j,j+1] = 1
    E[p-1,0] = lam
    B = 2*(E+E**-1)-3*(E**3+E**-3)+(E**5+E**-5)
    # Direct determinant, not an inverse/quotient-ring trace computation.
    minor = sp.factor(B[1:,1:].det(method='domain-ge'))
    expected = N(p, ((lam+lam**-1)/2)**2)/p
    assert sp.cancel(minor-expected) == 0
    assert sp.cancel(B.det(method='domain-ge')-w(lam)) == 0
    assert minor.subs(lam, 1) == p**3
    print(f'BLOCH p={p}: determinant={minor}; lambda=1 gives {p**3}', flush=True)


def cyclo_column(coefficients, modulus):
    poly = sp.Poly.from_dict({(j,): c for j,c in enumerate(coefficients) if c}, X, domain=sp.QQ)
    rem = poly.rem(modulus)
    return [rem.nth(j) for j in range(modulus.degree())]


def direct_original_column(M, a):
    # At zeta_(2M), this is 64 i times the ORIGINAL T_(M,a).
    c = [0]*(2*M)
    for r in range(1, M):
        for s, cs in [(2*a,1), (-2*a,-1)]:
            for t, ct in [(4,1),(2,-4),(0,6),(-2,-4),(-4,1)]:
                for u in [-1,1]:
                    c[((s+t+u)*r)%(2*M)] += cs*ct
    return c


def check_original_rank(M, all_upper=False):
    allowed = [a for a in range(1,(M+1)//2) if all_upper or gcd(a,M)==1]
    modulus = sp.Poly(sp.cyclotomic_poly(2*M, X), X, domain=sp.QQ)
    cols = [cyclo_column(direct_original_column(M,a),modulus) for a in allowed]
    mat = sp.Matrix.hstack(*map(sp.Matrix,cols))
    rank = DomainMatrix.from_Matrix(mat).convert_to(sp.QQ).rank()
    assert rank == len(allowed), (M, rank, len(allowed))
    print(f'ORIGINAL M={M}: exact rank {rank}/{len(allowed)}'+(' (all upper-half a)' if all_upper else ''), flush=True)


def cot_column(M, j, modulus):
    # i cot(pi*j/M)=-(zeta^j+1)/(zeta^j-1).
    # Derived by differentiating 1+z+...+z^(M-1) at a nonidentity Mth root:
    # sum(n*z^n,n=1..M-1)=M/(z-1).
    if j%M == 0:
        return [0]*modulus.degree()
    c = [sp.Rational(0)]*M
    c[0] = -1
    for n in range(1,M):
        c[(j*n)%M] -= sp.Rational(2*n,M)
    return cyclo_column(c,modulus)


def check_cot_kernel(M,p):
    modulus=sp.Poly(sp.cyclotomic_poly(M,X),X,domain=sp.QQ)
    D=[cot_column(M,j,modulus) for j in range(M)]
    A=sp.Matrix.hstack(*[2*sp.Matrix(D[j]) for j in range(1,(M+1)//2)])
    null=A.nullspace()
    expected=(M-1-int(sp.totient(M)))//2
    assert len(null)==expected
    L=M//p
    for hhalf in null:
        h=[0]*M
        for j,c in enumerate(hhalf,1):
            h[j]=c
            h[M-j]=-c
        assert all(h[(j+L)%M]==h[j] for j in range(M) if j%p)
    # Verify the actual distribution identity, including the zero fiber.
    for j in range(L):
        lhs=sum((sp.Matrix(D[j+t*L]) for t in range(p)),sp.zeros(modulus.degree(),1))
        rhs=p*sp.Matrix(D[(p*j)%M])
        assert lhs==rhs
    print(f'COT-KERNEL M={M}: dimension {len(null)}; every basis vector fiber-constant; distribution exact',flush=True)


def check_original_stencil_identity(M,a):
    mod=sp.Poly(sp.cyclotomic_poly(2*M,X),X,domain=sp.QQ)
    direct=sp.Matrix(cyclo_column(direct_original_column(M,a),mod))
    coeff=[0]*(2*M)
    for shift,c in [(-1,2),(1,2),(-3,-3),(3,-3),(-5,1),(5,1)]:
        for r in range(1,M):
            coeff[((2*a+shift)*r)%(2*M)] += 2*c
    assert direct==sp.Matrix(cyclo_column(coeff,mod))


def main():
    started=perf_counter()
    for p in [3,5,7,9,11,13,17,19,23,31]:
        check_bloch(p)
    for M in range(3,25):
        for a in range(1,(M+1)//2):
            check_original_stencil_identity(M,a)
    print('ORIGINAL-STENCIL identity: all upper-half indices, 3<=M<=24',flush=True)
    for M in [3,5,7,9,11,13,17,25,27,49,81,125]:
        check_original_rank(M)
    for M in [6,10,14,18,22,26,50,54,98,162,250]:
        check_original_rank(M)
    for M in [4,8,16,32,64,128]:
        check_original_rank(M,all_upper=True)
    for M,p in [(9,3),(25,5),(27,3),(49,7),(81,3),(125,5)]:
        check_cot_kernel(M,p)
    print(f'PASS: all independent exact checks ({perf_counter()-started:.2f} seconds)',flush=True)

if __name__=='__main__':
    main()
