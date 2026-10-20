#!/usr/bin/env python3
"""Exact finite regressions for the universal Lambert/Legendre construction.

Standard library only. These finite checks do not prove Milnor's conjecture.
All calculations use integers and fractions; no numerical recognition is used.
"""
from fractions import Fraction as Q
from math import comb, gcd, lcm
from itertools import permutations
from pathlib import Path
import json
import platform


def add(a, b, n):
    return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n+1)]


def scale(a, c):
    return [c*t for t in a]


def mul(a, b, n):
    out = [Q(0)]*(n+1)
    for i, ai in enumerate(a[:n+1]):
        if not ai:
            continue
        for j, bj in enumerate(b[:n+1-i]):
            if bj:
                out[i+j] += ai*bj
    return out


def inv(a, n):
    assert a[0]
    out = [Q(0)]*(n+1)
    out[0] = 1/Q(a[0])
    for k in range(1, n+1):
        out[k] = -sum(a[j]*out[k-j] for j in range(1, min(k, len(a)-1)+1))/a[0]
    return out


def power(a, k, n):
    if k < 0:
        return power(inv(a, n), -k, n)
    out = [Q(1)]+[Q(0)]*n
    while k:
        if k % 2:
            out = mul(out, a, n)
        a = mul(a, a, n)
        k //= 2
    return out


def compose(a, b, n):
    assert b[0] == 0
    out = [Q(0)]*(n+1)
    for ai in reversed(a[:n+1]):
        out = mul(out, b, n)
        out[0] += ai
    return out


def deriv(a):
    return [(i+1)*a[i+1] for i in range(len(a)-1)]


def theta(a):
    return [i*t for i,t in enumerate(a)]


def dilate(a, d, n):
    out = [Q(0)]*(n+1)
    for i, ai in enumerate(a):
        if i*d <= n:
            out[i*d] = ai
    return out


def determinant(matrix, n):
    r = len(matrix)
    out = [Q(0)]*(n+1)
    for p in permutations(range(r)):
        sign = (-1)**sum(p[i] > p[j] for i in range(r) for j in range(i+1,r))
        term = [Q(sign)]+[Q(0)]*n
        for i,j in enumerate(p):
            term = mul(term, matrix[i][j], n)
        out = add(out, term, n)
    return out


def lambert(U, n):
    out = [Q(0)]*(n+1)
    for m in range(1,n+1):
        for t in range(1,n//m+1):
            out[m*t] += Q(((-1)**(t-1))*U[m % len(U)],m*m)
    return out


def eisenstein(U,n):
    out = [Q(0)]*(n+1)
    for m in range(1,n+1):
        for t in range(1,n//m+1):
            out[m*t] += U[m % len(U)]*t*t
    return out


def modular_series(n):
    theta_series = [Q(0)]*(n+1)
    theta_series[0] = 1
    j = 1
    while j*j <= n:
        theta_series[j*j] = 2
        j += 1
    F = mul(theta_series,theta_series,n)
    product = [Q(1)]+[Q(0)]*n
    for k in range(1,n+1):
        unit = [Q(1)]+[Q(0)]*n
        unit[k] = 1
        product = mul(product,power(unit,8 if k % 2 == 0 else -8,n),n)
    xq = [Q(0)]+product[:n]
    return F,xq


def reverse_series(xq,n):
    # x(q)=q+..., and the coefficient of q_n in x(q(x)) is exactly one.
    qx=[Q(0),Q(1)]+[Q(0)]*(n-1)
    for k in range(2,n+1):
        qx[k] = -compose(xq,qx,k)[k]
    assert compose(xq,qx,n)==[0,1]+[0]*(n-1)
    return qx


def odd_integer_period(N):
    U=[0]*N
    for j in range(1,(N+1)//2):
        U[j]=(-1)**j*(j+1)
        U[N-j]=-U[j]
    return U


def main():
    checks=[]
    n=22
    Fq,xq=modular_series(n)
    qx=reverse_series(xq,n)
    Fx=[Q(comb(2*j,j)**2) for j in range(n+1)]
    assert compose(Fx,xq,n)==Fq
    assert all(t.denominator==1 for t in xq+qx+Fq)
    s_q=mul(xq,add([1],scale(xq,-16),n),n)
    assert theta(xq)==mul(s_q,mul(Fq,Fq,n),n)
    checks.append({'name':'integer_parameter_and_theta_identity','order':n,'passed':True})
    s=[0,1,-16]
    for N in (3,4,5,7,8,12,15):
        U=odd_integer_period(N)
        gq=lambert(U,n)
        E=eisenstein(U,n)
        forcing=add(E,scale(dilate(E,2,n),-8),n)
        assert theta(theta(gq))==forcing
        H=compose(mul(Fq,gq,n),qx,n)
        # s * L(H) = (D^2 g)/F^3, compared two orders below truncation.
        LH=add(add(mul(s,deriv(deriv(H)),n),mul([1,-32],deriv(H),n),n),scale(H,-4),n)
        lhs=mul(s,LH,n)
        rhs=compose(mul(forcing,power(Fq,-3,n),n),qx,n)
        assert lhs[:n-1]==rhs[:n-1]
        for k,hk in enumerate(H):
            ell=1
            for j in range(1,k+1):
                ell=lcm(ell,j)
            assert (hk*ell**2).denominator==1
        checks.append({'name':'common_ODE_and_denominator','N':N,'order':n-2,'passed':True})

    nw=60
    Fw,_=modular_series(nw)
    for N in (3,5,8,12):
        U=odd_integer_period(N)
        g=lambert(U,nw)
        mstar=next(k for k in range(1,N) if U[k])
        for d0,r in ((1,2),(2,3),(1,4)):
            ds=[d0*2**j for j in range(r)]
            bs=[dilate(g,d,nw) for d in ds]
            rows=[bs]
            for j in range(1,r):
                rows.append([theta(c) for c in rows[-1]])
            W=mul(power(Fw,-r*(r-2),nw),determinant(rows,nw),nw)
            order=mstar*sum(ds)
            expected=Q(U[mstar],mstar*mstar)**r
            for i in range(r):
                for j in range(i+1,r):
                    expected*=mstar*(ds[j]-ds[i])
            assert all(v==0 for v in W[:order])
            assert W[order]==expected
            for k,wk in enumerate(W):
                ell1=ell2=1
                for j in range(1,k//d0+1):
                    ell1=lcm(ell1,j)
                for j in range(1,k//(3*d0)+1):
                    ell2=lcm(ell2,j)
                assert (wk*ell1**2*ell2).denominator==1
            checks.append({'name':'Wronskian_nonzero_and_three_LCM_bound','N':N,'d0':d0,'r':r,'order':nw,'leading_order':order,'leading_coefficient':str(expected),'passed':True})

    # Independent x-coordinate Wronskian verification, rather than reusing
    # the determinant identity to define both sides of the comparison.
    U=odd_integer_period(7)
    g=lambert(U,n)
    r=3
    hs=[compose(mul(Fq,dilate(g,2**j,n),n),qx,n) for j in range(r)]
    rows=[hs]
    for i in range(1,r):
        rows.append([deriv(v) for v in rows[-1]])
    direct=mul(power(s,r*(r-1)//2,n),determinant(rows,n),n)
    bs=[dilate(g,2**j,n) for j in range(r)]
    dr=[bs]
    for i in range(1,r):
        dr.append([theta(v) for v in dr[-1]])
    viaq=compose(mul(power(Fq,-r*(r-2),n),determinant(dr,n),n),qx,n)
    assert direct[:n-r]==viaq[:n-r]
    checks.append({'name':'independent_x_Wronskian_identity','N':7,'r':r,'order':n-r-1,'passed':True})

    # Delayed repair preserves every requested finite Taylor coefficient.
    n=30
    U=odd_integer_period(11)
    d=37
    g=lambert(U,n)
    repaired=add(add(g,scale(dilate(g,d,n),-(d+1)),n),scale(dilate(g,d*d,n),d),n)
    assert repaired==g
    assert 1-(d+1)+d==0
    assert Q(1)-Q(d+1,d)+Q(d,d*d)==0
    checks.append({'name':'finite_jet_preservation_and_cusp_cancellations','N':11,'delay':d,'order':n,'passed':True})

    result={'purpose':'Exact finite regression of stated identities, not a proof of Milnor B','python':platform.python_version(),'arithmetic':'Python standard-library Fraction; no floating point','status':'PASS','test_groups':len(checks),'checks':checks,'limitations':['Finite regressions do not establish general linear independence.','Integer odd-period samples check the coefficient identities; the all-cyclotomic/all-N claims are proved symbolically in the report.','Global uniformization and the missing strict arithmetic-holonomy budget are not numerically certified by this script.']}
    path=Path(__file__).with_name('EXACT_CHECKS.json')
    path.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({'status':result['status'],'test_groups':len(checks),'output':str(path)},ensure_ascii=False))


if __name__=='__main__':
    main()
