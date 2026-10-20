"""Exact finite-field certificates and high-precision complete-fiber checks.

All q here are genuine nonzero-period directions.  The numerical check retains
the actual period term and subtracts it explicitly; it never assumes a false
zero relation.  Algebraic certificates prove kappa_t != 1 by evaluating the
exact squared-chord expression for kappa_t**D at split finite primes.
"""
from fractions import Fraction as F
from math import gcd, lcm, isqrt
from collections import defaultdict
import json
import sys
from pathlib import Path
import mpmath as mp

sys.path.insert(0, str(Path(__file__).resolve().parent / 'route5-audit'))
from exact_square_root import CyclotomicRing


def convolution(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return out


def coefficients(Q, J):
    out = [-1, 1]
    for r in range(1, J+1):
        out = convolution(out, [-1, Q**(2*r-1)])
    return out


def fq(x):
    return mp.mpf(x.numerator) / x.denominator


def constant_exponents(N, q, Q, J, b0, mu, t):
    """kappa_t**D = product (2-zeta**k-zeta**(-k))**exponent.

    The B1 lower-end terms cancel exactly by r <-> d+1-r.  All exponents
    are integer, checked here without floating arithmetic.
    """
    D = Q**(J+1)
    A0 = lcm(*q)
    modulus = N*A0*b0*D
    out = defaultdict(int)
    for j, cj in enumerate(coefficients(Q, J)):
        d = Q**j
        for a, qa in q.items():
            e = a*qa
            c = F(a*b0, N)
            for r in range(1, d+1):
                tau = F(2*r-1, 2*d)
                R = (a*t*(2*r-1)) % d
                omega = F(R, d)
                if R:
                    power = e*D*cj*(tau-F(1, 2))
                    assert power.denominator == 1
                    root_power = modulus*(omega+c)
                    assert root_power.denominator == 1
                    k = root_power.numerator % modulus
                    assert k
                    out[min(k, modulus-k)] += power.numerator
                # h is the actual integer zero of sin(pi*(omega+c*x)).
                for h in range(1, (omega+c).__floor__()+1):
                    rho = (F(h)-omega)/c
                    if not (0 < rho < 1):
                        continue
                    root_power = modulus*(tau-mu*rho)
                    assert root_power.denominator == 1
                    k = root_power.numerator % modulus
                    assert k
                    out[min(k, modulus-k)] += e*D*cj
    return modulus, {k: e for k, e in sorted(out.items()) if e}


def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p)+1))


def distinct_prime_divisors(n):
    out = []
    for p in range(2, isqrt(n)+1):
        if n % p == 0:
            out.append(p)
            while n % p == 0:
                n //= p
    if n > 1:
        out.append(n)
    return out


def primitive_root_of_order(modulus, p):
    assert prime(p) and (p-1) % modulus == 0
    factors = distinct_prime_divisors(modulus)
    for g in range(2, p):
        z = pow(g, (p-1)//modulus, p)
        if all(pow(z, modulus//r, p) != 1 for r in factors):
            assert pow(z, modulus, p) == 1
            return z
    raise AssertionError('missing root')


def nonidentity_certificate(modulus, powers):
    if not powers:
        return None
    for multiplier in range(1, 5000):
        p = modulus*multiplier+1
        if not prime(p):
            continue
        z = primitive_root_of_order(modulus, p)
        value = 1
        for k, e in powers.items():
            delta = (2-pow(z, k, p)-pow(z, (-k) % modulus, p)) % p
            assert delta
            value = value*pow(delta, e, p) % p
        if value != 1:
            return {'split_prime': p, 'root_exact_order': modulus,
                    'root_mod_prime': z, 'kappa_to_D_mod_prime': value,
                    'conclusion': 'kappa**D != 1 exactly, hence kappa != 1'}
    raise AssertionError('no nonidentity certificate in fixed search')


def log_constant(modulus, powers, D):
    return sum(e*mp.log(4*mp.sin(mp.pi*k/modulus)**2)
               for k, e in powers.items())/D


def bernoulli_polynomial(k, x):
    return sum(mp.binomial(k, j)*mp.bernoulli(j)*x**(k-j)
               for j in range(k+1))


def cot_derivative(k, x):
    # polynomial in y=cot(x), using d/dx=-(1+y^2)d/dy.
    polynomial = [0, 1]
    for _ in range(k):
        derivative = [i*c for i, c in enumerate(polynomial)][1:]
        out = [0]*(len(derivative)+2)
        for i, c in enumerate(derivative):
            out[i] -= c
            out[i+2] -= c
        polynomial = out
    y = mp.cot(x)
    return sum(c*y**i for i, c in enumerate(polynomial))


def inverse_coefficient(N, q, Q, J, b0, t, k):
    total = mp.mpf('0')
    for j, cj in enumerate(coefficients(Q, J)):
        d = Q**j
        for a, qa in q.items():
            for r in range(1, d+1):
                tau = mp.mpf(2*r-1)/(2*d)
                omega = mp.mpf((a*t*(2*r-1)) % d)/d
                c = mp.mpf(a*b0)/N
                total += (cj*a**(k+1)*qa*bernoulli_polynomial(k+1, tau)
                          *cot_derivative(k-1, mp.pi*(omega+c)))
    return 2/mp.factorial(k+1)*(mp.pi*b0/N)**k*total


def volume_coefficient(Q, J, t):
    return sum(F(cj*Q**j, (Q**j//gcd(Q**j, t))**2)
               for j, cj in enumerate(coefficients(Q, J)))


def period(N, q, b0=1):
    return sum(qa*mp.im(mp.polylog(2, mp.exp(2j*mp.pi*a*b0/N)))/2
               for a, qa in q.items())


def direct_log_U(N, q, Q, J, m, b):
    S = sum(a*qa for a, qa in q.items())
    result = mp.mpf('0')
    for j, cj in enumerate(coefficients(Q, J)):
        length = Q**j*m
        denom = 2*N*length
        value = -S*mp.log(2)
        for a, qa in q.items():
            value += 2*a*qa*sum(
                mp.log(abs(2*mp.sin(mp.pi*((a*b*(2*k-1)) % denom)/denom)))
                for k in range(1, length+1))
        result += cj*value
    return result


def exact_root_sign(N, q, Q, J, m, b):
    # The common phase i^((1-b)SmC(Q)) is +1 for the admissible prime-scale
    # construction.  Hence the sign is the weighted sum of actual sine floors.
    C_at_Q = sum(cj*Q**j for j, cj in enumerate(coefficients(Q, J)))
    S = sum(a*qa for a, qa in q.items())
    assert ((1-b)*S*m*C_at_Q) % 4 == 0
    parity = 0
    for j, cj in enumerate(coefficients(Q, J)):
        length = Q**j*m
        for a, qa in q.items():
            parity += a*qa*cj*sum(
                (a*b*(2*k-1))//(2*N*length)
                for k in range(1, length+1))
    return -1 if parity % 2 else 1


def certify_chord_identity(modulus, powers, ring_cache):
    if not powers:
        return {'method': 'literal zero exponent vector'}
    ring = ring_cache.setdefault(modulus, CyclotomicRing(modulus))
    common = gcd(*powers.values())
    value = ring.one
    for k, e in powers.items():
        delta = ring.add([F(2)], ring.cosine2(k), -1)
        value = ring.mul(value, ring.power(delta, e//common))
    assert value == ring.one
    return {'method': 'exact rational quotient ring modulo cyclotomic polynomial',
            'cyclotomic_modulus': modulus, 'degree': ring.degree,
            'common_exponent_removed': common,
            'reduced_product_exactly_one': True}


def N12_checks():
    N, q, Q, J, b0 = 12, {1: 1, 5: -1}, 13, 1, 1
    D = Q**2
    Xi = period(N, q)
    rows = []
    top_constants = {}
    # The top relative fiber has t=13h.  Its effective d is 13 and m'=13m,
    # so m=31 and 61 give exactly the same constants (both are 1 mod 5).
    labels = list(range(0, D, Q)) + [1, 14, 27]
    for m in (31, 61):
        for t in labels:
            if gcd(b0+2*N*m*t, D) != 1:
                continue
            modulus, powers = constant_exponents(N, q, Q, J, b0, m, t)
            K = log_constant(modulus, powers, D)
            L1 = inverse_coefficient(N, q, Q, J, b0, t, 1)
            L2 = inverse_coefficient(N, q, Q, J, b0, t, 2)
            L3 = inverse_coefficient(N, q, Q, J, b0, t, 3)
            actual = direct_log_U(N, q, Q, J, m, b0+2*N*m*t)
            H = volume_coefficient(Q, J, t)
            centered = actual+2*N*m/(mp.pi*b0)*fq(H)*Xi
            error1 = centered-K-L1/m
            error2 = error1-L2/m**2
            error3 = error2-L3/m**3
            if t % Q == 0:
                if t in top_constants:
                    assert abs(K-top_constants[t]) < mp.mpf('1e-80')
                top_constants[t] = K
            rows.append({'m': m, 't': t, 'fiber_type':
                         'complete top relative fiber' if t % Q == 0 else 'generic sample',
                         'H': str(H), 'log_kappa': mp.nstr(K, 60),
                         'L1': mp.nstr(L1, 60), 'L2': mp.nstr(L2, 60),
                         'L3': mp.nstr(L3, 60),
                         'centered_minus_K': mp.nstr(centered-K, 60),
                         'm_times_centered_minus_K': mp.nstr(m*(centered-K), 50),
                         'm2_times_remainder_after_L1': mp.nstr(m*m*error1, 50),
                         'm3_times_remainder_after_L2': mp.nstr(m**3*error2, 50),
                         'm4_times_remainder_after_L3': mp.nstr(m**4*error3, 50),
                         'true_volume_explicitly_removed': True})
    return {'case': {'N': N, 'q': q, 'Q': Q, 'J': J, 'D': D, 'b0': b0},
            'Xi1': mp.nstr(Xi, 70),
            'period_status': 'actual nonzero direction; the exact volume is explicitly removed',
            'top_effective_constants_fixed_exactly_by_m_mod_5': True,
            'rows': rows}


def large_generic_checks():
    """Large-m diagnostic in hardware long double, not an exact certificate.

    Exact formulas and the 100-digit top-fiber checks above are independent.
    Here m is much larger than the effective phase denominator 5*169, so the
    generic coefficients can visibly settle into their asymptotic regime.
    """
    import numpy as np
    N, q, Q, J, D = 12, {1: 1, 5: -1}, 13, 1, 169
    ld = np.longdouble
    pi = ld(str(mp.pi))
    rows = []
    for m in (1011, 5011, 20011):
        assert gcd(m, Q*5) == 1 and m % 2 == 1
        for t in (1, 14, 27):
            b = 1+2*N*m*t
            assert gcd(b, 2*N*D*m) == 1
            actual = ld(0)
            for j, cj in enumerate(coefficients(Q, J)):
                length = Q**j*m
                denom = 2*N*length
                odds = 2*np.arange(1, length+1, dtype=np.int64)-1
                value = -sum(a*qa for a, qa in q.items())*np.log(ld(2))
                for a, qa in q.items():
                    assert a*b*int(odds[-1]) < 2**63
                    phase = ((a*b*odds) % denom).astype(ld)/denom
                    # Reflect into [0,1/2] to avoid loss near integer phases.
                    phase = np.minimum(phase, 1-phase)
                    value += 2*a*qa*np.sum(np.log(2*np.sin(pi*phase)), dtype=ld)
                actual += cj*value
            modulus, powers = constant_exponents(N, q, Q, J, 1, m, t)
            K = log_constant(modulus, powers, D)
            L1 = inverse_coefficient(N, q, Q, J, 1, t, 1)
            L2 = inverse_coefficient(N, q, Q, J, 1, t, 2)
            L3 = inverse_coefficient(N, q, Q, J, 1, t, 3)
            assert volume_coefficient(Q, J, t) == 0
            observed = mp.mpf(str(actual))-K
            rows.append({'m': m, 't': t, 'H_exactly_zero': True,
                         'log_kappa': mp.nstr(K, 45),
                         'actual_log_U_longdouble': str(actual),
                         'm_times_log_U_minus_K': mp.nstr(m*observed, 35),
                         'target_L1': mp.nstr(L1, 35),
                         'm2_times_remainder_after_L1': mp.nstr(m*m*(observed-L1/m), 35),
                         'target_L2': mp.nstr(L2, 35),
                         'm3_times_remainder_after_L2': mp.nstr(m**3*(observed-L1/m-L2/m**2), 35),
                         'target_L3': mp.nstr(L3, 35)})
    return {'numeric_backend': 'numpy longdouble; finite sums, reflected phases',
            'decimal_precision': int(np.finfo(ld).precision),
            'status': 'numerical diagnostic only, not a certified bound', 'rows': rows}


def main():
    mp.mp.dps = 100
    N, q, Q, J, b0, mu = 4, {1: 1}, 5, 1, 1, 1
    D = Q**(J+1)
    labels = [t for t in range(D) if gcd(b0+2*N*mu*t, D) == 1]
    rows = []
    for t in labels:
        modulus, powers = constant_exponents(N, q, Q, J, b0, mu, t)
        K = log_constant(modulus, powers, D)
        cert = nonidentity_certificate(modulus, powers)
        L1 = inverse_coefficient(N, q, Q, J, b0, t, 1)
        L3 = inverse_coefficient(N, q, Q, J, b0, t, 3)
        signs = [exact_root_sign(N, q, Q, J, m, b0+2*N*m*t)
                 for m in (1, 51, 101)]
        assert len(set(signs)) == 1
        rows.append({'t': t, 'H': str(volume_coefficient(Q, J, t)),
                     'log_kappa': mp.nstr(K, 70),
                     'L1': mp.nstr(L1, 70), 'L3': mp.nstr(L3, 70),
                     'V_limit_sign': signs[0],
                     'kappa_power': D, 'cyclotomic_modulus': modulus,
                     'integer_chord_exponents': powers,
                     'exact_nonidentity_certificate': cert})
    coset_checks = []
    ring_cache = {}
    for t0 in range(Q):
        fiber = [row for row in rows if row['t'] % Q == t0]
        if not fiber:
            continue
        summed = defaultdict(int)
        for row in fiber:
            for k, e in row['integer_chord_exponents'].items():
                summed[k] += e
        product_certificate = {k: e for k, e in summed.items() if e}
        exact_identity = certify_chord_identity(modulus, product_certificate, ring_cache)
        coset_checks.append({'t_mod_Q': t0, 'sum_log_kappa_numeric':
                             mp.nstr(sum(mp.mpf(r['log_kappa']) for r in fiber), 20),
                             'product_kappa_equals_one_exact': True,
                             'proof': exact_identity,
                             'V_sign_product': __import__('functools').reduce(
                                 lambda x, row: x*row['V_limit_sign'], fiber, 1)})
    Xi = period(N, q)
    numeric = []
    for m in (51, 101):
        assert m % D == mu
        for row in rows:
            t = row['t']
            actual = direct_log_U(N, q, Q, J, m, b0+2*N*m*t)
            centered = actual+2*N*m/(mp.pi*b0)*fq(volume_coefficient(Q, J, t))*Xi
            K = mp.mpf(row['log_kappa'])
            L1 = mp.mpf(row['L1'])
            L3 = mp.mpf(row['L3'])
            numeric.append({'m': m, 't': t,
                            'actual_log_U': mp.nstr(actual, 60),
                            'true_volume_explicitly_removed': True,
                            'centered_minus_K': mp.nstr(centered-K, 60),
                            'm_times_centered_minus_K': mp.nstr(m*(centered-K), 50),
                            'target_L1': row['L1'],
                            'principal_m3_scaled': mp.nstr(m**3*(centered-K), 50)
                                 if t == 0 else None,
                            'principal_target_L3': row['L3'] if t == 0 else None})
    F = mp.mpf(rows[0]['L3'])
    kappa_factor = mp.mpf(1)
    lambda_factor = mp.mpf(1)
    for row in rows[1:]:
        kappa = mp.exp(mp.mpf(row['log_kappa']))
        kappa_factor *= kappa-1
        lambda_factor *= row['V_limit_sign']*mp.sqrt(kappa)-1
    result = {'case': {'N': N, 'q': q, 'Q': Q, 'J': J, 'D': D,
                       'mu_mod_D': mu, 'b0': b0, 'relative_degree': len(labels)},
              'precision_decimal_digits': mp.mp.dps,
              'period_status': 'actual Xi1 is strictly positive; no zero relation assumed',
              'Xi1': mp.nstr(Xi, 70),
              'exact_nonprincipal_kappa_nonidentity_count':
                  sum(row['exact_nonidentity_certificate'] is not None for row in rows),
              'rows': rows, 'exact_coset_checks': coset_checks,
              'direct_finite_product_checks': numeric,
              'N12_complete_effective_fiber_checks': N12_checks(),
              'N12_large_generic_checks': large_generic_checks(),
              'conditional_firstterm_constants_under_zero_relation': {
                  'caveat': 'These constants verify the general formula; this q has no zero relation.',
                  'U_minus_one_relative_norm_firstterm': mp.nstr(F*kappa_factor, 70),
                  'V_minus_one_relative_norm_firstterm': mp.nstr(F*lambda_factor/2, 70),
                  'V_minus_one_over_Q_relative_norm_firstterm':
                       mp.nstr(F*lambda_factor/(2*Q**len(labels)), 70)}}
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    if '--large-generic-only' in sys.argv:
        mp.mp.dps = 100
        target = Path(__file__).with_name('route5-multisampling-fiber-results.json')
        result = json.loads(target.read_text())
        result['N12_large_generic_checks'] = large_generic_checks()
        target.write_text(json.dumps(result, indent=2)+'\n')
        print(json.dumps(result['N12_large_generic_checks'], indent=2))
    else:
        main()
