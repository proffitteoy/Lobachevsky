"""Exact audit of the displayed N=12 local example; no parameter scan."""
from fractions import Fraction as F
from math import gcd
import json
from functools import reduce


def add(a, b):
    c = [F(0)] * max(len(a), len(b))
    for i, v in enumerate(a):
        c[i] += v
    for i, v in enumerate(b):
        c[i] += v
    return trim(c)


def trim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def scale(a, k):
    return trim([k * v for v in a])


def mul(a, b):
    c = [F(0)] * (len(a) + len(b) - 1)
    for i, v in enumerate(a):
        for j, w in enumerate(b):
            c[i+j] += v*w
    return trim(c)


def ae(a):
    b = [F(0)] * (len(a)+1)
    for j, v in enumerate(a):
        b[j] -= 2*j*v
        b[j+1] += (2*j+1)*v
    return trim(b)


def cheb(n):
    a, b = [F(1)], [F(-1), F(2)]
    if n == 0:
        return a
    for _ in range(1, n):
        a, b = b, add(mul([F(-2), F(4)], b), scale(a, -1))
    return b


def val(a, x):
    return sum(v*x**j for j,v in enumerate(a))


def modq(a, p):
    assert a.denominator % p
    return (a.numerator * pow(a.denominator, -1, p)) % p


def audit():
    p0 = [F(-107,30), F(539,30), F(-192,5), F(24)]
    p1 = [F(-809,210), F(6683,210), F(-4349,35), F(1276,7), F(-88)]
    r0 = add(scale(cheb(2), F(-5,16)), scale(cheb(4), F(21,16)))
    r1 = add(scale(cheb(3), F(35,64)), scale(cheb(5), F(-99,64)))
    assert ae(p0) == add(r0, [F(-1)])
    assert ae(p1) == add(r1, [F(-1)])
    u = [F(2), F(-97), F(601), F(-1108), F(616)]
    assert add(p0, scale(p1, -1)) == scale(u, F(1,7))
    assert reduce(gcd, [abs(v.numerator) for v in u]) == 1
    assert val(u, 4) == 96014
    assert val(p0, 4) == F(9899,10)
    p = add(scale(u, val(p0,4)/val(u,4)), scale(p0,-1))
    h = [F(0)] * (len(p)-1)
    h[-1] = -p[-1]
    for j in range(len(h)-1, 0, -1):
        h[j-1] = 4*h[j]-p[j]
    assert mul(h, [F(4),F(-1)]) == p
    assert val(p,4) == 0
    assert [modq(5*v,5) for v in p] == [3,0,0,1,3]
    assert [modq(5*v,5) for v in h] == [2,3,2,2]
    # beta(q) = a*(q1+q5) + sqrt(3)*b*(q1-q5).
    a = F(2,3) * sum(v/F(2*j+1) for j,v in enumerate(p))
    b = F(1,8) * sum(v*(F(4,2*j+1)+F(2,2*j+2)) for j,v in enumerate(h))
    assert modq(25*a,5) == 0
    assert modq(25*b,5) == 1
    assert all((x*x-3) % 5 for x in range(5))
    return {
        "domain": "exact rational polynomial arithmetic and F_5",
        "parameter_instance": {"N":12,"m":2,"M":1,"external_point":4},
        "parameter_scan": False,
        "raw_inverse_identities": True,
        "contiguous_identity_and_primitive_content": True,
        "external_zero_and_exact_division": True,
        "final_mod_5_polynomials": True,
        "25_beta_mod_5": "sqrt(3)*(q1-q5)",
        "5_is_inert": True,
        "scope": "One exact local counterexample; no asymptotic claim and not in epsilon<=1/10."
    }


if __name__ == "__main__":
    print(json.dumps(audit(),ensure_ascii=False,indent=2))

