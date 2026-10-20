"""Targeted exact audit of the fixed-width Jacobi band suggested by structural_fusion.

Only N=12 and m=16,32 are tested; finite values are diagnostics, not rates.
The script also measures whether moving endpoint corrections cancel the
actual denominator factors of the same uncorrected auxiliary number.
"""
from fractions import Fraction as F
from math import lcm, log
import argparse
import json

from audit_route8_sobolev import (
    add, adjoint, constraint_and_ell, divmodp, dot, integral_product, inv, ip,
    jacobi, mul, mv, reduce_adjoint, scale,
)
from audit_route8_moving import L, den_lcm, source_coeffs, translate_one_minus, window


def band(D, m):
    t = len(D)-1
    k = t+2
    d = m+k-1
    cols, _ = constraint_and_ell(D, [[F(0)]], d)
    ps = [jacobi(m+j) for j in range(k)]
    B = [[sum((p[i]*cols[i][a] for i in range(len(p))), F(0)) for p in ps]
         for a in range(k)]
    a = mv(inv(B), [F(1)]+[F(0)]*(k-1))
    residual = [F(0)]
    for c, p in zip(a, ps):
        residual = add(residual, scale(p, c))
    assert residual[0] == 1
    assert mv(B, a) == [F(1)]+[F(0)]*(k-1)
    pre, rem = reduce_adjoint(add([F(1)], scale(residual, -1)))
    assert not any(rem)
    hn, rem = divmodp(pre, D)
    assert not any(rem) and len(hn) <= m
    assert adjoint(mul(D, hn)) == add([F(1)], scale(residual, -1))
    assert all(ip(residual, [F(0)]*j+[F(1)]) == 0 for j in range(m))
    residual_norm_sq = ip(residual, residual)
    jacobi_norm_sq = sum((a[j]**2 * F(2,4*(m+j)+1) for j in range(k)), F(0))
    assert residual_norm_sq == jacobi_norm_sq
    return d, residual, hn, a, residual_norm_sq


def remove_small_primes(n, bound):
    sieve = [True]*(bound+1)
    for p in range(2, bound+1):
        if sieve[p]:
            for j in range(2*p, bound+1, p):
                sieve[j] = False
            while n % p == 0:
                n //= p
    return n


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output")
    args = parser.parse_args()
    D = [F(1),F(0),F(-3,4)]
    U = [[F(1,2)],[F(0),F(1,4)]]  # q=e_1; conjugation supplies q=e_5.
    records = []
    for m in (16,32):
        d, residual, hn, aa, rnorm = band(D,m)
        beta = tuple(integral_product(uk, hn) for uk in U)
        baseden = den_lcm(beta)
        hclear = den_lcm(residual+hn)
        source = [source_coeffs(D,uk,m//4+2) for uk in U]
        cases = []
        for M in (0,m//8,m//4):
            vc = [mul(window(1,M),translate_one_minus(pair[1][:M+1])) for pair in source]
            corrected = tuple(beta[j]+integral_product(vc[j],residual) for j in range(2))
            newden = den_lcm(corrected)
            certificate = hclear*4*(8**M)*L(2*M+1)*L(d+2*M+2)
            assert all((certificate*a).denominator == 1 for a in corrected)
            support_bound = max(2*d+1,d+2*M+2)
            far_old = remove_small_primes(baseden,support_bound)
            far_new = remove_small_primes(newden,support_bound)
            from math import gcd
            retained = gcd(far_old,far_new)
            cases.append({"M":M,"actual_denominator_log_over_m":log(newden)/m,
                          "beta_coefficients":list(map(str,corrected)),
                          "far_prime_support_threshold":support_bound,
                          "old_far_denominator_log":log(far_old),
                          "new_far_denominator_log":log(far_new),
                          "old_far_factor_retained_exactly":retained==far_old,
                          "old_far_factor_cancelled_log":log(far_old//retained),
                          "complete_clearer_pass":True})
        records.append({"m":m,"d":d,"band_coefficients":list(map(str,aa)),
                        "band_coefficients_float":list(map(float,aa)),
                        "residual_norm_squared":str(rnorm),
                        "residual_norm_squared_float":float(rnorm),
                        "base_beta_coefficients":list(map(str,beta)),
                        "base_actual_denominator_log_over_m":log(baseden)/m,
                        "moving_cases":cases})
    payload={"status":"targeted exact band audits passed","N":12,"q":[1,0],
             "note":"No tested direction is a period relation. Observed denominator quotients are not asymptotic lower bounds.",
             "records":records}
    if args.output:
        with open(args.output,"w",encoding="utf-8") as out:
            json.dump(payload,out,ensure_ascii=False,indent=2)
            out.write("\n")
    for row in records:
        print("m",row["m"],"base log denominator / m",row["base_actual_denominator_log_over_m"],
              "norm squared",row["residual_norm_squared_float"])
        for case in row["moving_cases"]:
            print("  M",case["M"],"corrected log denominator / m",case["actual_denominator_log_over_m"],
                  "far old factor retained",case["old_far_factor_retained_exactly"])


if __name__=="__main__":
    main()
