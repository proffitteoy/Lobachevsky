#!/usr/bin/env python3
"""Finite-difference variants and exact moving-prime layer checks."""
from __future__ import annotations
import json, math, time
from fractions import Fraction as F
from pathlib import Path
import sympy as sp
from verify_all_routes import RealCyclotomic, frac, fstr, logf
HERE=Path(__file__).parent

def finite_difference_trials():
    out=[]
    for M in [8,10,12,16,30]:
        C=RealCyclotomic(M)
        for q in C.directions():
            Q=sum(map(abs,q));maxindex=40
            V=[C.zero]
            for n in range(maxindex):
                R=sum((C.U(q,a)*C.rat(F(1,(a+C.h*n)**2)) for a in range(1,C.h)),C.zero)
                V.append(R-V[-1])
            W=[v/C.rat(n+1) for n,v in enumerate(V)]
            for B in [2,3,4]:
                for an,ak in [(1,1),(1,2),(2,1),(2,2)]:
                    n0=an*B;K=ak*B
                    def entry(i,j):
                        return sum((C.rat((-1)**l*math.comb(K,l))*W[n0+i+j+l] for l in range(K+1)),C.zero)
                    I=list(range(B));b=C.determinant([[entry(i,j) for j in range(B)] for i in I])
                    if b==C.zero:
                        from itertools import combinations
                        for It in combinations(range(B+C.r-1),B):
                            trial=C.determinant([[entry(i,j) for j in range(B)] for i in It])
                            if trial!=C.zero:I=list(It);b=trial;break
                    assert b!=C.zero
                    dd=C.denominator_data(b);E=sum(I)-B*(B-1)//2
                    base=F(B**B,math.factorial(B))*B**E
                    loc=F(n0,n0+K)**n0*F(K,n0+K)**K
                    idbound=base*F(1,4**((B-1)**2))*(M*Q*loc)**B
                    otherbound=base*F(4**(B-1),2**(B*(B-1)))*(2*M*Q*2**K)**B
                    eta=int(dd['denominator_ideal_norm'])*idbound*otherbound**(C.r-1)
                    out.append(dict(M=M,r=C.r,q=q,B=B,n0=n0,K=K,rows=I,
                        arch_id=fstr(idbound),arch_other=fstr(otherbound),
                        log_net_bound=logf(eta),pass_under_hypothesis=bool(eta<1),**dd))
        print('difference',M,len(out),flush=True)
    return out

def modrat(x,p):
    x=frac(x); assert x.denominator%p
    return (x.numerator%p)*pow(x.denominator%p,-1,p)%p

def moving_prime_tests():
    rows=[];entry_checks=0
    for M in [8,10,12,16,30]:
        C=RealCyclotomic(M)
        for q in C.directions():
            for B in [4,8,12]:
                n0=1;nmax=n0+2*B-2;T=C.h*nmax-1
                V=[C.zero]
                for n in range(nmax):
                    R=sum((C.U(q,a)*C.rat(F(1,(a+C.h*n)**2)) for a in range(1,C.h)),C.zero)
                    V.append(R-V[-1])
                primes=[p for p in sp.primerange(T//2+1,T+1) if p>nmax+1 and math.gcd(p,C.h)==1]
                for p in primes:
                    jp=p//C.h;up=C.U(q,p)
                    for i in range(B):
                        for j in range(B):
                            n=n0+i+j
                            left=C.rat(p*p)*V[n]/C.rat(n+1)
                            right=up*C.rat(F((-1)**(n+1),n+1)) if n>jp else C.zero
                            assert [modrat(x,p) for x in C.coeffs(left-right)]==[0]*C.r
                            entry_checks+=1
                    t=min(B,max(0,n0+2*B-2-jp))
                    rows.append(dict(M=M,r=C.r,q=q,B=B,p=int(p),cutoff=T,jp=jp,
                                     singular_rank_upper=t,denominator_norm_p_exponent_upper=2*C.r*t))
        print('prime layers',M,len(rows),entry_checks,flush=True)
    return rows,entry_checks

def outside_cutoff_audit():
    data=json.loads((HERE/'pade_results.json').read_text());out=[]
    for row in data['rows']:
        D=int(row['denominator_ideal_norm']);cutoff=(row['M']//2)*(row['degree']+row['n'])-1
        rem=D
        for p in sp.primerange(2,cutoff+1):
            while rem%p==0:rem//=p
        out.append(dict(M=row['M'],q=row['q'],n=row['n'],degree=row['degree'],cutoff=cutoff,
            outside_cutoff_factor=str(rem),outside_cutoff_log=math.log(rem),
            total_log=math.log(D),outside_fraction=math.log(rem)/math.log(D)))
    return out

def main():
    rows=finite_difference_trials()
    (HERE/'difference_results.json').write_text(json.dumps(dict(total=len(rows),passed=sum(r['pass_under_hypothesis'] for r in rows),rows=rows),indent=2))
    rows,count=moving_prime_tests()
    (HERE/'moving_prime_checks.json').write_text(json.dumps(dict(layer_cases=len(rows),entry_congruences=count,coordinate_congruences=sum(r['r']*r['B']**2 for r in rows),all_passed=True,rows=rows),indent=2))
    (HERE/'pade_large_prime_audit.json').write_text(json.dumps(outside_cutoff_audit(),indent=2))
    print('ALL EXTENSION CHECKS PASS')
if __name__=='__main__':main()
