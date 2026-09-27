from __future__ import annotations

import json
import platform
import sys
from fractions import Fraction as F
from functools import reduce
from math import comb, gcd, lcm, log
from pathlib import Path

import sympy as sp
import mpmath as mp

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'source'))
from whole_sum import RealCyclotomic, rational_error_certificate

checks = 0


def check(condition, message):
    global checks
    if not condition:
        raise AssertionError(message)
    checks += 1


def scalar_denominator(v):
    return reduce(lcm, (F(x).denominator for x in v), 1)


def log_fraction(x):
    return log(x.numerator) - log(x.denominator)


def twisted_action(K, a):
    # rho_a(f(t)) = u_a * f(zeta^a + zeta^-a).
    ta = K.sub(K.u[(a + 1) % K.M], K.u[(a - 1) % K.M])
    power = K.one
    cols = []
    for _ in range(K.r):
        cols.append(sp.Matrix(K.mul(K.u[a % K.M], power)))
        power = K.mul(power, ta)
    return sp.Matrix.hstack(*cols)


def spectral_projector(T):
    # Exact decomposition into image(T) and kernel(T); T is semisimple.
    im, ker = T.columnspace(), T.nullspace()
    H = sp.Matrix.hstack(*(im + ker))
    check(H.det() != 0, 'image/kernel direct sum')
    P = H * sp.diag(*([1] * len(im) + [0] * len(ker))) * H.inv()
    # S equals T^-1 on its image and zero on the kernel.
    S = (T + sp.eye(T.rows) - P).inv() * P
    check(P * P == P and S * T == P and T * P == T, 'projector identities')
    return P, S


def general_checks():
    rows = []
    for M in [4, 6, 8, 10, 12, 14, 16, 18, 20, 24, 30, 32]:
        K = RealCyclotomic(M)
        units = [a for a in range(M) if gcd(a, M) == 1]
        actions = {a: twisted_action(K, a) for a in units}
        for a in units:
            R = actions[a]
            check(all(x.q == 1 for x in R), 'integral action')
            check(abs(R.det()) == 1, 'unimodular action')
            for b in units:
                check(R * actions[b] == actions[a * b % M], 'group law')
        check(actions[M - 1] == -sp.eye(K.r), 'odd representation')
        qs = [tuple(int(j == i) for j in range(K.r)) for i in range(K.r)]
        qs += [tuple([1] * K.r), tuple((-1)**j for j in range(K.r)),
               tuple(j + 1 for j in range(K.r))]
        if M == 8:
            qs += [(2, -1), (1, -2), (3, 1)]
        base = {m: K.transform([1] + [0] * (K.r - 1), 3*m, m)['b']
                for m in [1, 2, 3, 5]}
        for q in qs:
            T = sum((c * actions[a] for a, c in zip(K.I, q)), sp.zeros(K.r))
            check(T != sp.zeros(K.r), 'nonzero direction gives nonzero operator')
            P, S = spectral_projector(T)
            k0 = len(units)
            check(all(x.q == 1 for x in k0 * P), 'group-order projector denominator')
            C = scalar_denominator(k0 * S)
            inverse_matrix = C * k0 * S
            check(all(x.q == 1 for x in inverse_matrix), 'integer partial inverse')
            for m, b0 in base.items():
                bq = K.transform(q, 3*m, m)['b']
                check(T * sp.Matrix(b0) == sp.Matrix(bq), 'whole-sum operator identity')
                y = k0 * P * sp.Matrix(b0)
                dq, dJ = scalar_denominator(bq), scalar_denominator(y)
                check((C * dq) % dJ == 0 and (k0 * dJ) % dq == 0,
                      'support denominator comparison')
                norm, _, _ = K.denominator_norm(bq)
                check(norm % dq == 0, 'scalar denominator divides ideal norm')
                if T.det():
                    d0 = scalar_denominator(b0)
                    check(d0 % dq == 0 and (abs(int(T.det())) * dq) % d0 == 0,
                          'invertible direction comparison')
            rows.append({'M': M, 'q': q, 'rank': T.rank(),
                         'projector': [[str(x) for x in row] for row in P.tolist()],
                         'inverse_clearer': str(C)})
    return rows


def m8_checks():
    rows = []
    K = RealCyclotomic(8)
    qs = [(1, 0), (1, 2), (2, -1), (1, -2), (3, 1), (1, -1), (1, 1)]
    for m in range(1, 65):
        n, L, cutoff = 3*m, m, 16*m + 2
        weights = [comb(n, j)*comb(n+L+j, n) for j in range(n+1)]
        A = sum(weights)
        ell = reduce(lcm, range(1, cutoff+1), 1)
        tail = [0]*(n+2)
        for j in range(n, -1, -1):
            tail[j] = tail[j+1] + weights[j]
        P = Q = 0
        for k in range(1, cutoff+1):
            j = max(0, (k-2+3)//4-L)
            w = tail[j]
            if k % 2:
                chi = 1 if k % 8 in (1, 3) else -1
                P += w*chi*(ell//k)**2
            elif k % 4 == 2:
                chi = 1 if (k//2) % 4 == 1 else -1
                Q += w*chi*(ell//k)**2
        D = A*ell*ell
        c = gcd(D, gcd(P, Q))
        d0 = D//c
        delta = rational_error_certificate(8, n, L)
        base = K.transform((1, 0), n, L)
        check(base['A'] == A and base['B'] == (F(P,ell*ell), F(Q,ell*ell)),
              'independent tail sum versus full transform')
        check(P > 0 and Q > 0, 'positive character partial sums')
        check(scalar_denominator(base['b']) == d0, 'base denominator')
        for q in qs:
            s, e = sum(q), q[0]-q[1]
            bq = (F(s*P,D), F(e*Q,D))
            if m <= 5:
                check(bq == K.transform(q,n,L)['b'], 'coordinate direction identity')
            a, b = s*P, e*Q
            ideal_gcd = gcd(D*D, gcd(D*a, gcd(D*b, a*a-2*b*b)))
            ideal_norm = D*D//ideal_gcd
            if m <= 8 or m in [16,32,64]:
                check(ideal_norm == K.denominator_norm(bq)[0], 'minors versus Smith')
            if s*e:
                check(ideal_norm*abs(s*e)*c >= D, 'direction-independent lower bound')
                # Exact necessary-condition lower bound on the actual certificate.
                Q1 = sum(map(abs,q))
                certificate = ideal_norm*Q1**2*delta*(4+delta)
                lower = F(d0,abs(s*e))*Q1**2*delta*(4+delta)
                check(certificate >= lower, 'norm certificate lower bound')
        # Exact LCM-first, normalizer-second split; no coprimality assumption.
        cL = gcd(ell*ell, gcd(P,Q))
        cA = gcd(A, gcd(P//cL,Q//cL))
        check(c == cL*cA, 'overlap-safe content splitting')
        if m in [1,2,4,8,16,32,64]:
            rows.append({'m':m, 'A':str(A), 'lcm':str(ell), 'P':str(P), 'Q':str(Q),
                         'content':str(c), 'content_lcm_layer':str(cL),
                         'content_normalizer_layer':str(cA),
                         'base_scalar_denominator':str(d0),
                         'delta':str(delta),
                         'log_content_per_m':log(c)/m,
                         'log_d0_delta_per_m':(log(d0)+log_fraction(delta))/m})
    return rows


def algebraic_rank_check():
    # A has degree 35, but its branches span the six-dimensional standard
    # S_7 representation. Verify generic differential rank by one exact
    # good specialization, not by fitting a numerical differential equation.
    u = sp.symbols('u')
    P = (u+1)**4*(u+2)**3
    z = u**3/P
    residue = -(u+1)*(u+2)/(2*(u-1)*(2*u+3))
    check(sp.cancel(residue-z/(u*sp.diff(z,u))) == 0, 'residue identity')
    prime = 101
    modulus = sp.Poly(P+u**3,u,modulus=prime)
    check(sp.gcd(modulus,modulus.diff()).degree() == 0, 'good specialization')
    columns = []
    f = residue
    for j in range(6):
        num, den = sp.fraction(sp.cancel(f))
        np = sp.Poly(num,u,modulus=prime)
        dp = sp.Poly(den,u,modulus=prime)
        check(sp.gcd(dp,modulus).degree() == 0, 'invertible specialization denominator')
        reduced = (np*sp.invert(dp,modulus)).rem(modulus)
        columns.append([int(reduced.nth(k)) % prime for k in range(7)])
        trace = 0
        for k in range(7):
            product = (reduced*sp.Poly(u**k,u,modulus=prime)).rem(modulus)
            trace += int(product.nth(k))
        check(trace % prime == 0, 'trace-zero derivative')
        if j < 5:
            f = sp.factor(sp.diff(f,u)/sp.diff(z,u))
    matrix = [list(x) for x in zip(*columns)]
    reduced_matrix = [row[:] for row in matrix]
    rank = 0
    for col in range(6):
        pivot = next((i for i in range(rank,7) if reduced_matrix[i][col] % prime), None)
        if pivot is None:
            continue
        reduced_matrix[pivot],reduced_matrix[rank] = reduced_matrix[rank],reduced_matrix[pivot]
        inv = pow(reduced_matrix[rank][col],-1,prime)
        reduced_matrix[rank] = [x*inv % prime for x in reduced_matrix[rank]]
        for i in range(7):
            if i != rank:
                c = reduced_matrix[i][col]
                reduced_matrix[i] = [(a-c*b) % prime for a,b in zip(reduced_matrix[i],reduced_matrix[rank])]
        rank += 1
    check(rank == 6, 'generic rank witness')
    K = RealCyclotomic(10)
    x,y = sp.symbols('x y')
    check(sp.expand((x*twisted_action(K,1)+y*twisted_action(K,3)).det()) == x*x+y*y,
          'M10 every nonzero rational direction is invertible')
    return {'specialization_z':-1,'prime':prime,'matrix':matrix,'rank':rank,
            'scope':'Exact rank witness; does not provide a differential basis containing B_q or a CDT capacity.'}


def odd_descent_diagnostics():
    rows = []
    with mp.workdps(90):
        lam = lambda x: mp.im(mp.polylog(2,mp.exp(2j*x)))/2
        for N in [3,5,7,9,15]:
            I = [a for a in range(1,(N+1)//2) if gcd(a,N)==1]
            JI = [a for a in range(1,N) if gcd(a,2*N)==1]
            r = len(I)
            P,J = sp.zeros(r),sp.zeros(r)
            for i,a in enumerate(I):
                b = (a*pow(2,-1,N)) % N
                sign = 1 if 2*b<N else -1
                b = b if sign==1 else N-b
                P[i,I.index(b)] = sign
                c = a if a%2 else a+N
                sign = 1 if c<N else -1
                c = c if sign==1 else 2*N-c
                J[i,JI.index(c)] = sign
            T = 2*(sp.eye(r)-2*P).inv()*J
            check(T.det()!=0 and all(x.is_Rational for x in T), 'rational invertible odd descent')
            check(max(sum(abs(T[i,j]) for j in range(r)) for i in range(r))<=2,
                  'odd descent norm')
            inv = T.inv()
            check(max(sum(abs(inv[i,j]) for j in range(r)) for i in range(r))<=sp.Rational(3,2),
                  'odd inverse norm')
            errors = []
            for i,a in enumerate(I):
                rhs = sum(mp.mpf(int(T[i,j].p))/int(T[i,j].q)*lam(mp.pi*b/(2*N)) for j,b in enumerate(JI))
                errors.append(abs(lam(mp.pi*a/N)-rhs))
            if max(errors) >= mp.mpf('1e-80'):
                raise AssertionError('odd descent numerical diagnostic')
            rows.append({'N':N,'max_absolute_error':mp.nstr(max(errors),12)})
        for N in [3,4,6]:
            if not lam(mp.pi/N)>0:
                raise AssertionError('one-dimensional positivity diagnostic')
    return {'dps':90,'odd_denominators':rows,'one_dimensional_cases':[3,4,6],
            'scope':'Numerical identity diagnostics, separate from exact assertions and analytic positivity proof.'}


if __name__ == '__main__':
    general = general_checks()
    print('general operator checks passed', flush=True)
    m8 = m8_checks()
    differential_rank = algebraic_rank_check()
    odd_descent = odd_descent_diagnostics()
    result = {'status':'passed', 'exact_assertions':checks,
              'environment':{'python':platform.python_version(),'sympy':sp.__version__},
              'general_directions':general, 'M8_records':m8,
              'normalizer_differential_rank':differential_rank,
              'odd_descent_diagnostics':odd_descent,
              'scope':'Finite checks of proved algebraic lemmas; no independence proof or infinite growth estimate.'}
    (ROOT/'results'/'attack_checks.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({'status':result['status'],'assertions':checks,
                      'M8_summary':[{k:v for k,v in x.items() if k in ['m','log_content_per_m','log_d0_delta_per_m']} for x in m8]},ensure_ascii=False))
