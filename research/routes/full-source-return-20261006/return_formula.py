"""Actual raw source reflection at x=16z; non-interval diagnostics.

The finite formula is proved in REPORT_ZH.md. No period conjecture is assumed.
Uses fixed derivatives through order ten, not increased approximation orders.
"""
from __future__ import annotations
from fractions import Fraction
from pathlib import Path
from math import factorial
import mpmath as mp
import sympy as sp
import json

ORDER = 10

def mul(a,b):
    n=len(a);return [sum(a[j]*b[k-j] for j in range(k+1)) for k in range(n)]
def inv(a):
    n=len(a)
    if not a[0]:raise ZeroDivisionError('series has zero constant term')
    b=[1/a[0]]
    for k in range(1,n):b.append(-sum(a[j]*b[k-j] for j in range(1,k+1))/a[0])
    return b
def exps(a):
    b=[mp.exp(a[0])]
    for n in range(1,len(a)):
        b.append(sum(j*a[j]*b[n-j] for j in range(1,n+1))/n)
    return b
def linear_product(values,n=ORDER):
    out=[mp.mpf(1)]+[mp.mpf(0)]*n
    for v in values:
        out=[out[k]*v+(out[k-1] if k else 0) for k in range(n+1)]
    return out

def params(xi,d=2):
    if not isinstance(d,int) or d<0:raise ValueError('d must be a nonnegative integer')
    A=[mp.mpf(1)/2,mp.mpf(3)/4,mp.mpf(5)/4]+[1-xi]*6+[1+xi]*6+[mp.mpf(1)]*max(2*d-10,0)
    D=[(1-xi)/2,(2-xi)/2,(1+xi)/2,(2+xi)/2]+[mp.mpf(1)]*max(11-2*d,1)+[mp.mpf(2)]*(2*d)
    return A,D

def ratio(s,xi,d):
    A,D=params(xi,d)
    return mp.fprod(s+a for a in A)/mp.fprod(s+b for b in D)
def ratio_jet(s,xi,d,inverse=False):
    A,D=params(xi,d)
    num=linear_product([s+a for a in A]); den=linear_product([s+b for b in D])
    return mul(den,inv(num)) if inverse else mul(num,inv(den))

def h(s,xi,d=2):
    # Reciprocal gamma is used so that denominator poles are evaluated as zeros.
    return (mp.power(16,-s)*mp.gamma(4*s+2)*mp.gamma(s+1-xi)**6*mp.gamma(s+1+xi)**6
            *mp.rgamma(s+1)**12*mp.rgamma(2*s+1-xi)*mp.rgamma(2*s+1+xi)
            /((s+1)**(2*d)*(mp.gamma(1-xi)*mp.gamma(1+xi))**5))

def h_jet_at_zero(xi,d=2):
    lg=[mp.mpf(0)]
    for k in range(1,ORDER+1):
        v=(mp.power(4,k)*mp.polygamma(k-1,2)
           +(6-mp.power(2,k))*(mp.polygamma(k-1,1-xi)+mp.polygamma(k-1,1+xi))
           -12*mp.polygamma(k-1,1)-2*d*(-1)**(k-1)*factorial(k-1))
        if k==1:v-=mp.log(16)
        lg.append(v/factorial(k))
    return exps(lg)

def integer_frobenius_jets(xi,x,d=2,terms=260):
    if not 0<x<1:raise ValueError('Frobenius sum requires 0<x<1')
    rminus=ratio_jet(-1,xi,d,inverse=True)
    sums=[a/x for a in rminus]
    rk=[mp.mpf(1)]+[mp.mpf(0)]*ORDER
    xp=mp.mpf(1)
    for k in range(terms):
        for j in range(ORDER+1):sums[j]+=rk[j]*xp
        rk=mul(rk,ratio_jet(k,xi,d));xp*=x
    ez=[mp.log(x)**j/factorial(j) for j in range(ORDER+1)]
    return mul(mul(h_jet_at_zero(xi,d),ez),sums)

def fractional_frobenius(xi,r,x,d=2,terms=260):
    c=h(r,xi,d); out=c
    xp=mp.mpf(1)
    for k in range(terms-1):
        c*=ratio(k+r,xi,d);xp*=x;out+=c*xp
    return mp.power(x,r)*out

def Aeven(a):
    return [128*a**5,
        64*a**4*(a+6)/3,
        -8*a**3*(17*a**2+60*a-420)/15,
        4*a**2*(277*a**3-6678*a**2+32760*a-30240)/945,
        -4*a*(29*a**4-960*a**3-20405*a**2+115500*a-148050)/1575,
        4*(a-2)*(4*a*a-46*a+91)]

def return_value(xi,x,d=2,terms=260):
    if not 0<xi<1:raise ValueError('xi must be strictly between 0 and 1')
    if not 0<=d<=5:raise ValueError('Use the canonical Euler lift for d > 5')
    if abs(xi-mp.mpf(2)/3)<mp.eps*8:
        return confluent_two_thirds(x,d,terms)
    if abs(xi-mp.mpf(1)/2)<mp.eps*8:
        return confluent_one_half(x,d,terms)
    fj=integer_frobenius_jets(xi,x,d,terms)
    a=1-mp.cos(2*mp.pi*xi);aa=Aeven(a)
    integer=sum(aa[5-j]*(-1)**j/(2*(2*mp.pi)**(2*j))*fj[2*j] for j in range(6))
    eta=mp.cos(mp.pi*xi)
    cp=(1+2*eta)**6/4;cm=(1-2*eta)**6/4
    fract=(cp*(fractional_frobenius(xi,xi/2,x,d,terms)+fractional_frobenius(xi,-xi/2,x,d,terms))
          +cm*(fractional_frobenius(xi,(1+xi)/2,x,d,terms)+fractional_frobenius(xi,(1-xi)/2,x,d,terms)))
    return integer+fract


def exceptional_coefficient(d=2):
    return (-mp.power(16,mp.mpf(1)/3)*mp.pi**6/486
            *mp.power(mp.mpf(3)/2,2*d)*mp.gamma(mp.mpf(1)/3)/mp.gamma(mp.mpf(2)/3)**17)

def exceptional_log_derivative(d=2):
    return ((3*d+15)/mp.mpf(2)+2*mp.log(2)-mp.mpf(27)/2*mp.log(3)
            -13*mp.pi/(2*mp.sqrt(3)))

def integer_part(xi,x,d=2,terms=260):
    fj=integer_frobenius_jets(xi,x,d,terms); aa=Aeven(1-mp.cos(2*mp.pi*xi))
    return sum(aa[5-j]*(-1)**j/(2*(2*mp.pi)**(2*j))*fj[2*j] for j in range(6))

def confluent_two_thirds(x,d=2,terms=260):
    xi=mp.mpf(2)/3
    return (integer_part(xi,x,d,terms)+exceptional_coefficient(d)*x**(-mp.mpf(1)/3)
            +16*(fractional_frobenius(xi,mp.mpf(1)/6,x,d,terms)
                 +fractional_frobenius(xi,mp.mpf(5)/6,x,d,terms)))

def confluent_one_half(x,d=2,terms=260):
    xi=mp.mpf(1)/2
    return (integer_part(xi,x,d,terms)
            +(fractional_frobenius(xi,mp.mpf(1)/4,x,d,terms)
              +fractional_frobenius(xi,mp.mpf(3)/4,x,d,terms))/2)

def derivative_two_thirds(x,d=2,terms=260):
    """Value of the FIRST parameter derivative at the resonant point.
    The cancelled fractional pair is differentiated AFTER cancellation.
    """
    xi=mp.mpf(2)/3
    def safe_part(v):
        return (integer_part(v,x,d,terms)+(1-2*mp.cos(mp.pi*v))**6/4
                *(fractional_frobenius(v,(1-v)/2,x,d,terms)
                  +fractional_frobenius(v,(1+v)/2,x,d,terms)))
    return (mp.diff(safe_part,xi)+exceptional_coefficient(d)*x**(-mp.mpf(1)/3)
            *(exceptional_log_derivative(d)-mp.log(x)/2))

# Independent local Frobenius expansion at x=1 of the actual order-15 ODE.
def local_lag_polynomials(xi_q:sp.Rational,d:int=2):
    from sympy.functions.combinatorial.numbers import stirling
    v=sp.Symbol('v');t=sp.Symbol('t')
    A=[sp.Rational(1,2),sp.Rational(3,4),sp.Rational(5,4)]+[1-xi_q]*6+[1+xi_q]*6+[sp.Integer(1)]*max(2*d-10,0)
    D=[(1-xi_q)/2,(2-xi_q)/2,(1+xi_q)/2,(2+xi_q)/2]+[sp.Integer(1)]*max(11-2*d,1)+[sp.Integer(2)]*(2*d)
    P=sp.Poly(sp.prod(v+a for a in A),v)
    Q=sp.Poly(sp.prod(v+b-1 for b in D),v)
    order=len(A); m=order-1
    lags=[sp.Integer(0)]*(order+1)
    for k in range(order+1):
        qk=sum(Q.nth(j)*stirling(j,k,kind=2) for j in range(k,order+1))
        pk=sum(P.nth(j)*stirling(j,k,kind=2) for j in range(k,order+1))
        ak=sp.Poly((-1)**k*(1-t)**k*(qk-(1-t)*pk),t)
        fall=sp.prod(v-j for j in range(k))
        for (l,),co in ak.terms():
            lag=m+l-k
            if co:
                assert 0<=lag<=order
                lags[lag]+=co*fall
    lags=[sp.Poly(sp.expand(f),v) for f in lags]
    beta=2*d-sp.Rational(3,2)
    assert sp.expand(lags[0].as_expr()+(v-beta)*sp.prod(v-j for j in range(m)))==0
    return lags

def local_jump(xi_q, x,d=2,terms=500):
    xi=mp.mpf(int(xi_q.p))/int(xi_q.q); beta=2*d-mp.mpf(3)/2
    polys=local_lag_polynomials(xi_q,d)
    coefs=[[mp.mpf(int(c.p))/int(c.q) for c in pol.all_coeffs()] for pol in polys]
    bs=[mp.mpf(1)]
    for n in range(1,terms):
        rhs=sum(bs[n-lag]*mp.polyval(coefs[lag],beta+n-lag) for lag in range(1,min(n,len(coefs)-1)+1))
        den=-n*mp.fprod(beta+n-j for j in range(len(coefs)-2))
        bs.append(-rhs/den)
    t=1-x
    kappa=4*mp.gamma(-beta)/mp.sqrt(2*mp.pi)*(mp.sin(mp.pi*xi)/(mp.pi*xi))**5
    return kappa*t**beta*mp.polyval(list(reversed(bs)),t)

if __name__=='__main__':
    import argparse,time
    p=argparse.ArgumentParser();p.add_argument('--xi',default='1/3');p.add_argument('--d',type=int,default=2)
    p.add_argument('--dps',type=int,default=95);p.add_argument('--terms',type=int,default=400)
    args=p.parse_args();mp.mp.dps=args.dps
    q=sp.Rational(args.xi);xi=mp.mpf(int(q.p))/int(q.q);x=mp.mpf(1)/4
    start=time.perf_counter();a=return_value(xi,x,args.d,terms=180)
    print('origin residue:',mp.nstr(a,60),flush=True)
    b=local_jump(q,x,args.d,terms=args.terms)
    print('local at one :',mp.nstr(b,60),flush=True)
    print('difference:',mp.nstr(a-b,8),'seconds',time.perf_counter()-start)
