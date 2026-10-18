from fractions import Fraction as F
from itertools import combinations
from math import prod

def det(a):
    a = [[F(v) for v in row] for row in a]
    out = F(1)
    for i in range(len(a)):
        j = next((j for j in range(i, len(a)) if a[j][i]), None)
        if j is None:
            return F(0)
        if j != i:
            a[i], a[j] = a[j], a[i]
            out = -out
        p = a[i][i]
        out *= p
        for j in range(i + 1, len(a)):
            z = a[j][i] / p
            for k in range(i + 1, len(a)):
                a[j][k] -= z * a[i][k]
    return out

def valuation(x, p):
    x = F(x)
    assert x
    def integer_val(a):
        out = 0
        while a % p == 0:
            a //= p
            out += 1
        return out
    return integer_val(abs(x.numerator)) - integer_val(x.denominator)

def cauchy_det(M, c, n):
    numerator = M ** (n * (n - 1))
    numerator *= prod((j - i) ** 2 for i in range(n) for j in range(i + 1, n))
    denominator = prod(c + M * (i + j) for i in range(n) for j in range(n))
    return F(numerator, denominator)

def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]

def shifted_inverse(M, c, n):
    from math import factorial
    alpha = F(c, M)
    def rising(x, k):
        return prod(x + r for r in range(k))
    return [[M * (-1) ** (i+j) * (alpha+i+j)
        * rising(alpha+i,j) / factorial(j)
        * rising(alpha+j,i) / factorial(i)
        * rising(alpha+i+j+1,n-1-j) / factorial(n-1-j)
        * rising(alpha+i+j+1,n-1-i) / factorial(n-1-i)
        for j in range(n)] for i in range(n)]

for M in (4, 8, 12):
    for c in (1, 2, M, M + 1):
        for n in range(1, 6):
            C = [[F(1, c+M*(i+j)) for j in range(n)] for i in range(n)]
            inverse = shifted_inverse(M, c, n)
            assert matmul(C, inverse) == [[F(i == j) for j in range(n)] for i in range(n)]
            assert det(C) == cauchy_det(M, c, n)

counterexamples = []
for M, n, p in ((8, 4, 41), (8, 5, 41), (12, 3, 37), (12, 4, 61), (12, 5, 61)):
    k = (p - 1) // M
    L = max(0, 2*n - 1 - k)
    assert M*n < p < 2*M*n and p % M == 1 and p > 2*n
    reference = cauchy_det(M, 1, n)
    alternate = cauchy_det(M, M, n)
    assert valuation(reference, p) == -L
    assert valuation(alternate, p) == 0
    mass = 2*n*valuation(alternate/reference, p)
    assert mass == 2*n*L
    counterexamples.append((M, n, p, L, mass))

# Exact coupling identity with two- and three-dimensional border spaces.
coupling_checks = 0
for s, k in ((1, 3), (2, 3), (3, 2), (3, 4)):
    B = [[F((i+2)*(j+3)+(5 if i == j else 0)) for j in range(s)] for i in range(s)]
    E = [[F((i+1)*(j+2) + (i==j)) for j in range(k)] for i in range(s)]
    G = [[F((i+3)*(j+1) - (i==j)) for j in range(s)] for i in range(k)]
    ds = [F(3**(i+1)*(2*i+1)) for i in range(k)]
    correction = [[sum(E[i][a]*G[a][j]/ds[a] for a in range(k)) for j in range(s)] for i in range(s)]
    direct = det([[B[i][j]-correction[i][j] for j in range(s)] for i in range(s)])
    expanded = F(0)
    for m in range(min(s, k)+1):
        for I in combinations(range(k), m):
            block = [[*B[i], *(E[i][j] for j in I)] for i in range(s)]
            block.extend([[*G[i], *([F(0)]*m)] for i in I])
            expanded += det(block) / prod(ds[i] for i in I)
    assert direct == expanded
    coupling_checks += 1

# Actual M=12, q=(1,-1) regularizer over Q(sqrt(3)), represented by pairs.
zero = (F(0), F(0))
one = (F(1), F(0))
sqrt3 = (F(0), F(1))
def addq(x, y):
    return (x[0]+y[0], x[1]+y[1])
def mulq(x, y):
    return (x[0]*y[0]+3*x[1]*y[1], x[0]*y[1]+x[1]*y[0])
def scaleq(x, c):
    return (x[0]*c, x[1]*c)
def polyadd(a,b):
    return [addq(a[i] if i<len(a) else zero, b[i] if i<len(b) else zero) for i in range(max(len(a),len(b)))]
def polymul(a,b):
    out = [zero]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j] = addq(out[i+j],mulq(x,y))
    return out
def polyscale(a,c):
    return [scaleq(x,c) for x in a]
def polytrim(a):
    while a and a[-1] == zero:
        a.pop()
    return a
def divmonic(a,b):
    a = list(a)
    assert b[-1] == one
    quotient = [zero]*max(0,len(a)-len(b)+1)
    for k in range(len(a)-len(b),-1,-1):
        quotient[k] = a[k+len(b)-1]
        for j in range(len(b)):
            a[k+j] = addq(a[k+j],scaleq(mulq(quotient[k],b[j]),-1))
    return polytrim(quotient),polytrim(a)
R = [zero,scaleq(sqrt3,2)]
D = [one,zero,(-F(1),F(0)),zero,one]
S0 = [zero,sqrt3,zero,scaleq(sqrt3,-1)]
S = polyadd(S0,polyscale(D,4))
quotient,remainder = divmonic(polymul(R,S),D)
assert remainder == [(F(6),F(0))]
critical = scaleq(sqrt3,F(1,3))
critical_cube = mulq(mulq(critical,critical),critical)
max_term = mulq(sqrt3,addq(critical,scaleq(critical_cube,-1)))
assert max_term == (F(2,3),F(0))
assert 4*F(3,4)-F(2,3) == F(7,3)
t12minus1 = [(-F(1),F(0))]+[zero]*11+[one]
W_numerator = polymul(polymul(t12minus1,t12minus1),polymul(polymul(R,R),S))
W,W_remainder = divmonic(W_numerator,D)
assert not W_remainder
assert all(w == zero for a,w in enumerate(W) if a % 12 in (0,4,6,10))
W_even = [w if a%2 == 0 else zero for a,w in enumerate(W)]
expected_even = polyscale([zero,zero]+polymul(t12minus1,t12minus1),48)
assert polytrim(W_even) == polytrim(expected_even)

def modular_det(a,p):
    a = [list(row) for row in a]
    out = 1
    for i in range(len(a)):
        j = next((j for j in range(i,len(a)) if a[j][i]%p), None)
        if j is None:
            return 0
        if j != i:
            a[i],a[j] = a[j],a[i]
            out = -out
        pivot = a[i][i]%p
        out = out*pivot%p
        inverse = pow(pivot,-1,p)
        for j in range(i+1,len(a)):
            multiplier = a[j][i]*inverse%p
            for k in range(i+1,len(a)):
                a[j][k] = (a[j][k]-multiplier*a[i][k])%p
    return out%p

actual_mass_checks = []
for n,p in ((4,61),(5,73),(6,97)):
    assert 2*p > 24*n+3
    L = 2*n-1-(p-1)//12
    assert L > 0
    for root in (x for x in range(p) if x*x%p == 3):
        coefficients = [(a,(w[0].numerator+w[1].numerator*root)%p) for a,w in enumerate(W) if w != zero]
        assert all(w[0].denominator == w[1].denominator == 1 for w in W)
        indices = [(i,j) for i in range(n) for j in range(n)]
        matrix = []
        for i,j in indices:
            row = []
            for k,l in indices:
                value = 0
                for a,w in coefficients:
                    d1 = 1+a+12*(i+k)
                    d2 = 1+a+12*(j+l)
                    assert d1%p and d2%p
                    value = (value+w*pow((d1*d2)%p,-1,p))%p
                row.append(value)
            matrix.append(row)
        determinant = modular_det(matrix,p)
        actual_mass_checks.append((n,p,root,determinant,2*n*L))

print({"shifted_inverse_and_det_cases": 60, "positive_smith_mass_cases": counterexamples, "coupling_cases": coupling_checks, "actual_regularizer_identity": "passed", "actual_weight_branches": actual_mass_checks})
