#!/usr/bin/env python3
"""Exact N=12 period-aligned determinant prototype.

This is a candidate auxiliary family, NOT a proof of the Milnor conjecture.
The default verification uses only Python's standard library.  An optional
80-digit sanity check uses mpmath; its residuals are not interval certificates.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as F
from math import gcd, lcm, isqrt, log
from pathlib import Path
import json
import platform

# U(k) = a * V[k][0] + sqrt(3) * b * V[k][1].
# a=q1+q5, b=q1-q5; xi_q=4(q1 Lambda(pi/12)+q5 Lambda(5pi/12)).
V = ((0,0),(1,0),(0,1),(2,0),(0,1),(1,0),
     (0,0),(-1,0),(0,-1),(-2,0),(0,-1),(-1,0))

@dataclass(frozen=True)
class Q3:
    """An exact element x + y sqrt(3)."""
    x: F = F(0)
    y: F = F(0)

    def __post_init__(self):
        object.__setattr__(self, 'x', F(self.x))
        object.__setattr__(self, 'y', F(self.y))

    @staticmethod
    def cast(z):
        return z if isinstance(z, Q3) else Q3(F(z), F(0))

    def __add__(self, other):
        z = self.cast(other)
        return Q3(self.x+z.x, self.y+z.y)
    __radd__ = __add__

    def __neg__(self):
        return Q3(-self.x, -self.y)

    def __sub__(self, other):
        return self + (-self.cast(other))

    def __rsub__(self, other):
        return self.cast(other) - self

    def __mul__(self, other):
        z = self.cast(other)
        return Q3(self.x*z.x+3*self.y*z.y, self.x*z.y+self.y*z.x)
    __rmul__ = __mul__

    def __truediv__(self, other):
        z = self.cast(other)
        n = z.norm()
        if n == 0:
            raise ZeroDivisionError('Division by zero in Q(sqrt(3))')
        return self * Q3(z.x/n, -z.y/n)

    def norm(self):
        return self.x*self.x - 3*self.y*self.y

    def is_zero(self):
        return self.x == 0 and self.y == 0

    def as_dict(self):
        return {'rational':str(self.x), 'sqrt3_coefficient':str(self.y)}


def coefficients_partial(m: int, d: int) -> tuple[F,F]:
    """The two rational coefficients of S_d(m), before a,b are inserted."""
    if m < 0 or d not in (1,2):
        raise ValueError('Require m>=0 and d in {1,2}')
    x = F(0); y = F(0)
    for k in range(1,m+1):
        u,v = V[k % 12]
        x += F(u,k**d); y += F(v,k**d)
    return x,y


def blocks_coefficients():
    """det B_v = alpha*a^2 + beta*sqrt(3)*a*b + 3*gamma*b^2."""
    result = []
    for v in range(12):
        a0,b0 = coefficients_partial(v,2)
        a1,b1 = coefficients_partial(v+12,2)
        u0,w0 = coefficients_partial(v,1)
        u1,w1 = coefficients_partial(v+12,1)
        c,d = (u1-u0)/12, (w1-w0)/12
        alpha = a0*a1-c*c
        beta = a0*b1+a1*b0-2*c*d
        gamma = b0*b1-d*d
        result.append((v,alpha,beta,gamma))
    return result


def partial_arrays(max_m: int, q: tuple[int,int]):
    a,b = q[0]+q[1], q[0]-q[1]
    h1 = [Q3()]; h2 = [Q3()]
    for k in range(1,max_m+1):
        u,v = V[k % 12]
        uk = Q3(a*u,b*v)
        h1.append(h1[-1]+uk/k)
        h2.append(h2[-1]+uk/(k*k))
    return h1,h2


def matrix(n: int, q: tuple[int,int]):
    if n < 1 or q == (0,0):
        raise ValueError('Require n>=1 and a nonzero integer direction q')
    h1,h2 = partial_arrays(12*(n-1),q)
    return [[(-h2[12*r] if r==s else
              (h1[12*s]-h1[12*r])/(12*(s-r)))
             for s in range(n)] for r in range(n)]


def base_block(v: int, q: tuple[int,int]):
    h1,h2 = partial_arrays(12+v,q)
    h = (h1[12+v]-h1[v])/12
    return [[-h2[v],h],[h,-h2[12+v]]]


def determinant(a):
    """Exact Gaussian elimination over Q(sqrt(3))."""
    n=len(a)
    b=[row[:] for row in a]
    det=Q3(1)
    for j in range(n):
        k=next((k for k in range(j,n) if not b[k][j].is_zero()),None)
        if k is None:
            return Q3()
        if k != j:
            b[k],b[j]=b[j],b[k]; det=-det
        pivot=b[j][j]; det=det*pivot
        for k in range(j+1,n):
            if b[k][j].is_zero():
                continue
            c=b[k][j]/pivot
            for t in range(j+1,n):
                b[k][t]=b[k][t]-c*b[j][t]
            b[k][j]=Q3()
    return det


def rational_mod(x: F, p: int):
    if x.denominator % p == 0:
        raise ValueError('Not integral at the selected rational prime')
    return (x.numerator % p) * pow(x.denominator,-1,p) % p


def residue(x: Q3, p: int, sqrt3: int):
    return (rational_mod(x.x,p)+sqrt3*rational_mod(x.y,p)) % p


def det_mod(a, p):
    b=[row[:] for row in a]
    n=len(b); ans=1
    for j in range(n):
        k=next((k for k in range(j,n) if b[k][j] % p),None)
        if k is None:
            return 0
        if k!=j:
            b[k],b[j]=b[j],b[k]; ans=-ans
        pivot=b[j][j] % p
        ans=ans*pivot % p
        inv=pow(pivot,-1,p)
        for k in range(j+1,n):
            c=b[k][j]*inv % p
            if c:
                for t in range(j+1,n):
                    b[k][t]=(b[k][t]-c*b[j][t]) % p
    return ans % p


def prime_scale_checks():
    """Independent exact-matrix reduction; no large rational determinant needed."""
    tests=[]
    for p in (37,61):
        roots=[t for t in range(p) if (t*t-3) % p==0]
        assert len(roots)==2
        for q in ((1,0),(0,1),(1,-1),(2,-5)):
            a=matrix(2*p,q)
            blocks=[base_block(v,q) for v in range(12)]
            for root in roots:
                reduced=[[residue(x*(p*p),p,root) for x in row] for row in a]
                expected=[]
                checks=0
                for r in range(2*p):
                    r0,i=divmod(r,p)
                    for s in range(2*p):
                        s0,j=divmod(s,p)
                        want=(residue(blocks[(12*i)//p][r0][s0],p,root)
                              if i==j else 0)
                        assert reduced[r][s]==want, (p,q,root,r,s)
                        checks+=1
                ds=[residue(determinant(x),p,root) for x in blocks]
                prod=1
                for d in ds: prod=prod*d % p
                expected_det=ds[0]*pow(prod,(p-1)//12,p) % p
                actual_det=det_mod(reduced,p)
                assert actual_det==expected_det
                tests.append({'p':p,'q':list(q),'sqrt3_mod_p':root,
                    'entry_equalities':checks,
                    'direct_modular_determinant':actual_det,
                    'block_product_determinant':expected_det,
                    'nonexceptional_at_this_prime_ideal':expected_det!=0})
    return tests


def hilbert_determinant(n):
    """Exact det(1/(12(r+s)+1)), via the Cauchy determinant formula."""
    num=1; den=1
    for r in range(n):
        for s in range(r+1,n):
            num *= (12*(s-r))**2
        for s in range(n):
            den *= 12*(r+s)+1
    return F(num,den)


def denominator_ideal_norm(x: Q3):
    """Index of {u in Z[sqrt(3)]:u*x is integral}, by Smith invariants."""
    if x.is_zero():
        return 1
    d=lcm(x.x.denominator,x.y.denominator)
    a=int(x.x*d); b=int(x.y*d)
    s1=gcd(abs(a),abs(b))
    s2=abs(a*a-3*b*b)//s1
    return d*d//(gcd(d,s1)*gcd(d,s2))


def primes_upto(n):
    sieve=bytearray(b'\x01')*(n+1)
    if n>=0: sieve[0]=0
    if n>=1: sieve[1]=0
    for p in range(2,isqrt(n)+1):
        if sieve[p]:
            sieve[p*p:n+1:p]=b'\x00'*(((n-p*p)//p)+1)
    return [i for i in range(2,n+1) if sieve[i]]


def scalar_denominator_bound(n):
    """Rational integer D with D*Delta_n integral; N d(Delta_n)<=D^2.

    The bound retains every prime <=12(n-1). For ell>n and ell>sqrt(T),
    separate row/column scaling saves the initial floor(ell/12) rows.
    """
    if n<2: return 1,[]
    t=12*(n-1); d=1; rows=[]
    for p in primes_upto(t):
        if p>n and p>isqrt(t):
            high=max(0,n-((p+11)//12))
            exponent=2*high
        else:
            power=p; k=0
            while power<=t:
                k+=1; power*=p
            exponent=2*n*k
        d*=p**exponent
        rows.append({'prime':p,'scalar_denominator_exponent_bound':exponent})
    return d,rows


def logarithm_fraction(x):
    if x<=0: raise ValueError('positive fraction required')
    return log(x.numerator)-log(x.denominator)


def fixed_size_checks():
    """Small exact implementation checks, not a search for winning orders."""
    out=[]
    for q in ((1,-1),(2,-5)):
        aq,bq=q[0]+q[1],q[0]-q[1]
        c=F(8,3)*(abs(aq)+abs(bq))
        for n in (2,4,6):
            a=matrix(n,q); delta=determinant(a)
            assert not delta.is_zero()
            nd=denominator_ideal_norm(delta)
            integer_norm=F(nd)*abs(delta.norm())
            assert integer_norm.denominator==1 and integer_norm>=1
            d,primes=scalar_denominator_bound(n)
            assert (d*delta.x).denominator==1
            assert (d*delta.y).denominator==1
            assert nd<=d*d
            h=hilbert_determinant(n)
            direct_h=determinant([[Q3(F(1,12*(r+s)+1)) for s in range(n)]
                                 for r in range(n)])
            assert direct_h==Q3(h)
            # Conditional: this upper bound on the norm applies only under xi_q=0.
            conditional_arch_bound=(2*c*c)**n*n**(n//2)*h
            actual_denominator_budget=nd*conditional_arch_bound
            out.append({'q':list(q),'n':n,'delta':delta.as_dict(),
                'denominator_ideal_norm':str(nd),
                'integer_norm_check':str(integer_norm),
                'conditional_budget_with_exact_denominator':str(actual_denominator_budget),
                'log_conditional_budget':logarithm_fraction(actual_denominator_budget),
                'budget_below_one':actual_denominator_budget<1,
                'all_prime_scalar_denominator_bound':str(d),
                'all_prime_accounting':primes})
    return out


def numerical_checks():
    import mpmath as mp
    mp.mp.dps=80
    def mval(z):
        return mp.mpf(z.x.numerator)/z.x.denominator + mp.sqrt(3)*mp.mpf(z.y.numerator)/z.y.denominator
    records=[]
    for q in ((1,0),(0,1),(2,-5)):
        aq,bq=q[0]+q[1],q[0]-q[1]
        xi=2*(q[0]*mp.im(mp.polylog(2,mp.e**(mp.j*mp.pi/6)))+
              q[1]*mp.im(mp.polylog(2,mp.e**(5*mp.j*mp.pi/6))))
        a=matrix(4,q)
        maxerr=mp.mpf(0)
        for r in range(4):
            for s in range(4):
                total=mp.mpf(0)
                for v in range(1,13):
                    u,w=V[v%12]
                    uv=aq*u+mp.sqrt(3)*bq*w
                    x=mp.mpf(v)/12
                    moment=(mp.polygamma(1,r+x) if r==s else
                            (mp.digamma(s+x)-mp.digamma(r+x))/(s-r))
                    total+=uv*moment/144
                err=abs(total-mval(a[r][s])-(xi if r==s else 0))
                maxerr=max(maxerr,err)
        assert maxerr<mp.mpf('1e-65')
        records.append({'q':list(q),'identity':'M=A+xi I','max_absolute_residual':str(maxerr)})
    # A literal extension of the Catalan integral's symmetric support.
    def cutoff(c):
        return mp.quad(lambda v:-4*mp.log(mp.tan(v)),[0,mp.acos(c)/2])
    cl=mp.im(mp.polylog(2,mp.e**(mp.j*mp.pi/3)))
    e0=abs(cutoff(mp.mpf(0))-4*mp.catalan)
    e1=abs(cutoff(mp.mpf(1)/2)-mp.mpf(10)/3*cl)
    assert max(e0,e1)<mp.mpf('1e-65')
    return {'precision_decimal_digits':80,'rigorous_interval_certificate':False,
            'moment_checks':records,'cutoff_kernel_residuals':[str(e0),str(e1)]}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,default=Path(__file__).parent/'results')
    parser.add_argument('--numeric',action='store_true',help='Also run optional mpmath sanity checks')
    args=parser.parse_args(); args.output.mkdir(parents=True,exist_ok=True)
    cert=[]
    for v,x,y,z in blocks_coefficients():
        signs=[(t>0)-(t<0) for t in (x,y,z)]
        expected=[-1,-1,-1] if v==0 else ([1,1,-1] if v==1 else [1,1,1])
        assert signs==expected
        cert.append({'v':v,'alpha':str(x),'beta':str(y),'gamma':str(z),'signs':signs})
    data={'status':'N12_CONJECTURE_NOT_PROVED',
          'proven_scope':'Explicit aligned auxiliary family; exact residue compression; '
                         'finite rational base-block certificate; prime-subsequence nonvanishing; '
                         'valid but insufficient complete-place/Archimedean upper bounds.',
          'python':platform.python_version(),'base_blocks':cert,
          'prime_scale_checks':prime_scale_checks(),
          'fixed_size_checks':fixed_size_checks(),
          'asymptotic_scalar_denominator_bound_coefficient':'145/12',
          'asymptotic_denominator_ideal_norm_bound_coefficient':'145/6',
          'asymptotic_archimedean_norm_upper_coefficient':'-log(4)',
          'available_budget_upper_coefficient':145/6-log(4)}
    if args.numeric: data['noncertifying_numerics']=numerical_checks()
    (args.output/'verification.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    lines=['# 十二个基块的有理证书','',
           '记 det B_v=alpha a^2+beta sqrt(3) ab+3 gamma b^2。所有分数为精确值。','',
           '| v | alpha | beta | gamma |','|---:|---:|---:|---:|']
    lines += [f"| {r['v']} | {r['alpha']} | {r['beta']} | {r['gamma']} |" for r in cert]
    (args.output/'BASE_BLOCK_CERTIFICATE.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    print('Exact base-block coefficient checks:',len(cert)*3)
    print('Exact prime-scale entry comparisons:',sum(r['entry_equalities'] for r in data['prime_scale_checks']))
    print('Independent modular determinant comparisons:',len(data['prime_scale_checks']))
    print('Small exact determinant/ideal checks:',len(data['fixed_size_checks']))
    print('Available asymptotic budget upper coefficient:',data['available_budget_upper_coefficient'])
    print('All displayed fixed-size conditional budgets >= 1:',
          all(not r['budget_below_one'] for r in data['fixed_size_checks']))
    print('The Milnor conjecture remains unproved by this prototype.')
    print('Report:', args.output/'verification.json')

if __name__=='__main__':
    main()
