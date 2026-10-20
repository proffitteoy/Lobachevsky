"""Exact finite-place checks for dyadic filters at arbitrary sample lengths.

Uses the Python standard library. No period is assumed to vanish in any test.
The proof of the general statement is in GENERAL_DYADIC_INTEGRALITY_ZH.md.
"""
from fractions import Fraction
from math import gcd
from pathlib import Path
import json
import platform
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'route5-audit'))
from weights import filter_weights, b2


def val2(n):
    assert n > 0
    return (n & -n).bit_length() - 1


def phi(n):
    ans, k, rem = n, 2, n
    while k * k <= rem:
        if rem % k == 0:
            ans = ans // k * (k - 1)
            while rem % k == 0:
                rem //= k
        k += 1
    return ans // rem * (rem - 1) if rem > 1 else ans


def prime(n):
    return n >= 2 and all(n % k for k in range(2, int(n**0.5) + 1))


def chord_valuation(order):
    # All numerator orders in this task have 2-adic part at least four.
    assert order % 4 == 0
    return Fraction(1, phi(order)) if order & (order - 1) == 0 else Fraction(0)


def run():
    groups, nodes, old_subfamily, dyadic_N = 0, 0, 0, 0
    examples = []
    for N in range(4, 42, 2):
        aa = [a for a in range(1, N//2) if gcd(a, N) == 1]
        e, u = val2(N), N >> val2(N)
        for n in (2, 4, 8, 16):
            s = val2(n)
            weights = filter_weights(n)
            T = sum((w * Fraction(2) ** (val2(r)-s)
                     for r, w in enumerate(weights, 1)), Fraction(0))
            assert T.denominator == 1 and T.numerator % 2
            for m in range(1, 25):
                M, v = 2*n*N*m, val2(m)
                D = u * (m >> v)
                per_a, direct_a = {}, {}
                for a in aa:
                    formula = direct = Fraction(0)
                    for r, w in enumerate(weights, 1):
                        roots = [a*(2*n*k+t) for k in range(m) for t in (r, 2*n-r)]
                        orders = [M // gcd(M,t) for t in roots]
                        actual = sum(map(chord_valuation, orders), Fraction(0))
                        denominator_order = 2*n // gcd(2*n, r)
                        denominator = Fraction(1, phi(denominator_order))
                        actual -= denominator
                        C = sum(t % D == 0 for t in roots)
                        predicted = Fraction(2) ** (val2(r)-s) * (
                            Fraction(C, 2**(e+v)) - 1)
                        assert actual == predicted, (N,n,m,a,r,actual,predicted)
                        assert denominator == Fraction(2) ** (val2(r)-s)
                        direct += a*w*actual
                        formula += a*w*predicted
                        nodes += 1
                    per_a[a], direct_a[a] = formula, direct
                    assert formula == direct
                    assert (phi(M)//2 * formula).denominator == 1
                    if u == 1:
                        assert formula == T * (Fraction(1,2**(e-1))*a*gcd(a,m)-a)
                        dyadic_N += 1
                    if prime(m) and m > max(aa) and gcd(m,2*n*N)==1 and m % (2*n) in (1,2*n-1):
                        assert formula == a*b2(N,n,weights)
                        old_subfamily += 1
                if (N,n,m) in ((8,16,3),(12,8,6),(10,8,9),(30,4,15),(16,8,21)):
                    examples.append({'N':N,'n':n,'m':m,'degree':phi(M)//2,
                                     'beta_on_coordinate_directions':{str(a):str(v) for a,v in per_a.items()}})
                groups += 1
    return {'python':platform.python_version(),'arithmetic':'exact integers and fractions',
            'status':'Implementation checks; proof is separate; no zero period assumed.',
            'groups':groups,'nodes_checked':nodes,'old_subfamily_coordinate_checks':old_subfamily,
            'dyadic_N_coordinate_checks':dyadic_N,'examples':examples}


if __name__ == '__main__':
    output = Path(__file__).with_name('general-integrality-results.json')
    if output.exists():
        raise SystemExit('Refusing to overwrite existing evidence: '+str(output))
    result = run()
    output.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({k:result[k] for k in ('groups','nodes_checked','old_subfamily_coordinate_checks','dyadic_N_coordinate_checks')}))
