"""Fixed proof identities only. No prime, rank, or determinant scan."""
import json, math
from functools import reduce
from pathlib import Path
import sympy as s

t = s.symbols('t')
alpha = s.Rational(1, 6)


def vp_int(n, p):
    n = abs(int(n))
    if n == 0:
        return math.inf
    ans = 0
    while n % p == 0:
        n //= p
        ans += 1
    return ans


def vp_rat(x, p):
    x = s.Rational(x)
    return vp_int(x.p, p) - vp_int(x.q, p)


def h_of(q):
    return ((1 if q % 6 == 1 else 5) * q - 1) // 6


def d_of(m, b, q):
    h = h_of(q)
    return int(m % q > h >= (m + b) % q)


checks = []
# All examples lie in the prescribed family; (m,b)=(2,5) is the counterexample.
for m, b, p, layers in [(2, 5, 7, [7]), (6, 1, 7, [7]), (12, 37, 7, [7, 49])]:
    A = m + b
    beta = [s.binomial(A, l) * s.binomial(m + alpha - 1, m-l) for l in range(m+1)]
    radial = s.expand(sum(beta[l] * t**l * (t-1)**(m-l) for l in range(m+1)))
    jacobi = s.expand(s.jacobi(m, b, alpha-1, 2*t-1))
    assert radial == jacobi
    c = 2**(m+vp_int(math.factorial(m),2)) * 3**(m+vp_int(math.factorial(m),3))
    coeff = s.Poly(c*radial,t).all_coeffs()
    assert all(z.q == 1 for z in coeff)
    gcd_mon = reduce(math.gcd, [int(z) for z in coeff])
    gcd_ber = reduce(math.gcd, [int(c*z) for z in beta])
    assert gcd_mon == gcd_ber
    layer_results = []
    for q in layers:
        h = h_of(q)
        vals = []
        for l in range(m+1):
            first = A//q-l//q-(A-l)//q
            second = (m-1-h)//q-(l-1-h)//q-(m-l)//q
            assert first in (0,1) and second in (0,1)
            assert first == int(l%q > A%q)
            assert second == int((m-l)%q > (m-h-1)%q)
            vals.append(first+second)
        assert min(vals) == d_of(m,b,q)
        layer_results.append({'q':q, 'h_q':h, 'd_q':d_of(m,b,q), 'min_layer_valuation':min(vals)})
    exact_v = min(vp_rat(z,p) for z in beta)
    assert exact_v == vp_int(gcd_mon,p)
    assert exact_v == sum(d_of(m,b,q) for q in layers)
    checks.append({'m':m,'b':b,'A':A,'target_prime':p,'radial_integerizer':str(c),
                   'monomial_and_Bernstein_gcd':str(gcd_mon),'target_prime_content_valuation':exact_v,
                   'layers':layer_results,'Jacobi_identity':True})
    if (m,b)==(2,5):
        assert c*radial == 7-602*t+2107*t*t
        checks[-1]['integer_polynomial']='7 - 602*t + 2107*t^2'

D = lambda d: 2*d*s.digamma(d+1)-s.digamma((d+1)/2)
parts = []
for a in [s.Rational(1,6),s.Rational(5,6)]:
    part = s.simplify(s.expand_func(D(a)-D(2*a)-D(s.Integer(1))+D(1+a)))
    parts.append(part)
closed = 2+8*s.pi/(3*s.sqrt(3))-s.log(432)
assert s.simplify(s.expand_log(sum(parts)-closed, force=True)) == 0
extra = 24*s.log(2)+12*s.log(3)
report={'check_type':'three fixed polynomial identities and two fixed prime-power layers; no prime/rank/determinant scan',
        'fixed_checks':checks,
        'closed_form_identity_verified':True,
        'C_1_6':str(s.N(parts[0],40)), 'C_5_6':str(s.N(parts[1],40)),
        'C_odd':str(s.N(closed,40)), 'norm_saving_4C':str(s.N(4*closed,40)),
        'old_integerization_upper_cost':str(s.N(extra,40)),
        'remaining_integerization_upper_cost_after_scalar_removal':str(s.N(extra-4*closed,40))}
out = Path(__file__).with_name('NATIVE_CONTENT_CHECKS.json')
out.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(report,ensure_ascii=False,indent=2))
