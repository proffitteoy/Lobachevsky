"""Exact N=12 even Chebyshev-band audit, including the explicit 2 by 2 determinant.

The coefficients use only Fraction.  These finite computations do not assume
that any tested direction is a zero period relation.
"""
from fractions import Fraction as F
from math import lcm, log, gcd
import argparse
import json

from audit_route8_sobolev import add, divmodp, integral_product, mul, scale, trim
from audit_route8_moving import L, den_lcm
from audit_route8_band import remove_small_primes


def chebyshev(maximum):
    out = [[F(1)]]
    if maximum:
        out.append([F(-1),F(2)])
    for k in range(1,maximum):
        out.append(add(scale(mul([F(-1),F(2)],out[-1]),2),scale(out[-2],-1)))
    return out


def even_adjoint(p):
    out = [F(0)]*(len(p)+1)
    for j,a in enumerate(p):
        out[j] -= 2*j*a
        out[j+1] += (2*j+1)*a
    return trim(out)


def evalp(p,x):
    out = F(0)
    for a in reversed(p):
        out=out*x+a
    return out


def q_polys(ts):
    qs=[[F(0)]]
    running=[F(1)]
    for m in range(1,len(ts)):
        if m>1:
            running=add(running,scale(ts[m-1],2))
        qs.append(add(scale(qs[-1],-1),scale(running,F(2,2*m-1))))
        assert even_adjoint(qs[-1])==add(ts[m],[F(-(-1)**m)])
    return qs


def odd_lcm(m):
    out=1
    for j in range(1,2*m,2):
        out=lcm(out,j)
    return out


def quadratic_denominator_ideal(pair):
    h=den_lcm(pair)
    a,b=(int(h*x) for x in pair)
    assert gcd(gcd(a,b),h)==1
    cancellation=gcd(h,a*a-3*b*b)
    return h*h//cancellation,cancellation


def audit(m):
    ts=chebyshev(m+1)
    qs=q_polys(ts)
    qm=evalp(qs[m],F(4,3))
    qn=evalp(qs[m+1],F(4,3))
    formula=sum(((-1)**(m-1-j)*(F(3**(j+1))-F(1,3**j))/(2*j+1)
                 for j in range(m)),F(0))
    assert qm==formula
    lm=F(3**(m+1))-F(1,3**m)
    lm/=2*m+1
    assert qm+qn==lm
    a=(-1)**m*qn/lm
    b=-(-1)**m*qm/lm
    residual=add(scale(ts[m],a),scale(ts[m+1],b))
    preimage=add(scale(qs[m],-a),scale(qs[m+1],-b))
    assert residual[0]==1
    assert evalp(preimage,F(4,3))==0
    assert even_adjoint(preimage)==add([F(1)],scale(residual,-1))
    hm,rem=divmodp(preimage,[F(4),F(-3)])
    assert not any(rem) and len(hm)<=m
    om=odd_lcm(m)
    dm=3**(2*m+1)-1
    pclear=om*dm
    assert all((pclear*x).denominator==1 for x in preimage+hm+residual)
    beta=(sum((2*x/F(2*j+1) for j,x in enumerate(hm)),F(0)),
          sum((x/F(2*j+2) for j,x in enumerate(hm)),F(0)))
    certificate=pclear*L(2*m)
    assert all((certificate*x).denominator==1 for x in beta)
    beta_den=den_lcm(beta)
    d_far=remove_small_primes(dm,2*m)
    retained=gcd(d_far,beta_den)
    half_at_zero=sum((a*F(2*(-1)**m,1-4*m*m),b*F(2*(-1)**(m+1),1-4*(m+1)**2)),F(0))
    half_at_one=sum((a*F(2,1-4*m*m),b*F(2,1-4*(m+1)**2)),F(0))
    # q=e_1: R'(0)/4=sqrt(3)/16 and -R(1)/2=-1-sqrt(3)/2.
    corrected=(beta[0]-half_at_one,beta[1]+half_at_zero/F(16)-half_at_one/F(2))
    # The sqrt(3)/16 coefficient follows from R'(0)=sqrt(3)/4.
    correction_certificate=pclear*L(2*m+5)*16
    assert all((correction_certificate*x).denominator==1 for x in corrected)
    # Integrate Chebyshev monomials directly to verify both half-weight formulas.
    for k in (m,m+1):
        lower=sum((2*x/F(2*j+1) for j,x in enumerate(ts[k])),F(0))
        assert lower==F(2,1-4*k*k)
        from audit_route8_sobolev import moment
        upper=sum((x*moment(j) for j,x in enumerate(ts[k])),F(0))
        assert upper==F(2*(-1)**k,1-4*k*k)
    directions=[]
    for q0,q1 in ((1,0),(1,-2),(1,1),(1,-1)):
        pair=((q0+q1)*beta[0],(q0-q1)*beta[1])
        ideal,cancellation=quadratic_denominator_ideal(pair)
        cp=((q0+q1)*corrected[0],(q0-q1)*corrected[1])
        ci,cc=quadratic_denominator_ideal(cp)
        hh=den_lcm(pair)
        aa,bb=(int(hh*x) for x in pair)
        directions.append({"q":[q0,q1],"true_denominator_ideal_norm_log_over_m":log(ideal)/m,
                           "scalar_squared_log_over_m":2*log(hh)/m,
                           "ideal_cancellation_log_over_m":log(cancellation)/m,
                           "far_D_divides_numerator_norm":(aa*aa-3*bb*bb)%d_far==0,
                           "endpoint_corrected_true_denominator_ideal_norm_log_over_m":log(ci)/m,
                           "endpoint_corrected_ideal_cancellation_log_over_m":log(cc)/m})
    return {"m":m,"a":str(a),"b":str(b),"a_float":float(a),"b_float":float(b),
            "q_m":str(qm),"L_m":str(lm),"P_complete_clearer_log_over_m":log(pclear)/m,
            "base_beta_coefficients":list(map(str,beta)),
            "base_actual_denominator_log_over_m":log(beta_den)/m,
            "base_scalar_certificate_log_over_m":log(certificate)/m,
            "explicit_cyclotomic_factor_log_over_m":log(dm)/m,
            "cyclotomic_far_factor_retained":retained==d_far,
            "cyclotomic_far_factor_cancelled_log":log(d_far//retained),
            "first_two_endpoint_correction_coefficients":list(map(str,corrected)),
            "first_two_endpoint_actual_denominator_log_over_m":log(den_lcm(corrected))/m,
            "true_ideal_directions":directions,
            "arcsine_normalized_norm_squared":str((a*a+b*b)/2),
            "all_exact_checks_pass":True}


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--output")
    args=parser.parse_args()
    records=[audit(m) for m in (16,32)]
    payload={"status":"exact even band audit passed","N":12,"q":[1,0],
             "note":"No tested direction is a zero period relation. These are finite arithmetic diagnostics.",
             "records":records}
    if args.output:
        with open(args.output,"w",encoding="utf-8") as stream:
            json.dump(payload,stream,ensure_ascii=False,indent=2)
            stream.write("\n")
    for row in records:
        print("m",row["m"],"a,b",row["a_float"],row["b_float"],
              "log actual denominator / m",row["base_actual_denominator_log_over_m"],
              "certificate / m",row["base_scalar_certificate_log_over_m"],
              "far cyclotomic factor retained",row["cyclotomic_far_factor_retained"])


if __name__=="__main__":
    main()
