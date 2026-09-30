#!/usr/bin/env python3
"""Explicit confluent Mellin filters, exact orthogonality and height audit.
See REPORT_ZH.md. Run from this directory (imports verify.py).
"""
from fractions import Fraction as F
from math import factorial, comb, gcd, prod, floor
from functools import reduce
from pathlib import Path
import argparse,json,sys
if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(200000)
import mpmath as mp
from verify import make_problem, denominator_norm

def coeffs(h,n,shift=0):
    s=h-1;d=2*s*n
    # prime-to-h part of n!
    L=factorial(n);z=h;p=2
    while p*p<=z:
        if z%p==0:
            while z%p==0:z//=p
            while L%p==0:L//=p
        p+=1
    if z>1:
        while L%z==0:L//=z
    base=L**s
    A=[prod(h*(j+shift*n+k)+v for k in range(n) for v in range(1,h)) for j in range(d+1)]
    assert all(a%base==0 for a in A)
    c=[(-1)**j*comb(d,j)*(A[j]//base)**2 for j in range(d+1)]
    g=reduce(gcd,c)
    c=[a//g for a in c]
    return c,A

def cheb_bound(c):
    # x^j=4^-j*(binom(2j,j)+2 sum_{k=1}^j binom(2j,j-k) T_k(2x-1)).
    d=len(c)-1
    a=[sum((F(c[j]*comb(2*j,j-k),4**j) for j in range(k,d+1)),F(0))*(1 if k==0 else 2) for k in range(d+1)]
    assert sum(a)==sum(c)
    return sum(map(abs,a),F(0))

def mpf(x):return mp.mpf(x.numerator)/x.denominator if isinstance(x,F) else mp.mpf(x)

def run(max_n=3):
    mp.mp.dps=max(120,40+45*max_n);out=[];count=0
    cases=[(8,[1,-2]),(10,[1,-2]),(12,[1,-2]),(16,[1,-2,1,-1]),(30,[1,-2,1,-1])]
    for M,q in cases:
        h=M//2;r=len(q)
        for n in range(1,max_n+1):
            for sh in [-1,0,1]:
                c,A=coeffs(h,n,sh);d=len(c)-1;qm=sum((-1)**j*cj for j,cj in enumerate(c))
                assert qm>0
                checks=0
                if sh>=0:
                    for k in range(n):
                        for v in range(1,h):
                            alpha=F(v,h)+k+sh*n
                            assert sum((F(cj,1)/(alpha+j) for j,cj in enumerate(c)),F(0))==0
                            assert sum((F(cj,1)/(alpha+j)**2 for j,cj in enumerate(c)),F(0))==0
                            checks+=2
                    count+=checks
                bound=cheb_bound(c)/qm
                if sh>=0:
                    S=F(d*A[d-1]**2,A[d]**2)
                    bound=min(bound,F(1,2**floor(S)))
                K,inds,R,b,xis=make_problem(M,q,2*d+r+2)
                # Exact first nonzero shifted auxiliary. Existence within d+r is
                # proved in REPORT_ZH; most tested cases choose shift 0.
                aux=None;jstar=None
                for jstar in range(d+r+1):
                    ell=sum((ci*b[i+jstar] for i,ci in enumerate(c)),K.zero)
                    aux=-ell/(((-1)**jstar)*qm)
                    if aux:break
                assert aux
                Nd=denominator_norm(aux)
                C=M*sum(map(abs,q));delta=C*bound
                cert=Nd*delta*(C+delta)**(r-1)
                vals=aux.values();err=abs(xis[0]-vals[0])
                # This numerical check supplements, but does not prove, the bound.
                assert err <= mpf(delta)*(1+mp.mpf('1e-80'))
                row=dict(M=M,q=q,n=n,zero_shift=sh,degree=d,chosen_auxiliary_shift=jstar,
                    integer_coefficients=[str(x) for x in c],p_minus_one=str(qm),
                    bound_sup_ratio=str(bound),delta_certificate=str(delta),
                    denominator_norm=str(Nd),net_certificate=str(cert),
                    log_den=float(mp.log(Nd)),log_delta=float(mp.log(mpf(delta))),
                    log_net=float(mp.log(mpf(cert))),log_actual_error=float(mp.log(err)),
                    exact_orthogonality_checks=checks,auxiliary=aux.serial())
                out.append(row)
                print(f'M={M:2d} n={n} sh={sh:2d} d={d:3d} logden={row["log_den"]:8.2f} logdelta={row["log_delta"]:8.2f} logerr={row["log_actual_error"]:8.2f} lognet={row["log_net"]:8.2f}',flush=True)
    return dict(note='All polynomial identities, orthogonality checks, denominator ideals, and net certificates are exact. log_actual_error is numerical and is not a certificate.',precision_decimal=mp.mp.dps,orthogonality_checks=count,results=out)

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--max-n',type=int,default=3);ap.add_argument('--output',default='mellin_results.json');a=ap.parse_args()
    if not 1<=a.max_n<=10:ap.error('--max-n must be 1..10')
    Path(a.output).write_text(json.dumps(run(a.max_n),ensure_ascii=False,indent=2),encoding='utf-8')
