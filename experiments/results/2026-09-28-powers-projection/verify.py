"""Exact-arithmetic tests for arbitrary powers and local tail-lattice projection.
The mathematical conclusions and evidence limits are in RESULTS_ZH.md.
Standard library only; logs are display values, not certificates.
"""
from __future__ import annotations
from fractions import Fraction as F
from math import comb, gcd, log, prod
from pathlib import Path
import json


def primes(n: int) -> list[int]:
    b = bytearray(b'\1') * (n + 1)
    b[:2] = b'\0\0'
    for p in range(2, int(n**0.5) + 1):
        if b[p]:
            b[p*p:n+1:p] = b'\0' * ((n-p*p)//p+1)
    return [p for p in range(2, n+1) if b[p]]


def phi(n: int) -> int:
    return sum(gcd(k,n)==1 for k in range(1,n+1))


def nearest_multiple(x: int, modulus: int) -> int:
    """Nearest nonnegative multiple; upward at a tie."""
    return ((2*x+modulus)//(2*modulus))*modulus


def logf(x: F) -> float:
    if x <= 0:
        raise ValueError('positive rational required')
    return log(x.numerator)-log(x.denominator)


def rodrigues(m: int) -> tuple[list[int], list[int], int]:
    a = [0]*(4*m+1)
    for j in range(3*m+1):
        a[m+j] = comb(3*m,j)*comb(4*m+j,3*m)
    W=[0]*(4*m+2)
    for j in range(4*m,-1,-1):
        W[j]=W[j+1]+a[j]
    return a,W,W[0]


def projection(M: int,m: int,kappa: int) -> dict:
    if M < 4 or M%2 or m<1 or kappa<2:
        raise ValueError('even M >= 4, m >= 1, kappa >= 2 required')
    h=M//2; r=phi(M)//2; L=4*m; T=h*L+r
    a,W,A=rodrigues(m)
    ps=[p for p in primes(T) if 2*p>T]
    P=prod(ps)
    # Every selected p is greater than the number of selected primes.
    assert not ps or min(ps)>len(ps)
    delta=next(d for d in range(len(ps)+1) if gcd(A+d,P)==1)
    Ap=A+delta
    mods=[1]*(L+2)
    for p in ps:
        ell=(p-r+h-1)//h
        assert 1<=ell<=L
        mods[ell]*=p**kappa
    Wp=W.copy(); Wp[0]=Ap
    for ell in range(1,L+1):
        Wp[ell]=nearest_multiple(W[ell],mods[ell])
        assert 2*abs(Wp[ell]-W[ell])<=mods[ell]
    ap=[Wp[ell]-Wp[ell+1] for ell in range(L+1)]
    assert sum(ap)==Ap
    for p in ps:
        ell=(p-r+h-1)//h
        assert Wp[ell]%(p**kappa)==0 and gcd(Ap,p)==1
    # Bound for unit sup-norm input f (the correction bound does not require antiperiodicity).
    err=F(delta,r)
    for ell in range(1,L+1):
        d=abs(Wp[ell]-W[ell])
        if d:
            err += d*sum((F(1,k*k) for k in range(h*(ell-1)+r+1,h*ell+r+1)),F(0))
    err/=Ap
    return dict(M=M,m=m,kappa=kappa,h=h,r=r,L=L,T=T,A=A,Ap=Ap,
                W=W,Wp=Wp,mods=mods,weights=ap,delta=delta,primes=ps,
                correction_error=err,positive=all(x>=0 for x in ap))


def D_bound(n: int,L: int,s: F) -> F:
    p=F(1); dp=F(0); S=F(0); U=F(0)
    weight=F(1,2**n)
    for j in range(n+1):
        if j:
            f=(j-s)/j
            dp,p=dp*f-p/j,p*f
        S+=weight*abs(p); U+=weight*abs(dp); weight*=2
    B=F(1,L+s); H=F(1,L+s)
    for j in range(1,n+1):
        B*=F(j,L+s+j); H+=F(1,L+s+j)
    return B*(S*H+U)


def old_error_bound(M: int,m: int,A: int) -> F:
    """Bound for EVERY h-antiperiodic real input f with ||f||inf<=1.
    Includes integer s, rather than omitting entries that vanish for sine inputs.
    """
    h=M//2; r=phi(M)//2
    return sum((D_bound(3*m,m,F(r+v,h)) for v in range(1,h+1)),F(0))/(h*h*A)


def rational_coeffs(z: dict,new: bool) -> list[F]:
    W=z['Wp'] if new else z['W']
    A=z['Ap'] if new else z['A']
    out=[F(0) for _ in range(z['M'])]
    for k in range(1,z['T']+1):
        ell=max(0,(k-z['r']+z['h']-1)//z['h'])
        out[k%z['M']]+=F(W[ell],A*k*k)
    return out


def main() -> None:
    counts=dict(power_cases=0,power_prime_checks=0,projection_cases=0,
                projection_prime_checks=0,full_rational_cases=0,full_rational_coordinates=0)
    # Original binomial-power family: general-M coefficient concentration and p^kappa divisibility.
    for M in range(4,62,2):
        h=M//2;r=phi(M)//2
        for d in (1,2,4,8):
            B=h*d+r;T=2*h*d+r
            C=[comb(B+h*j,h*j) for j in range(d+1)]
            for kappa in (2,3,4,7):
                a=[comb(d,j)*C[j]**kappa for j in range(d+1)]
                A=sum(a);counts['power_cases']+=1
                assert F(A,a[-1]) <= (1+F(1,2**(kappa*h)))**d
                W=[0]*(d+2)
                for j in range(d,-1,-1):W[j]=W[j+1]+a[j]
                for p in primes(T):
                    if p>B:
                        J=(p-r+h-1)//h-d
                        assert W[J]%(p**kappa)==0
                        counts['power_prime_checks']+=1
    # Newly constructed projected Rodrigues family, including powers greater than four.
    for M in range(4,62,2):
        for m in (1,2,4,8):
            for kappa in (2,3,4,7):
                z=projection(M,m,kappa)
                counts['projection_cases']+=1
                counts['projection_prime_checks']+=len(z['primes'])
                if M in (14,18,22,30,42) and m in (2,8) and kappa in (2,3,4):
                    coeff=rational_coeffs(z,True)
                    P=prod(z['primes'])
                    assert all(gcd(c.denominator,P)==1 for c in coeff)
                    counts['full_rational_cases']+=1
                    counts['full_rational_coordinates']+=len(coeff)
    print('exact structural checks',counts,flush=True)
    rows=[]
    for M in (14,18,22,30,42):
        for m in (16,32,64):
            _,_,A=rodrigues(m)
            old=old_error_bound(M,m,A)
            for kappa in (2,3,4):
                z=projection(M,m,kappa)
                new=F(z['A'],z['Ap'])*old+z['correction_error']
                row=dict(M=M,m=m,kappa=kappa,T=z['T'],removed_primes=len(z['primes']),
                         normalization_increment=z['delta'],nonnegative_weights=z['positive'],
                         logA_per_m=log(z['Ap'])/m,
                         old_error_decay_per_m=-logf(old)/m,
                         projected_error_decay_per_m=-logf(new)/m,
                         correction_bound_lt_old=z['correction_error']<old,
                         log_max_bucket_modulus_per_m=log(max(z['mods']))/m
                         )
                # Display slopes are sufficient here. Exact arithmetic was used in new and old.
                rows.append(row)
                print({k:round(v,6) if isinstance(v,float) else v for k,v in row.items() if k not in ('max_bucket_prime_count','correction_bound_lt_old')},flush=True)
    result={'counts':counts,'rows':rows,
            'evidence':'Finite exact arithmetic checks support implementations, not the infinite-order conjecture. Errors are certified upper bounds, not lower bounds or measured true errors. No denominator-norm decay or eventual nonzero theorem is claimed for the projected family.'}
    Path(__file__).with_name('results.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')

if __name__=='__main__':main()
