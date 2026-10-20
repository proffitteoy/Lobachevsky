"""Exact arithmetic audit of simultaneous endpoint annihilation in a Chebyshev band.

This constructs the Cauchy weights explicitly, then enforces the N=12
polynomial divisibility with a two-dimensional system. No tested direction
is assumed to be a zero relation.
"""
from fractions import Fraction as F
from math import comb, prod, log
import argparse
import json

from audit_route8_sobolev import add, divmodp, scale
from audit_route8_moving import L, den_lcm, translate_one_minus
from audit_route8_even_band import chebyshev, q_polys, evalp, even_adjoint, quadratic_denominator_ideal


def weights(m,M):
    xs=[(m+2*j)**2 for j in range(M+1)]
    out=[]
    for j,x in enumerate(xs):
        numerator=prod((F(x)-F((2*l+1)**2,4) for l in range(M)),start=F(1))
        denominator=prod((x-xs[i] for i in range(M+1) if i!=j),start=1)
        out.append((-1)**m*numerator/denominator)
    assert sum(out,F(0))==(-1)**m
    for l in range(M):
        assert sum((out[j]/(F(x)-F((2*l+1)**2,4)) for j,x in enumerate(xs)),F(0))==0
    clearer=64**M*(2*M+1)*comb(m+2*M,2*M+1)
    assert all((clearer*a).denominator==1 for a in out)
    return out,clearer


def filter_polys(m,M,ts,qs):
    aa,clearer=weights(m,M)
    residual=[F(0)]
    inverse=[F(0)]
    for j,a in enumerate(aa):
        residual=add(residual,scale(ts[m+2*j],a))
        inverse=add(inverse,scale(qs[m+2*j],a))
    assert residual[0]==1
    assert translate_one_minus(residual)==scale(residual,(-1)**m)
    assert even_adjoint(inverse)==add(residual,[F(-1)])
    for h in range(M):
        assert sum((2*a/F(2*(k+h)+1) for k,a in enumerate(residual)),F(0))==0
    h=M
    value=sum((2*a/F(2*(k+h)+1) for k,a in enumerate(residual)),F(0))
    absolute_closed=F(prod(range(1,2*M+2)),2**(2*M+1))
    absolute_closed/=prod((F((m+2*j)**2)-F((2*M+1)**2,4) for j in range(M+1)),start=F(1))
    assert abs(value)==abs(absolute_closed)
    return residual,inverse,aa,clearer,value


def audit(m,M):
    ts=chebyshev(m+2*M+2)
    qs=q_polys(ts)
    filters=[filter_polys(m+2*u,M,ts,qs) for u in range(2)]
    vals=[evalp(row[1],F(4,3)) for row in filters]
    assert vals[1]!=vals[0]
    mixing=[vals[1]/(vals[1]-vals[0]),-vals[0]/(vals[1]-vals[0])]
    residual=[F(0)]
    inverse=[F(0)]
    for u in range(2):
        residual=add(residual,scale(filters[u][0],mixing[u]))
        inverse=add(inverse,scale(filters[u][1],-mixing[u]))
    assert residual[0]==1
    assert even_adjoint(inverse)==add([F(1)],scale(residual,-1))
    hm,rem=divmodp(inverse,[F(4),F(-3)])
    assert not any(rem)
    for h in range(M):
        assert sum((2*a/F(2*(k+h)+1) for k,a in enumerate(residual)),F(0))==0
    beta=(sum((2*a/F(2*k+1) for k,a in enumerate(hm)),F(0)),
          sum((a/F(2*k+2) for k,a in enumerate(hm)),F(0)))
    pclear=den_lcm(inverse+residual)
    assert all((pclear*a).denominator==1 for a in hm)
    d=len(residual)-1
    certificate=pclear*L(2*d+1)
    assert all((certificate*a).denominator==1 for a in beta)
    qrel=(-beta[0],3*beta[1])
    normden,cancellation=quadratic_denominator_ideal(qrel)
    return {"m":m,"M":M,"degree":d,"mixing":list(map(str,mixing)),
            "mixing_float":list(map(float,mixing)),
            "endpoint_filter_coefficients_log_l1":log(sum(abs(a) for a in filters[0][2])),
            "endpoint_filter_clearer_log":log(filters[0][3]),
            "first_surviving_endpoint_moment":str(filters[0][4]),
            "base_beta_coefficients":list(map(str,beta)),
            "actual_denominator_log_over_m":log(den_lcm(beta))/m,
            "actual_denominator_log_over_degree":log(den_lcm(beta))/d,
            "relation_test_q":[1,-2],
            "true_ideal_norm_log_over_m_for_q":log(normden)/m,
            "true_ideal_norm_log_over_degree_for_q":log(normden)/d,
            "certificate_log_over_m":log(certificate)/m,
            "all_exact_checks_pass":True}


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--output")
    args=parser.parse_args()
    records=[audit(16,4),audit(32,8)]
    payload={"status":"exact simultaneous endpoint filters and divisibility passed","N":12,
             "note":"No tested q is a zero relation; arithmetic ratios are finite diagnostics, not asymptotic bounds.",
             "records":records}
    if args.output:
        with open(args.output,"w",encoding="utf-8") as out:
            json.dump(payload,out,ensure_ascii=False,indent=2)
            out.write("\n")
    for row in records:
        print("m,M,degree",row["m"],row["M"],row["degree"],
              "actual denominator log/m",row["actual_denominator_log_over_m"],
              "true ideal log/m",row["true_ideal_norm_log_over_m_for_q"],
              "first surviving moment",row["first_surviving_endpoint_moment"])


if __name__=="__main__":
    main()
