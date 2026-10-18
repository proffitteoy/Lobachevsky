"""Exact arithmetic checks for the N=12 certificate bounds.
Assertions must be enabled. This does not certify the conjecture or an infinite budget.
"""
from __future__ import annotations
import argparse
from fractions import Fraction as F
import hashlib
import json
import math
from pathlib import Path
import platform
import sympy as sp

HERE = Path(__file__).resolve().parent


def add(x, y):
    return x[0]+y[0], x[1]+y[1]


def scale(x, c):
    return x[0]*c, x[1]*c


def multiply(x, y):
    return x[0]*y[0]+3*x[1]*y[1], x[0]*y[1]+x[1]*y[0]


def prefixes(limit, a, b):
    U = [(0,0), (a,0), (0,b), (2*a,0), (0,b), (a,0),
         (0,0), (-a,0), (0,-b), (-2*a,0), (0,-b), (-a,0)]
    s1, s2 = [(F(0),F(0))], [(F(0),F(0))]
    for k in range(1, limit+1):
        s1.append(add(s1[-1],scale(U[k%12],F(1,k))))
        s2.append(add(s2[-1],scale(U[k%12],F(1,k*k))))
    return s1, s2


def entry(s1, s2, i, j, shift=0):
    if i == j:
        return scale(s2[12*i+shift],-1)
    return scale(add(s1[12*j+shift],scale(s1[12*i+shift],-1)),F(1,12*(j-i)))


def modq(x, p):
    return x.numerator*pow(x.denominator,-1,p) % p


def modpair(x, p):
    return tuple(modq(v,p) for v in x)


def norm(x):
    return x[0]**2-3*x[1]**2


def block_polynomials():
    a,b,z=sp.symbols("a b z")
    s1,s2=prefixes(35,a,b)
    records=[]
    for v in range(12):
        record={"v":v}
        for size in (2,3):
            mat=sp.Matrix([[sum(u*w for u,w in zip(entry(s1,s2,i,j,v),(1,z)))
                            for j in range(size)] for i in range(size)])
            det=sp.Poly(sp.expand(mat.det()),z).rem(sp.Poly(z*z-3,z)).as_expr()
            rational=sp.expand(det).coeff(z,0)
            radical=sp.expand(det).coeff(z,1)
            if size==2:
                coeff=[rational.coeff(a,2),radical.coeff(a,1).coeff(b,1),
                       rational.coeff(b,2)]
                assert all(c != 0 for c in coeff)
                record["size2_coefficients"]=[str(c) for c in coeff]
            else:
                alpha=rational.coeff(a,3)
                gamma=rational.coeff(a,1).coeff(b,2)
                beta=radical.coeff(a,2).coeff(b,1)
                delta=radical.coeff(b,3)
                resultant=alpha*delta-beta*gamma
                assert resultant != 0
                record["size3_coefficients"]=[str(c) for c in (alpha,gamma,beta,delta)]
                record["size3_cross_product"]=str(resultant)
        records.append(record)
    scalar_a=[s2[v][0].coeff(a) for v in range(1,12)]
    assert all(x>0 for x in scalar_a)
    return records,[str(x) for x in scalar_a]


def scaled_matrix_checks():
    result=[]
    for p in (29,31,37,41,43,47):
        for n in (5*p//4+1, 9*p//4+1):
            assert 12*(n-1)<p*p and n<3*p and p<12*n/13
            for a,b in ((3,-1),(-1,3)):
                s1,s2=prefixes(12*(n-1),a,b)
                ap,bp={1:(a,b),5:(a,-b),7:(-a,b),11:(-a,-b)}[p%12]
                t1,t2=prefixes(35,ap,bp)
                for i in range(n):
                    for j in range(n):
                        actual=modpair(scale(entry(s1,s2,i,j),p*p),p)
                        if i%p != j%p:
                            expected=(0,0)
                        else:
                            v=12*(i%p)//p
                            expected=modpair(entry(t1,t2,i//p,j//p,v),p)
                        assert actual==expected
                bad=[]
                for i in range(min(p,n)):
                    indices=list(range(i,n,p))
                    v=12*i//p
                    m=len(indices)
                    if m==1:
                        det=entry(t1,t2,0,0,v)
                        is_bad=modq(norm(det),p)==0
                    else:
                        z=sp.Symbol("z")
                        mat=sp.Matrix([[sum(u*w for u,w in zip(entry(t1,t2,r,c,v),(1,z)))
                                        for c in range(m)] for r in range(m)])
                        det=sp.Poly(sp.expand(mat.det()),z).rem(sp.Poly(z*z-3,z)).as_expr()
                        detpair=(F(det.coeff(z,0)),F(det.coeff(z,1)))
                        is_bad=modq(norm(detpair),p)==0
                    if is_bad:
                        bad.append({"residue":i,"v":v,"size":m})
                result.append({"p":p,"p_mod_12":p%12,"n":n,"a":a,"b":b,
                               "matrix_entries_checked":n*n,"bad_blocks":bad,
                               "all_branches_valuation":None if bad else -2*n})
    return result


def constants():
    # pi < 22/7 and sum 1/k^2 < 2 suffice for the Hilbert block norm bound.
    assert F(22,7)/12<F(7,8)
    assert F(2,144)<F(1,64)  # off-diagonal row tail squared
    assert F(7,4)**2>3
    rho=F(5,2)
    semimajor_sum=(rho+1/rho)/2
    distance=(F(3,2)-semimajor_sum)/2
    assert semimajor_sum==F(29,20) and distance==F(1,40)
    L=(1+semimajor_sum)/2
    assert L==F(49,40) and L<F(5,4)
    assert 1+F(5,4)**2<3 and F(7,4)*F(5,4)<3
    C=2*6*40**4*rho/(rho-1)
    assert C==20*40**4
    barrier2=4*(F(12,13)-F(1,2))
    barrier3=4*(F(12,13)-F(1,3))
    assert barrier2==F(22,13) and barrier3==F(92,39)
    # log 4 < 3/2 < 22/13 follows from exp(3/2)>4 by a finite positive series.
    assert sum(F(3,2)**k/math.factorial(k) for k in range(5))>4
    # log(4 sqrt(5/2)) < 2 < 92/39: exp(4)>40.
    assert sum(F(4)**k/math.factorial(k) for k in range(7))>40
    return {"old_barrier":str(barrier2),"size3_barrier":str(barrier3),
            "rho":str(rho),"kernel_chebyshev_constant_over_Q":str(C),
            "full_certificate_constant_over_Q_squared":str(C*F(26,3))}


def run():
    blocks,scalar=block_polynomials()
    cases=scaled_matrix_checks()
    return {"status":"passed","scope":"exact finite algebra and matrix reductions; asymptotic proofs in report",
            "python":platform.python_version(),"sympy":sp.__version__,"blocks":blocks,
            "positive_scalar_a_coefficients":scalar,"cases":cases,"constants":constants(),
            "script_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled.")
    parser=argparse.ArgumentParser()
    parser.add_argument("--output",type=Path,required=True)
    args=parser.parse_args()
    if args.output.exists():
        raise FileExistsError(args.output)
    data=run()
    with args.output.open("x",encoding="utf-8") as out:
        json.dump(data,out,indent=2,ensure_ascii=False)
        out.write("\n")
    print(json.dumps({"status":data["status"],"cases":len(data["cases"]),
                      "matrix_entries":sum(c["matrix_entries_checked"] for c in data["cases"]),
                      "bad_prime_cases":sum(bool(c["bad_blocks"]) for c in data["cases"])}))

