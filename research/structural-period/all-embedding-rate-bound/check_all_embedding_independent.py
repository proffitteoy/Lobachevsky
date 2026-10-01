#!/usr/bin/env python3
"""Independent exact checks. No source QA imports and no real periods evaluated.
All universal analytic statements are proved in the accompanying Chinese audit.
"""
from fractions import Fraction as Q
from math import factorial, comb, gcd, prod
from itertools import combinations, permutations
from collections import Counter
from functools import cache
import json

C = Counter()

def determinant(a):
    # Fraction-preserving Schur elimination, independent of source implementation.
    a = [[Q(x) for x in row] for row in a]
    if not a: return Q(1)
    result = Q(1)
    while len(a) > 1:
        r = next((r for r in range(len(a)) if a[r][0]), None)
        if r is None: return Q(0)
        if r: a[0], a[r] = a[r], a[0]; result = -result
        pivot = a[0][0]
        result *= pivot
        a = [[a[i][j] - a[i][0]*a[0][j]/pivot
              for j in range(1,len(a))] for i in range(1,len(a))]
    return result*a[0][0]

def gram_interval(h, A, B):
    return [[(B**(i+j+1)-A**(i+j+1))/Q(i+j+1)
             for j in range(h)] for i in range(h)]

def gram_discrete(h, nodes, weights):
    return [[sum((w*x**(i+j) for x,w in zip(nodes,weights)), Q(0))
             for j in range(h)] for i in range(h)]

def heine_discrete(h,nodes,weights):
    return sum((prod(weights[k] for k in S)*
                prod((nodes[i]-nodes[j])**2 for i,j in combinations(S,2))
                for S in combinations(range(len(nodes)),h)),Q(0))

for N in range(7):
    for h in range(1,8):
        J = N+h
        for d in (0,1,2,5):
            nodes = [-Q(k*k,h*h) for k in range(N+1,J+1)]
            b = []
            for k,u in zip(range(N+1,J+1),nodes):
                num = u**d*prod((u+Q(l*l,h*h))**5 for l in range(1,N+1))
                den = prod(u-v for v in nodes if v != u)
                value = num/den
                b.append(value)
                f = (2*Q(k)**(2*d-4)*Q(factorial(k+N),factorial(k-N-1))**6 /
                     (factorial(J-k)*factorial(J+k)*Q(h)**(2*(d+5*N-h+1))))
                assert abs(value) == f
                assert (value>0) == ((d+5*N+k-N-1)%2 == 0)
                C['signed_residue_factorial_and_sign'] += 1
                for M in (3,5,8,12,15,30):
                    s = -(M*k)**2
                    raw = Q(s)**d*prod(Q(s+(M*l)**2)**5 for l in range(1,N+1))
                    raw /= prod(Q(s+(M*l)**2) for l in range(N+1,J+1) if l != k)
                    assert raw == value*Q(M*h)**(2*(d+5*N-h+1))
                    C['exact_Mh_residue_scale'] += 1
            B = gram_discrete(h,nodes,b)
            expected = (-1)**(h*(h-1)//2)*prod(
                u**d*prod((u+Q(l*l,h*h))**5 for l in range(1,N+1))
                for u in nodes)
            assert determinant(B) == expected != 0
            C['full_rank_normalized_period_matrix'] += 1
            assert determinant(B) == heine_discrete(h,nodes,b)
            C['signed_Heine_residue_identity'] += 1
            # Every permutation, not only the diagonal, has the same scale.
            for p in permutations(range(h)) if h <= 5 else [tuple(reversed(range(h)))]:
                exponent = sum(2*(d+5*N-h+i+p[i]+1) for i in range(h))
                assert exponent == 2*h*(d+5*N)
                C['determinant_permutation_scale'] += 1

# Exact change of variables for a rational proxy w; only the Jacobian/scales are tested.
for N in range(4):
    for h in range(1,6):
        for d in (0,1,3):
            for M in (3,8,15):
                for x in (Q(1,3),Q(1),Q(7,2)):
                    J=N+h; u=x*x; Y=M*h*x; t=Y*Y
                    w=1/(1+Y)
                    r=d+5*N-h
                    raw=t**d*prod((t+(M*k)**2)**6 for k in range(1,N+1))
                    raw/=prod(t+(M*k)**2 for k in range(1,J+1))
                    raw*=w/(2*Y)*(M*h)**2/Q(M*h)**(2*(r+1))
                    normal=w/(2*M*h*x)*u**d*prod((u+Q(k*k,h*h))**6 for k in range(1,N+1))
                    normal/=prod(u+Q(k*k,h*h) for k in range(1,J+1))
                    assert raw==normal
                    C['continuous_measure_Jacobian_and_scale']+=1

# Exact Legendre norms from explicit Rodrigues coefficients; no binomial norm assumed.
for j in range(13):
    L = [Q((-1)**(j-k)*comb(j,k)*comb(j+k,k)) for k in range(j+1)]
    for i in range(j):
        assert sum((L[k]/Q(i+k+1) for k in range(j+1)),Q(0)) == 0
        C['Legendre_lower_monomial_orthogonality'] += 1
    norm = sum((L[k]*L[l]/Q(k+l+1) for k in range(j+1) for l in range(j+1)),Q(0))
    assert norm == Q(1,2*j+1)
    assert L[-1] == comb(2*j,j)
    C['Legendre_exact_norm_and_leading_coefficient'] += 1

for h in range(1,11):
    H = determinant(gram_interval(h,Q(0),Q(1)))
    assert H == prod(Q(1,(2*j+1)*comb(2*j,j)**2) for j in range(h))
    C['Hilbert_determinant_exact'] += 1
    for A,B in [(Q(1,97),Q(13,97)),(Q(-4,3),Q(7,6)),(Q(0),Q(5,2)),
                (Q(1,1000),Q(4,9)),(Q(-3),Q(-1,7))]:
        assert determinant(gram_interval(h,A,B)) == (B-A)**(h*h)*H
        C['affine_interval_h_squared_scale'] += 1

# Signed Heine, TV and Hadamard, using rational atoms independent of the actual family.
for n in range(2,9):
    # Distinct rational nodes without imposed symmetry.
    nodes = [Q(k*k+2*k-9,11) for k in range(n)]
    weights = [Q((-1)**k*(k+1),k+2) for k in range(n)]
    for h in range(1,min(n,5)+1):
        G = gram_discrete(h,nodes,weights)
        T = gram_discrete(h,nodes,list(map(abs,weights)))
        assert determinant(G) == heine_discrete(h,nodes,weights)
        assert determinant(T) == heine_discrete(h,nodes,list(map(abs,weights)))
        assert abs(determinant(G)) <= determinant(T) <= prod(T[i][i] for i in range(h))
        C['signed_Heine_TV_Hadamard_exact'] += 1
        H = gram_interval(h,Q(1,9),Q(4,3))
        assert determinant([[H[i][j]+T[i][j] for j in range(h)] for i in range(h)]) >= determinant(H)
        C['positive_Gram_augmentation_exact'] += 1

# Explicit mixed-continuous/discrete counterexample to transferring a TV lower bound.
H2 = gram_interval(2,Q(0),Q(1))
atom = gram_discrete(2,[Q(-1)],[Q(1,28)])
signed = determinant([[H2[i][j]-atom[i][j] for j in range(2)] for i in range(2)])
tv = determinant([[H2[i][j]+atom[i][j] for j in range(2)] for i in range(2)])
assert signed == 0 and tv == Q(1,6)
C['explicit_nontransfer_counterexample'] += 1

# Cyclotomic polynomial arithmetic; generated recursively, with exact integer division.
def trim(p):
    while len(p)>1 and not p[-1]: p.pop()
    return p

def div_exact(p,q):
    p=p[:]; out=[0]*max(1,len(p)-len(q)+1)
    while len(p)>=len(q) and p != [0]:
        d=len(p)-len(q); v=p[-1]//q[-1]; out[d]=v
        for k,a in enumerate(q): p[d+k]-=v*a
        trim(p)
    assert p == [0]
    return trim(out)

phis={1:[-1,1]}
def phi(n):
    if n not in phis:
        p=[-1]+[0]*(n-1)+[1]
        for d in range(1,n):
            if n%d==0: p=div_exact(p,phi(d))
        phis[n]=p
    return phis[n]

class Cyclo:
    def __init__(self,M): self.M=M; self.mod=phi(M); self.degree=len(self.mod)-1
    def reduce(self,p):
        p=p[:]+[0]*max(0,self.degree-len(p))
        for j in range(len(p)-1,self.degree-1,-1):
            v=p[j]
            for k,a in enumerate(self.mod): p[j-self.degree+k]-=v*a
        return tuple(p[:self.degree])
    def add(self,p,q): return tuple(x+y for x,y in zip(p,q))
    def scale(self,p,a): return tuple(a*x for x in p)
    @cache
    def power(self,k):
        k%=self.M; return self.reduce([0]*k+[1])
    def mul(self,p,q):
        out=[0]*(2*self.degree-1)
        for i,a in enumerate(p):
            for j,b in enumerate(q): out[i+j]+=a*b
        return self.reduce(out)
    def sigma(self,p,a):
        out=(0,)*self.degree
        for k,v in enumerate(p): out=self.add(out,self.scale(self.power(a*k),v))
        return out
    @cache
    def ratio(self,n):
        if n<0: return self.scale(self.ratio(-n),-1)
        out=(0,)*self.degree
        for k in range(n): out=self.add(out,self.power(n-1-2*k))
        return out

for M in (3,4,5,6,7,8,9,10,11,12,15,16,18,20,21,24,30,36):
    F=Cyclo(M); I=[b for b in range(1,(M+1)//2) if gcd(b,M)==1]
    qs=[[1 if i==j else 0 for i in range(len(I))] for j in range(len(I))]
    qs += [[(-1)**i*(i+1) for i in range(len(I))], [i+1 for i in range(len(I))]]
    for q in qs:
        for a in range(1,M):
            if gcd(a,M)!=1: continue
            transported={b:0 for b in I}
            for b,v in zip(I,q):
                r=a*b%M
                transported[min(r,M-r)] += v if 2*r<M else -v
            assert sorted(map(abs,transported.values())) == sorted(map(abs,q))
            C['embedding_signed_permutation'] += 1
            den=F.add(F.power(a),F.scale(F.power(-a),-1))
            assert any(den)
            for k in range(M):
                original=(0,)*F.degree; target=(0,)*F.degree
                for b,v in zip(I,q): original=F.add(original,F.scale(F.ratio(b*k),v))
                for b,v in transported.items():
                    target=F.add(target,F.scale(F.add(F.power(b*k),F.scale(F.power(-b*k),-1)),v))
                assert F.mul(F.sigma(original,a),den) == target
                C['transported_cyclotomic_coefficient_identity'] += 1
            # Exact numerator for -y H_q'(y), before the nonzero gamma factor.
            N=[0]*(M+1)
            for b,v in transported.items(): N[b]+=v; N[M-b]-=v
            P=[0]*(2*M+1)
            for k,v in enumerate(N):
                P[k]+=k*v
                if k+M<len(P): P[k+M]+=(M-k)*v
            active=min(b for b,v in transported.items() if v)
            lowest=next(k for k,v in enumerate(P) if v)
            assert lowest == active and P[lowest] == active*transported[active]
            assert 1<=active and 2*active<M
            C['tail_lowest_coefficient_nonzero'] += 1

# Sparse formal polynomials in lambda, to verify cancellation for every lambda.
def plus(p,q):
    r=p.copy()
    for k,v in q.items(): r[k]=r.get(k,0)+v
    return {k:v for k,v in r.items() if v}
A={'logM':{1:10},'loglambda':{1:-12},'log(lambda+1)':{1:2,0:2},
   'log2':{1:2,0:2},'logpi':{},'constant':{1:10,0:1},'conductor':{1:10}}
L={'logM':{0:-2},'loglambda':{1:12},'log(lambda+1)':{1:-2,0:-2},
   'log2':{},'logpi':{0:-2},'constant':{1:-10},'conductor':{}}
expected={'logM':{1:10,0:-2},'loglambda':{},'log(lambda+1)':{},
          'log2':{1:2,0:2},'logpi':{0:-2},'constant':{0:1},'conductor':{1:10}}
assert {k:plus(A[k],L[k]) for k in A} == expected
C['formal_all_lambda_budget_cancellation'] += 1
# The continuous C'' numerator is (5l-1)x^2 + 5l^3+11l^2+6l.
# Both expansions are exact formal coefficients in (degree lambda, degree x^2).
# Avoid overwritten monomials: accumulate the two rational-numerator products.
num={}
for k,v in [((1,1),12),((3,0),12),((2,0),24),((1,0),12),
            ((1,1),-2),((0,1),-2),((3,0),-2),((2,0),-2)]:
    num[k]=num.get(k,0)+v
assert num == {(1,1):10,(0,1):-2,(3,0):10,(2,0):22,(1,0):12}
C['formal_continuous_concavity_numerator'] += 1

print(json.dumps({'status':'passed','method':'Independent Python standard-library rational and cyclotomic arithmetic; no imports of author code',
 'exact_counts':dict(sorted(C.items())), 'total_counted_checks':sum(C.values()),
 'counterexample':{'measure':'Lebesgue[0,1] - delta_{-1}/28','h':2,'signed_determinant':str(signed),'TV_determinant':str(tv)},
 'limits':['Finite QA checks instances and algebra, not universal analytic limits.',
           'No real period or p-adic period evaluated.',
           'The TV lower bound is not a lower bound on the actual signed determinant.']},ensure_ascii=False,indent=2))
