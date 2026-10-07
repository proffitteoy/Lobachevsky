"""Certified Clausen values using integer, outward-rounded dyadic intervals.

No floating-point value is used to assert a sign.  Precision is global and
fixed for the duration of a run.  The formula and all tail bounds are proved
in REPORT_ZH.md. Python >=3.10; sympy is used only for exact Bernoulli numbers.
"""
from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction
from functools import lru_cache
from math import factorial

BITS = 256
SCALE = 1 << BITS
TERMS = 112
LOG_TERMS = 100


def ceildiv(a: int, b: int) -> int:
    if b <= 0:
        raise ValueError("positive denominator required")
    return -((-a) // b)


@dataclass(frozen=True)
class Interval:
    lo: int
    hi: int

    def __post_init__(self) -> None:
        if self.lo > self.hi:
            raise ValueError("inverted interval")

    @classmethod
    def rational(cls, x: int | Fraction) -> "Interval":
        x = Fraction(x)
        return cls((x.numerator*SCALE)//x.denominator,
                   ceildiv(x.numerator*SCALE, x.denominator))

    def __add__(self, other: "Interval" | int) -> "Interval":
        if isinstance(other, int):
            other = Interval.rational(other)
        return Interval(self.lo+other.lo, self.hi+other.hi)

    __radd__ = __add__

    def __neg__(self) -> "Interval":
        return Interval(-self.hi, -self.lo)

    def __sub__(self, other: "Interval" | int) -> "Interval":
        return self + (-other)

    def __rsub__(self, other: int) -> "Interval":
        return Interval.rational(other) - self

    def __mul__(self, other: "Interval" | int) -> "Interval":
        if isinstance(other, int):
            return self.scale(Fraction(other))
        p = (self.lo*other.lo, self.lo*other.hi,
             self.hi*other.lo, self.hi*other.hi)
        return Interval(min(p)//SCALE, ceildiv(max(p), SCALE))

    __rmul__ = __mul__

    def scale(self, c: Fraction) -> "Interval":
        c = Fraction(c)
        a, b = self.lo*c.numerator, self.hi*c.numerator
        return Interval(min(a,b)//c.denominator,
                        ceildiv(max(a,b), c.denominator))

    def reciprocal(self) -> "Interval":
        if self.lo <= 0 <= self.hi:
            raise ZeroDivisionError("interval contains zero")
        a = Fraction(SCALE*SCALE, self.hi)
        b = Fraction(SCALE*SCALE, self.lo)
        return Interval(a.numerator//a.denominator,
                        ceildiv(b.numerator,b.denominator))

    def __truediv__(self, other: "Interval" | int) -> "Interval":
        if isinstance(other, int):
            return self.scale(Fraction(1,other))
        return self*other.reciprocal()

    def __pow__(self, n: int) -> "Interval":
        if n < 0:
            return (self.reciprocal())**(-n)
        out, base = Interval.rational(1), self
        while n:
            if n & 1:
                out = out*base
            base = base*base
            n >>= 1
        return out

    def contains(self, x: Fraction) -> bool:
        return Fraction(self.lo,SCALE) <= x <= Fraction(self.hi,SCALE)

    def strictly_positive(self) -> bool:
        return self.lo > 0

    def abs_upper_int(self) -> int:
        return max(abs(self.lo),abs(self.hi))

    def json(self) -> dict:
        return {"lo":str(self.lo),"hi":str(self.hi),"denominator_power_of_two":BITS}

    def midpoint_float(self) -> float:
        """Heuristic proposals / human-readable display only."""
        return (self.lo+self.hi)/(2*SCALE)


def atan_inverse(n: int, terms: int = 140) -> Interval:
    if n < 2:
        raise ValueError("n >= 2 required")
    # Alternating series: its exact rational partial sum and one-sided remainder.
    total = sum((Fraction((-1)**j, (2*j+1)*n**(2*j+1))
                 for j in range(terms)), Fraction())
    remainder = Fraction((-1)**terms, (2*terms+1)*n**(2*terms+1))
    a,b = sorted((total,total+remainder))
    return Interval(Interval.rational(a).lo,Interval.rational(b).hi)


@lru_cache(None)
def pi_interval() -> Interval:
    return 16*atan_inverse(5)-4*atan_inverse(239)


def log_near_one(x: Fraction) -> Interval:
    """log(x) for exact 1 <= x <= 2, using atanh with an explicit tail."""
    if not Fraction(1) <= x <= Fraction(2):
        raise ValueError("range reduction failed")
    t = Interval.rational((x-1)/(x+1))
    t2 = t*t
    p, total = t, Interval.rational(0)
    for j in range(LOG_TERMS):
        total = total+p/(2*j+1)
        p = p*t2
    total = total*2
    # p encloses t^(2M+1). The tail is positive.
    tail = 2*p / ((1-t2)*(2*LOG_TERMS+1))
    return Interval(total.lo, total.hi+max(0,tail.hi))


@lru_cache(None)
def log_two() -> Interval:
    return log_near_one(Fraction(2))


def log_rational(x: Fraction) -> Interval:
    if x <= 0:
        raise ValueError("positive logarithm argument required")
    k = x.numerator.bit_length()-x.denominator.bit_length()
    def pow2(j: int) -> Fraction:
        return Fraction(1 << j) if j >= 0 else Fraction(1,1 << (-j))
    while x < pow2(k):
        k -= 1
    while x >= pow2(k+1):
        k += 1
    return log_near_one(x/pow2(k))+k*log_two()


def log_interval(x: Interval) -> Interval:
    if x.lo <= 0:
        raise ValueError("positive interval required")
    lo = log_rational(Fraction(x.lo,SCALE)).lo
    hi = log_rational(Fraction(x.hi,SCALE)).hi
    return Interval(lo,hi)


@lru_cache(None)
def even_zeta_values() -> tuple[Interval,...]:
    from sympy import bernoulli
    p = (2*pi_interval())**2
    pn = Interval.rational(1)
    vals = []
    for n in range(1,TERMS+1):
        pn = pn*p
        b = bernoulli(2*n)
        c = Fraction(abs(int(b.p)),int(b.q)*2*factorial(2*n))
        vals.append(pn.scale(c))
    return tuple(vals)


@lru_cache(None)
def clausen(a: int, N: int) -> Interval:
    """D(exp(2 pi i a/N)); signed, including nonprimitive residues."""
    if N < 3:
        raise ValueError("N >= 3 required")
    a %= N
    if a == 0 or 2*a == N:
        return Interval.rational(0)
    if 2*a > N:
        return -clausen(N-a,N)
    x = Fraction(a,N)
    theta = pi_interval().scale(2*x)
    power = x*x
    total = Interval.rational(0)
    for n,zeta in enumerate(even_zeta_values(),1):
        total = total+zeta.scale(power/Fraction(n*(2*n+1)))
        power *= x*x
    value = theta*(1-log_interval(theta)+total)
    tail_factor = 2*x**(2*TERMS+2)/Fraction((TERMS+1)*(2*TERMS+3))/(1-x*x)
    tail = theta.scale(tail_factor)
    return Interval(value.lo,value.hi+max(0,tail.hi))


def smoke_test() -> dict:
    import random
    rng = random.Random(7281)
    checks=0
    for _ in range(600):
        a = Fraction(rng.randint(-10000,10000),rng.randint(1,10000))
        b = Fraction(rng.randint(-10000,10000),rng.randint(1,10000))
        A,B=Interval.rational(a),Interval.rational(b)
        for out,actual in [(A+B,a+b),(A-B,a-b),(A*B,a*b), (A.scale(b),a*b)]:
            assert out.contains(actual)
            checks+=1
        if b:
            assert (A/B).contains(a/b)
            checks+=1
    assert pi_interval().lo > 3*SCALE
    assert pi_interval().hi < Fraction(22,7)*SCALE
    assert clausen(1,4).lo > Fraction(9,10)*SCALE
    assert clausen(1,4).hi < Fraction(92,100)*SCALE
    return {"rational_operation_containment_checks":checks,
            "precision_bits":BITS,"clausen_terms":TERMS,
            "log_terms":LOG_TERMS,"pi":pi_interval().json()}

if __name__ == '__main__':
    import json
    print(json.dumps(smoke_test(),indent=2))
