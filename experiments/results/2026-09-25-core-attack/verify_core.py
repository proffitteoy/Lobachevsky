#!/usr/bin/env python3
"""Exact finite verification of dyadic balancing and a Chebyshev--Frobenius congruence.

This script does NOT prove the irrationality or linear independence of Lobachevsky
values. The all-order statements and the remaining gap are in RESULTS_ZH.md.
Dependencies: Python >=3.10, SymPy. No floating-point values enter a certificate.
"""
from __future__ import annotations
import argparse
import itertools
import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path
from typing import Sequence
import sympy as sp

if hasattr(sys, 'set_int_max_str_digits'):
    sys.set_int_max_str_digits(0)

X = sp.Symbol('X')


def fs(x) -> F:
    x = sp.Rational(x)
    return F(int(x.p), int(x.q))


def js(x):
    if isinstance(x, F):
        return f'{x.numerator}/{x.denominator}'
    if isinstance(x, dict):
        return {str(k): js(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [js(v) for v in x]
    return x


def reps(M: int) -> list[int]:
    return [a for a in range(1, (M+1)//2) if math.gcd(a, M) == 1]


def signed_rep(k: int, M: int) -> tuple[int, int]:
    k %= M
    return (k, 1) if 2*k < M else (M-k, -1)


def odd_transform(N: int) -> list[list[F]]:
    if N % 2 == 0:
        r = len(reps(N))
        return [[F(i == j) for j in range(r)] for i in range(r)]
    a, aa = reps(N), reps(2*N)
    r = len(a)
    P, J = sp.zeros(r), sp.zeros(r)
    for i, k in enumerate(a):
        v, sign = signed_rep(pow(2, -1, N)*k, N)
        P[i, a.index(v)] = sign
        v, sign = signed_rep(k if k % 2 else k+N, 2*N)
        J[i, aa.index(v)] = sign
    T = 2*(sp.eye(r)-2*P).inv()*J
    return [[fs(T[i, j]) for j in range(r)] for i in range(r)]


class RealCyclotomic:
    def __init__(self, M: int):
        self.M = M
        self.mod = sp.Poly(sp.minimal_polynomial(2*sp.cos(2*sp.pi/M), X), X)
        self.r = self.mod.degree()
        self.low = [fs(self.mod.nth(i)) for i in range(self.r)]
        self.zero = [F(0)]*self.r
        self.one = [F(1)] + [F(0)]*(self.r-1)
        u0, u1 = self.zero[:], self.one[:]
        self.u = [u0, u1]
        for k in range(2, M):
            new = self.mul_x(u1)
            new = [a-b for a,b in zip(new, u0)]
            self.u.append(new)
            u0, u1 = u1, new
        assert self.u[0] == self.zero and self.u[1] == self.one

    def mul_x(self, v: Sequence[F]) -> list[F]:
        top = v[-1]
        ans = [F(0)] + list(v[:-1])
        return [ans[i]-top*self.low[i] for i in range(self.r)]

    def mult(self, a, b):
        ans = self.zero[:]
        cur = list(a)
        for coef in b:
            ans = [x+coef*y for x,y in zip(ans,cur)]
            cur = self.mul_x(cur)
        return ans

    def norm(self, a) -> F:
        cols = []
        cur = list(a)
        for _ in range(self.r):
            cols.append(cur)
            cur = self.mul_x(cur)
        mat = sp.Matrix([[sp.Rational(cols[j][i].numerator, cols[j][i].denominator)
                          for j in range(self.r)] for i in range(self.r)])
        return fs(mat.det())

    def anchor(self, h: int, p: int = 1):
        return [[sum((self.u[(a*m*p) % self.M][k]/(m*m)
                      for m in range(1,h+1)), F(0))
                 for k in range(self.r)] for a in reps(self.M)]

    def filter(self, d: int, h: int):
        C = sp.Poly(sp.chebyshevt(d, 1-2*X), X)
        R = sp.Poly((1+C.as_expr())/2, X)
        coeff = [int(R.nth(k)) for k in range(d+1)]
        assert all(sp.Integer(coeff[k]) == R.nth(k) for k in range(d+1))
        pp = [((-1)**(d-j))*coeff[d-j] for j in range(d+1)]
        assert min(pp) >= 0
        A = sum(pp)
        assert A == int((1+sp.chebyshevt(d,3))/2)
        L = h*d+self.r
        # Prefix sums supply the coefficient of u_(ak)/k^2 directly.
        pref = list(itertools.accumulate(pp))
        weights = [F(0)] + [F(pref[min(d,(L-k)//h)], A*k*k)
                              for k in range(1,L+1)]
        b = [[sum((weights[k]*self.u[(a*k)%self.M][j] for k in range(1,L+1)), F(0))
              for j in range(self.r)] for a in reps(self.M)]
        moment = sum((F(coeff[k], (h*k+self.r+1)**2) for k in range(d+1)), F(0))
        assert moment > 0
        return b, A, moment, coeff

    def interval(self, digits: int):
        intervals = sp.polys.polytools.intervals(self.mod, eps=sp.Rational(1,10**digits))
        lo, hi = max((pair for pair,mult in intervals), key=lambda pair: pair[0])
        return fs(lo), fs(hi)


def interval_mul(a,b):
    candidates = [a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]]
    return min(candidates),max(candidates)


def interval_eval(poly, interval):
    acc = (F(0),F(0))
    for coef in reversed(poly):
        low, high = interval_mul(acc,interval)
        acc = (low+coef,high+coef)
    return acc


def dot_metric(u,v,A):
    return sum((u[i]*A[i][j]*v[j] for i in range(len(u)) for j in range(len(u))), F(0))


def gram_schmidt(U,A):
    n = len(U)
    stars, norms = [],[]
    mu = [[F(0)]*n for _ in range(n)]
    for i in range(n):
        w = list(map(F,U[i]))
        for j in range(i):
            mu[i][j] = dot_metric(U[i], stars[j], A)/norms[j]
            w = [x-mu[i][j]*y for x,y in zip(w,stars[j])]
        v = dot_metric(w,w,A)
        if v <= 0:
            raise ValueError('Gram matrix is not positive definite on the supplied basis.')
        stars.append(w);norms.append(v)
    return mu,norms


def nearest(x: F) -> int:
    return (2*x.numerator+x.denominator)//(2*x.denominator)


def lll_gram(A, max_iterations=10000):
    n = len(A)
    U = [[int(i==j) for j in range(n)] for i in range(n)]
    mu, norms = gram_schmidt(U,A)
    k, count = 1,0
    while k<n:
        count += 1
        if count>max_iterations:
            raise RuntimeError('LLL iteration limit exceeded; no certificate returned.')
        for j in range(k-1,-1,-1):
            z=nearest(mu[k][j])
            if z:
                U[k]=[a-z*b for a,b in zip(U[k],U[j])]
                mu,norms=gram_schmidt(U,A)
        if norms[k] >= (F(3,4)-mu[k][k-1]**2)*norms[k-1]:
            k+=1
        else:
            U[k],U[k-1]=U[k-1],U[k]
            mu,norms=gram_schmidt(U,A)
            k=max(1,k-1)
    assert abs(int(sp.Matrix(U).det())) == 1
    assert all(abs(mu[i][j])<=F(1,2) for i in range(n) for j in range(i))
    assert all(norms[i] >= (F(3,4)-mu[i][i-1]**2)*norms[i-1] for i in range(1,n))
    return U,count


def minors(Q, k):
    if k==0:
        return [1]
    n=len(Q);out=[]
    for rows in itertools.combinations(range(n),k):
        for cols in itertools.combinations(range(n),k):
            out.append(int(sp.Matrix([[Q[i][j] for j in cols] for i in rows]).det()))
    return out


def strict_int_below(x: F) -> int:
    return max(0,(x.numerator-1)//x.denominator)


def strict_sqrt_below(x: F) -> int:
    z=math.isqrt(x.numerator//x.denominator)
    while F(z*z)>=x and z>0:
        z-=1
    return z


def certificate(c, eps):
    r=len(c)
    A=[[F(i==j)+c[i]*c[j]/eps**2 for j in range(r)] for i in range(r)]
    U,iterations=lll_gram(A)
    lengths2=[dot_metric(u,u,A) for u in U]
    L2=max(lengths2)
    scales=[]
    for a2 in lengths2:
        t=1
        while t*t*a2<L2:
            t*=2
        scales.append(t)
        assert L2<=t*t*a2<4*L2
    Q=[[t*x for x in u] for t,u in zip(scales,U)]
    Delta=math.gcd(*minors(Q,r-1))
    C=max(abs(x) for x in minors(Q,r-2))
    assert Delta==math.prod(scales)//max(scales)
    E=[abs(sum((F(x)*y for x,y in zip(q,c)),F(0)))+eps*sum(map(abs,q)) for q in Q]
    Xi=F(C,Delta)*max(E)
    detA=1+sum(x*x for x in c)/eps**2
    defect2=math.prod(lengths2)/detA
    assert defect2<=2**(r*(r-1)//2)
    min_lower=lengths2[0]/2**(r-1)
    K2=(r+1)*2**(2*r+r*(r-1)//2)
    assert Xi*Xi*min_lower<=K2*(eps*eps+sum(x*x for x in c))
    ell=max(abs(x) for x in c)-eps
    Hxi=strict_int_below(ell/((r-1)**2*Xi)) if ell>0 else 0
    Hmin=strict_sqrt_below(min_lower/(r*(r+1)))
    return dict(c=c,epsilon=eps,U=U,scales=scales,Q=Q,Delta=Delta,C=C,
                E=E,Xi=Xi,LLL_first_norm_squared=lengths2[0],
                minimum_lower_bound=min_lower,height_from_Xi=Hxi,height_from_minimum=Hmin,
                orthogonality_defect_squared=defect2,lll_iterations=iterations,
                dyadic_gcd_exact=True,certificate_bound_verified=True)


def build_model(N,d):
    M=N if N%2==0 else 2*N
    field=RealCyclotomic(M);h=M//2;r=field.r
    b,A,moment,_=field.filter(d,h)
    T=odd_transform(N)
    bb=[[sum((T[i][j]*b[j][k] for j in range(r)),F(0)) for k in range(r)] for i in range(r)]
    for digits in (2*d+20,4*d+40,8*d+80):
        interval=field.interval(digits)
        sin2=1-max(abs(interval[0]),abs(interval[1]))**2/4
        assert sin2>0
        delta_M=moment/(A*sin2)
        deltas=[delta_M*sum(map(abs,row)) for row in T]
        boxes=[interval_eval(v,interval) for v in bb]
        radii=[(hi-lo)/2 for lo,hi in boxes]
        if max(radii)<=max(deltas)/10:
            break
    else:
        raise RuntimeError('Insufficient root isolation for certified rational approximation.')
    scale=1
    while F(1,scale)>max(deltas)/100:
        scale*=2
    c=[F(nearest(((lo+hi)/2)*scale),scale) for lo,hi in boxes]
    eps=max(deltas[i]+max(abs(c[i]-boxes[i][0]),abs(c[i]-boxes[i][1]))
            for i in range(r))
    result=certificate(c,eps)
    result.update(N=N,M=M,r=r,d=d,h=h,root_interval=interval,
                  exact_b_power_basis=bb,minimal_polynomial=str(field.mod.as_expr()),
                  kernel_normalization=A,positive_moment=moment)
    return result


def valuation(x: F,p: int) -> int:
    if not x:
        raise ValueError('Valuation of zero is not finite.')
    n,d=abs(x.numerator),x.denominator;v=0
    while n%p==0:n//=p;v+=1
    while d%p==0:d//=p;v-=1
    return v


def residue(x: F,p:int)->int:
    if x.denominator%p==0:
        raise AssertionError('Quantity is not p-integral.')
    return (x.numerator*pow(x.denominator,-1,p))%p


def verify_frobenius(M,primes):
    field=RealCyclotomic(M);h=M//2;r=field.r
    anchor=field.anchor(h)
    mat=sp.Matrix([[sp.Rational(x.numerator,x.denominator) for x in row] for row in anchor])
    determinant=fs(mat.det())
    assert determinant != 0
    q=[1,-1] if r==2 else [1,2,-1,3]
    sq=[sum((q[a]*anchor[a][i] for a in range(r)),F(0)) for i in range(r)]
    anchor_norm=field.norm(sq)
    rows=[]
    for p in primes:
        assert sp.isprime(p) and p>h+r and M%p!=0
        b,A,_,coeff=field.filter(p,h)
        assert A%p==2
        assert all(c%p==((1 if i==0 else -1) if i in (0,p) else 0)%p for i,c in enumerate(coeff))
        frob_anchor=field.anchor(h,p)
        assert all(residue(2*p*p*b[a][i]-frob_anchor[a][i],p)==0
                   for a in range(r) for i in range(r))
        bq=[sum((q[a]*b[a][i] for a in range(r)),F(0)) for i in range(r)]
        norm=field.norm(bq)
        good=anchor_norm.numerator%p!=0 and anchor_norm.denominator%p!=0
        if good:
            assert valuation(norm,p)==-2*r
        rows.append(dict(p=p,congruence_verified=True,anchor_norm_is_p_unit=good,
                         norm_valuation=valuation(norm,p)))
    return dict(M=M,h=h,r=r,minimal_polynomial=str(field.mod.as_expr()),
                anchor_coordinates=anchor,anchor_coordinate_determinant=determinant,
                tested_q=q,anchor_norm=anchor_norm,prime_checks=rows)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--out',type=Path,default=Path(__file__).resolve().parent/'VERIFICATION.json')
    ap.add_argument('--degrees',type=int,nargs='+',default=[7,15,31])
    args=ap.parse_args()
    models=[]
    for N in [5,8,12,15,16]:
        for d in args.degrees:
            model=build_model(N,d);models.append(model)
            print(f'N={N}, d={d}: H_Xi={model["height_from_Xi"]}, H_min={model["height_from_minimum"]}',flush=True)
    congruences=[]
    for M in [10,8,12,30,16]:
        h=M//2;r=len(reps(M));start=max(h+r,M)
        primes=list(sp.primerange(start+1,start+20))[:3]
        item=verify_frobenius(M,primes);congruences.append(item)
        print(f'Frobenius M={M}: anchor det={item["anchor_coordinate_determinant"]}; primes={primes}',flush=True)
    control=[]
    for d in [8,16,32]:
        item=certificate([F(13),F(-11)],F(1,2**d))
        q=[11,13]
        assert sum(q[i]*[13,-11][i] for i in range(2))==0
        assert item['minimum_lower_bound']<=290
        assert item['Xi']>=1
        item.update(d=d,known_relation=q,known_relation_energy=290)
        control.append(item)
    data=dict(status='finite_exact_verification_only_not_a_proof_of_Milnor_B',
              source_commit='7f00f053dfdefff2f03525beea8c0658703ab7c3',
              models=models,chebyshev_frobenius=congruences,rational_relation_control=control)
    args.out.write_text(json.dumps(js(data),ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(f'PASS: {len(models)} rational lattice certificates; '
          f'{sum(len(x["prime_checks"]) for x in congruences)} Frobenius checks; '
          f'{len(control)} relation controls.',flush=True)

if __name__=='__main__':
    main()
