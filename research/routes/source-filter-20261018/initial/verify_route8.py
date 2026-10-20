"""Exact finite checks for the additive cyclotomic route (stdlib only).

No tested rational direction is assumed to have zero Lobachevsky period.
The general statements are proved in the accompanying mathematical note.
Run: python verify_route8.py --output route8_checks.json
"""
from __future__ import annotations

import argparse
from decimal import Decimal, localcontext
from fractions import Fraction as F
from functools import lru_cache
import json
import math
from pathlib import Path
import platform
import sys

sys.set_int_max_str_digits(0)


def trim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a or [F(0)]


def add(a, b):
    out = [F(0)] * max(len(a), len(b))
    for i, x in enumerate(a):
        out[i] += x
    for i, x in enumerate(b):
        out[i] += x
    return trim(out)


def scale(a, s):
    return trim([s*x for x in a])


def mul(a, b):
    out = [F(0)] * (len(a)+len(b)-1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    out[i+j] += x*y
    return trim(out)


def divmod_poly(a, b):
    a, b = trim(a), trim(b)
    if b == [0]:
        raise ZeroDivisionError
    out = [F(0)] * max(1, len(a)-len(b)+1)
    while a != [0] and len(a) >= len(b):
        j, c = len(a)-len(b), a[-1]/b[-1]
        out[j] += c
        for k, x in enumerate(b):
            a[j+k] -= c*x
        a = trim(a)
    return trim(out), a


def inverse(a, modulus):
    r0, r1, t0, t1 = modulus, a, [F(0)], [F(1)]
    while r1 != [0]:
        q, r = divmod_poly(r0, r1)
        r0, r1, t0, t1 = r1, r, t1, add(t0, scale(mul(q, t1), -1))
    assert len(r0) == 1 and r0[0] != 0
    return divmod_poly(scale(t0, 1/r0[0]), modulus)[1]


def divisors(n):
    return [d for d in range(1, n+1) if n % d == 0]


@lru_cache(None)
def cyclotomic(n):
    a = [F(-1)] + [F(0)]*(n-1) + [F(1)]
    for d in divisors(n)[:-1]:
        a, r = divmod_poly(a, list(cyclotomic(d)))
        assert r == [0]
    assert all(x.denominator == 1 for x in a)
    return tuple(a)


def resultant(f, g):
    f, g = trim(f), trim(g)
    if g == [0]:
        return F(0)
    m, n = len(f)-1, len(g)-1
    if n == 0:
        return g[0]**m
    if m < n:
        return (-1)**(m*n)*resultant(g, f)
    r = divmod_poly(f, g)[1]
    if r == [0]:
        return F(0)
    return (-1)**(m*n)*g[-1]**(m-len(r)+1)*resultant(g, r)


def weights(n):
    values = []
    for k in range(n):
        a = [F(1)]
        for h in range(n):
            if h != k:
                a = mul(a, [F(-h*h, k*k-h*h), F(n*n, k*k-h*h)])
        values.append(sum((c/F(2*j+1) for j,c in enumerate(a)), F(0)))
    assert sum(values) == 1
    den = math.lcm(*(x.denominator for x in values))
    ws = [int(x*den) for x in reversed(values)]
    g = math.gcd(*ws)
    ws = [w//g for w in ws]
    assert sum(ws) > 0
    return ws


def indices(n):
    return [a for a in range(1, (n+1)//2) if math.gcd(a,n) == 1]


def primes(n):
    return [p for p in range(2,n+1) if all(p%d for d in range(2,math.isqrt(p)+1))]


def phi(n):
    return sum(math.gcd(a,n)==1 for a in range(1,n+1))


def prime_support(n):
    return [p for p in primes(n) if n%p==0]


def c_local(order, ell):
    if order <= 1:
        return F(0)
    k = order
    while k % ell == 0:
        k //= ell
    return F(1, phi(order)) if k == 1 else F(0)


def node_valuation(N,n,p,r,q,ell):
    M=2*n*N*p
    ans=F(0)
    for a,qa in zip(indices(N),q):
        v=-c_local(2*n//math.gcd(2*n,r),ell)
        for k in range(p):
            for shift in (r,2*n-r):
                t=a*(2*n*k+shift)
                v+=c_local(M//math.gcd(M,t),ell)
        ans+=a*qa*v
    return ans


class CyclotomicRing:
    def __init__(self,M):
        self.M=M
        self.modulus=list(cyclotomic(M))
        self.one=[F(1)]

    def reduce(self,a):
        return divmod_poly(a,self.modulus)[1]

    def times(self,a,b):
        return self.reduce(mul(a,b))

    def power(self,a,k):
        if k<0:
            return self.power(inverse(a,self.modulus),-k)
        out=self.one
        while k:
            if k&1:
                out=self.times(out,a)
            a=self.times(a,a)
            k//=2
        return out

    def root(self,k):
        k%=self.M
        return self.reduce([F(0)]*k+[F(1)])

    def cos_pair(self,k):
        return add(self.root(k),self.root(-k))

    def alpha(self,N,n,p,r,q):
        # 2sin(A)2sin(B)=2cos(A-B)-2cos(A+B).
        assert self.M == 2*n*N*p and self.M%4==0
        denominator=self.times(scale(self.root(self.M//4),-1),
            add(self.root(N*p*r//2),scale(self.root(-N*p*r//2),-1)))
        out=self.one
        for a,qa in zip(indices(N),q):
            if qa==0:
                continue
            numerator=self.one
            for k in range(p):
                term=add(self.cos_pair(a*(r-n)),
                         scale(self.cos_pair(a*n*(2*k+1)),-1))
                numerator=self.times(numerator,term)
            factor=self.times(numerator,inverse(denominator,self.modulus))
            out=self.times(out,self.power(factor,a*qa))
        return out


def decimal_value(x):
    if isinstance(x,F):
        return Decimal(x.numerator)/Decimal(x.denominator)
    return Decimal(x)


def atan_series(x):
    term=x
    total=x
    k=1
    while True:
        term*=-x*x
        nxt=total+term/Decimal(2*k+1)
        if nxt==total:
            return total
        total=nxt
        k+=1


def pi_decimal():
    return 16*atan_series(Decimal(1)/5)-4*atan_series(Decimal(1)/239)


def sin_decimal(x):
    term=x
    total=x
    k=1
    while True:
        term*=-x*x/Decimal((2*k)*(2*k+1))
        nxt=total+term
        if nxt==total:
            return total
        total=nxt
        k+=1


def cos_decimal(x):
    return sin_decimal(pi_decimal()/2-x)


def log_alpha_decimal(N,n,p,r,q,pi):
    t=Decimal(r)/Decimal(2*n)
    total=Decimal(0)
    for a,qa in zip(indices(N),q):
        if qa==0:
            continue
        theta=pi*Decimal(a)/N
        z=-(2*sin_decimal(pi*t)).ln()
        for k in range(p):
            z+=(2*sin_decimal(theta*(Decimal(k)+t)/p)).ln()
            z+=(2*sin_decimal(theta*(Decimal(k)+1-t)/p)).ln()
        total+=a*qa*z
    return total


def finite_checks():
    quadrature=[]
    for n in (1,2,3,4,8,16):
        ws=weights(n)
        W=sum(ws)
        for ell in range(n):
            moment=sum((w*F(r-n,2*n)**(2*ell) for r,w in enumerate(ws,1)),F(0))
            assert moment==F(W,(2*ell+1)*4**ell)
        E=sum((w*F(r-n,2*n)**(2*n) for r,w in enumerate(ws,1)),F(0))-F(W,(2*n+1)*4**n)
        assert E<0
        if n&(n-1)==0:
            assert W%2==1
            assert all(w%4==0 for w in ws[:-1])
            assert (ws[-1]-W)%4==0
            assert W%math.lcm(*range(1,2*n,2))==0
        quadrature.append({'n':n,'W':W,'R':sum(map(abs,ws)),'weights':ws,'E_n':str(E)})

    valuations=[]
    for N in (4,6,8,10,12,14,18,20):
        aa=indices(N)
        q=[(-1)**j*(j+1) for j in range(len(aa))]
        S=sum(a*c for a,c in zip(aa,q))
        if S>0:
            q=[-c for c in q]
            S=-S
        for n in (2,4,8):
            p=next(t for t in primes(1000) if t>max(aa) and math.gcd(t,2*n*N)==1 and t%(2*n) in (1,2*n-1))
            e=0
            u=N
            while u%2==0:
                e+=1
                u//=2
            all_vals=[]
            for r in range(1,n+1):
                v2=(r&-r).bit_length()-1
                b2=F(2)**(v2-(n.bit_length()-1))*(F(int(r%u==0)+int((2*n-r)%u==0),2**e)-1)
                assert b2<0
                for ell in prime_support(2*n*N*p):
                    val=node_valuation(N,n,p,r,q,ell)
                    expected=S*b2 if ell==2 else F(0)
                    assert val==expected and val>=0
                    all_vals.append(str(val))
            valuations.append({'N':N,'n':n,'p':p,'q':q,'S':S,'all_node_places_nonnegative':True,'checked_node_place_count':len(all_vals)})

    ring_rows=[]
    for N,n,p,q in ((4,2,3,[-1]),(6,2,5,[-1])):
        ring=CyclotomicRing(2*n*N*p)
        ws=weights(n)
        k=2*n
        L=math.lcm(*range(1,k+1))
        B=[F(0)]
        alphas=[]
        for r,w in enumerate(ws,1):
            x=ring.alpha(N,n,p,r,q)
            assert all(c.denominator==1 for c in x)
            # Complex conjugation fixes alpha: substitute z -> z^{-1}.
            conjugate=[F(0)]
            for j,c in enumerate(x):
                conjugate=add(conjugate,scale(ring.root(-j),c))
            assert ring.reduce(conjugate)==x
            delta=add(x,[-F(1)])
            T=[F(0)]
            for j in range(1,k+1):
                T=add(T,scale(ring.power(delta,j),F((-1)**(j+1),j)))
            B=add(B,scale(T,L*w))
            alphas.append(x)
        assert all(c.denominator==1 for c in B)
        assert B!=[0]
        rec={'N':N,'n':n,'p':p,'q':q,'conductor':ring.M,'full_field_degree':len(ring.modulus)-1,'real_field_degree':(len(ring.modulus)-1)//2,'k':k,'L_k':L,'alpha_integral_and_real':True,'B_integral':True,'B_nonzero_for_this_actual_direction':True,'max_B_coefficient_bits':max(abs(c.numerator).bit_length() for c in B)}
        if N==4:
            norm=resultant(ring.modulus,B)
            assert norm.denominator==1 and norm>0
            root=math.isqrt(norm.numerator)
            assert root*root==norm.numerator
            rec['exact_absolute_norm_in_real_ambient_field']=str(root)
        with localcontext() as ctx:
            ctx.prec=120
            pi=pi_decimal()
            numeric_B=Decimal(0)
            for r,w in enumerate(ws,1):
                val=log_alpha_decimal(N,n,p,r,q,pi).exp()
                numeric_B+=L*w*sum(((-1)**(j+1)*(val-1)**j/Decimal(j) for j in range(1,k+1)),Decimal(0))
            ring_B=sum((decimal_value(c)*cos_decimal(2*pi*j/ring.M) for j,c in enumerate(B)),Decimal(0))
            imag=sum((decimal_value(c)*sin_decimal(2*pi*j/ring.M) for j,c in enumerate(B)),Decimal(0))
            relative=abs(ring_B-numeric_B)/max(Decimal(1),abs(numeric_B))
            assert relative<Decimal('1e-65') and abs(imag)<Decimal('1e-65')
            rec['non_interval_numeric_relative_residual']=str(relative)
            rec['non_interval_B_value']=str(numeric_B)
        ring_rows.append(rec)
    asymptotics=[]
    with localcontext() as ctx:
        ctx.prec=85
        pi=pi_decimal()
        N,q=12,[1,-2]
        for n in (1,2,4):
            ws=weights(n)
            W=sum(ws)
            E=sum((w*F(r-n,2*n)**(2*n) for r,w in enumerate(ws,1)),F(0))-F(W,(2*n+1)*4**n)
            cotpoly=[F(0),F(1)]
            for _ in range(2*n-2):
                derivative=[(j+1)*cotpoly[j+1] for j in range(len(cotpoly)-1)]
                cotpoly=scale(mul(derivative,[F(1),F(0),F(1)]),-1)
            jet=Decimal(0)
            for a,qa in zip(indices(N),q):
                theta=pi*a/N
                cot=cos_decimal(theta)/sin_decimal(theta)
                value=sum((decimal_value(c)*cot**j for j,c in enumerate(cotpoly)),Decimal(0))
                jet+=a**(2*n)*qa*value
            cn=(pi/N)**(2*n-1)*jet/Decimal(n*math.factorial(2*n-1))
            for m in (16,32,64):
                def lg(count):
                    return sum((w*log_alpha_decimal(N,n,count,r,q,pi) for r,w in enumerate(ws,1)),Decimal(0))
                actual=2*lg(m)-lg(2*m)
                expected=cn*decimal_value(E)*(Decimal(2)-Decimal(2)**(1-2*n))*Decimal(m)**(1-2*n)
                ratio=actual/expected
                assert Decimal('0.98')<ratio<Decimal('1.01')
                asymptotics.append({'N':N,'n':n,'m':m,'q':q,'quantity':'2 log Gamma(n,m) - log Gamma(n,2m), so the true volume term cancels identically','non_interval_ratio_to_proved_leading_term':str(ratio)})
    return {'status':'finite_checks_passed_general_conjecture_unproved','python':platform.python_version(),'scope':'Exact finite algebraic and valuation checks; Decimal evaluations are not interval certificates. No tested direction is assumed to be a zero period relation.','quadrature':quadrature,'node_integrality':valuations,'additive_ring':ring_rows,'unconditional_asymptotic_diagnostics':asymptotics}


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    result=finite_checks()
    if args.output:
        args.output.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        print(json.dumps({'status':result['status'],'quadrature_cases':len(result['quadrature']),'valuation_parameter_cases':len(result['node_integrality']),'exact_ring_cases':len(result['additive_ring']),'output':str(args.output)},ensure_ascii=False))
    else:
        print(json.dumps(result,ensure_ascii=False,indent=2))
