#!/usr/bin/env python3
from math import gcd
from fractions import Fraction
import json
from reduce_distribution import reduce_symbol,add_scaled,prime_divisors

def verify():
    pairs=frequency_checks=norm_checks=0
    # Compare antisymmetric root-of-unity expressions via exact remainders
    # modulo cyclotomic polynomials; use no floating point.
    for N in [4,6,8,10,12,14,18,20]:
        I=[a for a in range(1,(N+1)//2) if gcd(a,N)==1]
        q={a:(-1)**i*(i+1) for i,a in enumerate(I)}
        for s in [1,2,3,4,5,6,8]:
            if any(N%p for p in prime_divisors(s)):continue
            M=s*N; qp={}
            for a,v in q.items():add_scaled(qp,reduce_symbol(a,N,M),v)
            assert sum(abs(v) for v in qp.values())==s*s*sum(abs(v) for v in q.values())
            norm_checks+=1
            # Roots-of-unity sum: reduce exponents modulo M; for the
            # geometric cancellation retain the known coset identity
            # rather than assert a false identity in Q[C_M].
            import sympy as S
            x=S.Symbol('x'); cyclo=S.Poly(S.cyclotomic_poly(M,x),x,domain=S.QQ)
            for k in range(1,M+1):
                co={}
                for a,v in qp.items():
                    co[(a*k)%M]=co.get((a*k)%M,Fraction())+v
                    co[(-a*k)%M]=co.get((-a*k)%M,Fraction())-v
                if k%s==0:
                    for a,v in q.items():
                        co[(a*k)%M]=co.get((a*k)%M,Fraction())-s*s*v
                        co[(-a*k)%M]=co.get((-a*k)%M,Fraction())+s*s*v
                poly=S.Poly.from_dict({(j,):S.Rational(v.numerator,v.denominator) for j,v in co.items() if v},x,domain=S.QQ)
                assert poly.rem(cyclo).is_zero,(N,s,k)
                frequency_checks+=1
            pairs+=1
    return {'method':'exact rational cyclotomic polynomial remainders; no floating point',
      'pairs_N_s':pairs,'frequency_checks':frequency_checks,'l1_norm_checks':norm_checks,
      'result':'all checks passed','scope':'finite code check of exact all-parameter identity in SMOOTH_LIFT_OBSTRUCTION_ZH.md'}
if __name__=='__main__':print(json.dumps(verify(),indent=2))
