"""Independent exact finite checks of the stated Newton valuation formulas.

No asymptotic claim is inferred from this finite verification.
"""
from fractions import Fraction as F
from math import comb, factorial, gcd
from functools import lru_cache
from pathlib import Path
import json


def rising(x,n):
    ans=F(1)
    for j in range(n):ans*=x+j
    return ans


def H(x,n):
    if n>=0:
        ans=F(1)
        for j in range(n):ans*=x-j
        return ans
    return 1/rising(x+1,-n)


@lru_cache(None)
def seed(ell,delta,c):
    return factorial(delta)*sum(
        rising(7*c-delta+1,3*ell+j)*H(3*c-delta,ell-j)
        /(factorial(4*ell+delta-j)*rising(4*c-delta+1,j))
        for j in range(4*ell+delta+1))


def difference(J,k,delta,c):
    return sum((-1)**(k-i)*comb(k,i)*seed(J+i,delta,c) for i in range(k+1))


def generalized_binomial(x,k):
    return H(x,k)/factorial(k)


def interp(m,J,L,delta,c):
    return sum(generalized_binomial(m-c-J,k)*difference(J,k,delta,c)
               for k in range(L+1))


def vp_integer(a,p):
    assert a
    a=abs(a)
    out=0
    while a%p==0:
        out+=1
        a//=p
    return out


def vp(x,p):
    x=F(x)
    assert x
    return vp_integer(x.numerator,p)-vp_integer(x.denominator,p)


def run():
    counts={"seed_valuations":0,"difference_valuations":0,"interpolant_valuations":0}
    records=[]
    configurations=[(10,1,5),(20,1,5),(22,1,11),(26,1,13),
                    (30,1,5),(34,1,17),(38,1,19),(50,1,5),
                    (20,2,5),(20,4,5),(30,3,5),(50,5,5),(70,7,5)]
    for M,t,p in configurations:
        h=M//2
        r=sum(gcd(a,M)==1 for a in range(1,M))//2
        D=4*h
        assert M%t==0 and 1<=t<=r
        d=D//t
        e=vp_integer(d,p)
        omega_list=[omega for omega in range(D) if gcd(omega-r,D)==t]
        assert len(omega_list)==sum(gcd(a,d)==1 for a in range(1,d))
        for omega in omega_list:
            c=F(omega-r,D)
            delta=omega//h
            assert c.denominator==d
            for ell in range(6):
                expected=-4*ell*e-vp_integer(factorial(4*ell+delta),p)+vp_integer(factorial(delta),p)
                assert vp(seed(ell,delta,c),p)==expected
                counts["seed_valuations"]+=1
            for J,k in [(0,1),(1,1),(1,3),(2,3)]:
                assert vp(difference(J,k,delta,c),p)==vp(seed(J+k,delta,c),p)
                counts["difference_valuations"]+=1
            for J,L in [(0,2),(1,2),(2,3)]:
                m=(t+1)*(J+L)+1
                value=interp(m,J,L,delta,c)
                expected=-(4*J+5*L)*e-vp_integer(factorial(L),p)-vp_integer(factorial(4*(J+L)+delta),p)+vp_integer(factorial(delta),p)
                actual=vp(value,p)
                assert actual==expected
                counts["interpolant_valuations"]+=1
                records.append({"M":M,"t":t,"d":d,"p":p,"omega":omega,"J":J,"L":L,"m":m,
                                "valuation":actual,"numerator":str(value.numerator),
                                "denominator":str(value.denominator)})
    target=Path(__file__).with_name('newton_valuation_results.json')
    target.write_text(json.dumps({"status":"finite_exact_checks_passed_not_an_asymptotic_proof",
                                 "counts":counts,"records":records},ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({"status":"passed","counts":counts,"output":str(target)},ensure_ascii=False))


if __name__=='__main__':run()
