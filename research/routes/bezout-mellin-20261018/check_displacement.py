"""Bounded exact QA for the frozen original M=12 internal moment matrix.

Uses only Fraction; no floating point assertions and no period evaluation.
"""
from dataclasses import dataclass
from fractions import Fraction as F
import json


@dataclass(frozen=True)
class Q:
    a: F = F(0)
    b: F = F(0)

    def __post_init__(self):
        object.__setattr__(self, 'a', F(self.a))
        object.__setattr__(self, 'b', F(self.b))

    @staticmethod
    def coerce(x):
        return x if isinstance(x, Q) else Q(x)

    def __add__(self, x):
        x = Q.coerce(x)
        return Q(self.a + x.a, self.b + x.b)

    __radd__ = __add__

    def __neg__(self):
        return Q(-self.a, -self.b)

    def __sub__(self, x):
        return self + (-Q.coerce(x))

    def __rsub__(self, x):
        return Q.coerce(x) - self

    def __mul__(self, x):
        x = Q.coerce(x)
        return Q(self.a*x.a + 3*self.b*x.b, self.a*x.b + self.b*x.a)

    __rmul__ = __mul__

    def __truediv__(self, x):
        x = Q.coerce(x)
        z = x.a*x.a - 3*x.b*x.b
        assert z
        return self * Q(x.a/z, -x.b/z)

    def __bool__(self):
        return bool(self.a or self.b)


ZERO = Q()


def trim(p):
    p = p[:]
    while len(p) > 1 and not p[-1]:
        p.pop()
    return p


def poly_add(p, q):
    a = [ZERO]*max(len(p), len(q))
    for i, x in enumerate(p):
        a[i] += x
    for i, x in enumerate(q):
        a[i] += x
    return trim(a)


def poly_mul(p, q):
    a = [ZERO]*(len(p)+len(q)-1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            a[i+j] += x*y
    return trim(a)


def poly_div(p, q):
    p = trim(p)
    quotient = [ZERO]*max(1, len(p)-len(q)+1)
    while len(p) >= len(q) and any(p):
        j = len(p)-len(q)
        c = p[-1]/q[-1]
        quotient[j] = c
        for i, x in enumerate(q):
            p[i+j] -= c*x
        p = trim(p)
    return trim(quotient), p


def rank(a):
    a = [row[:] for row in a]
    r = 0
    for j in range(len(a[0])):
        pivot = next((k for k in range(r, len(a)) if a[k][j]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        p = a[r][j]
        for k in range(r+1, len(a)):
            if not a[k][j]:
                continue
            z = a[k][j]/p
            for c in range(j, len(a[0])):
                a[k][c] -= z*a[r][c]
        r += 1
        if r == len(a):
            break
    return r


def determinant(a):
    a = [row[:] for row in a]
    answer = Q(1)
    for j in range(len(a)):
        p = next((k for k in range(j, len(a)) if a[k][j]), None)
        if p is None:
            return ZERO
        if p != j:
            a[j], a[p] = a[p], a[j]
            answer = -answer
        pivot = a[j][j]
        answer *= pivot
        for k in range(j+1, len(a)):
            z = a[k][j]/pivot
            for c in range(j+1, len(a)):
                a[k][c] -= z*a[j][c]
    return answer


def frozen_weight():
    # R=-1+3sqrt(3)t-t^2; D=t^4-t^2+1;
    # S=2+3sqrt(3)t-t^2-3sqrt(3)t^3+3D.
    r = [Q(-1), Q(0,3), Q(-1)]
    den = [Q(1), ZERO, Q(-1), ZERO, Q(1)]
    s = [Q(5), Q(0,3), Q(-4), Q(0,-3), Q(3)]
    rs = poly_mul(r,s)
    _, rem = poly_div(rs,den)
    assert rem == [Q(24)]
    z = [Q(-1)] + [ZERO]*11 + [Q(1)]
    numerator = poly_mul(poly_mul(poly_mul(z,z),poly_mul(r,r)),s)
    w, rem = poly_div(numerator,den)
    assert rem == [ZERO]
    assert len(w)-1 == 28
    return w


def check_actual(n, w):
    m = 12
    h = [sum((x/Q(a+1+m*u) for a,x in enumerate(w)),ZERO)
         for u in range(2*n-1)]
    k = [sum((x/Q((a+1+m*u)**2) for a,x in enumerate(w)),ZERO)
         for u in range(2*n-1)]
    nodes = [(i,j) for i in range(n) for j in range(n)]
    raw = [[sum((x/Q((a+1+m*(i+r))*(a+1+m*(j+s)))
                        for a,x in enumerate(w)),ZERO)
            for r,s in nodes] for i,j in nodes]
    b = [[h[j+s]-h[i+r] for r,s in nodes] for i,j in nodes]
    checks = 0
    for row,(i,j) in enumerate(nodes):
        for col,(r,s) in enumerate(nodes):
            assert m*(i-j+r-s)*raw[row][col] == b[row][col]
            u,v = i+r,j+s
            expected = k[u] if u == v else (h[u]-h[v])/Q(m*(v-u))
            assert raw[row][col] == expected
            checks += 2
    assert rank(b) == 2*n-2
    block_checks = 0
    for d in range(1-n,n):
        for e in range(1-n,n):
            for r in range(n-abs(d)):
                for s in range(n-abs(e)):
                    i,j = r+max(d,0),r+max(-d,0)
                    a,c = s+max(e,0),s+max(-e,0)
                    # K=raw*swap: original column becomes (c,a).
                    got = raw[i*n+j][c*n+a]
                    u,v = i+c,j+a
                    expected = k[r+s+abs(d)] if d == e else (h[v]-h[u])/Q(m*(d-e))
                    assert got == expected
                    block_checks += 1
    return {'n':n, 'matrix_size':n*n, 'displacement_rank':rank(b),
            'entry_equalities':checks,'block_equalities':block_checks}


def check_reference():
    c = [[Q(1),Q(F(1,13))],[Q(F(1,13)),Q(F(1,25))]]
    dc = determinant(c)
    assert dc == Q(F(144,4225))
    h = [[Q(1),Q(F(1,169))],[Q(F(1,169)),Q(F(1,625))]]
    dh = determinant(h)
    assert dh == Q(F(144*194,13**4*25**2))
    nodes = [(i,j) for i in range(2) for j in range(2)]
    d = [[c[i][k]*c[j][l] for k,l in nodes] for i,j in nodes]
    dd = determinant(d)
    assert dd == dc*dc*dc*dc
    assert dh.a.numerator % 97 == 0
    assert dh.a.denominator % 97 != 0
    assert dd.a.numerator % 97 != 0 and dd.a.denominator % 97 != 0
    inverse_h00 = h[1][1]/dh
    assert inverse_h00.a.denominator % 97 == 0
    return {'M':12,'n':2,'resonant_det':str(dh.a),
            'whole_det':str(dd.a),'intermediate_prime':97,
            'whole_determinant_is_unit_at_97':True}


if __name__ == '__main__':
    w = frozen_weight()
    result = {'weight_degree':len(w)-1,
              'actual_cases':[check_actual(n,w) for n in (1,2,3)],
              'reference':check_reference(),
              'scope':'exact finite QA; no asymptotic scalar denominator bound'}
    print(json.dumps(result,ensure_ascii=False,indent=2))
