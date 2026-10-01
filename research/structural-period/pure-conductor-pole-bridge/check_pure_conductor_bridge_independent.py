#!/usr/bin/env python3
"""Independent exact audit, standard library only; no imported research code.
Tests integral odd periodic residue-basis weights. These form an O_K-linear
basis containing every original c_q, but are auxiliary diagnostic weights.
"""
from fractions import Fraction as Q
from math import comb, factorial
from collections import Counter
import json


def val(x, p):
    x = Q(x)
    if not x:
        return 10**8
    a, b, n = abs(x.numerator), x.denominator, 0
    while a % p == 0:
        a //= p
        n += 1
    while b % p == 0:
        b //= p
        n -= 1
    return n


def mul(a, b, cap=None):
    size = len(a)+len(b)-1
    if cap is not None:
        size = min(size, cap+1)
    z = [Q(0)]*size
    for i in range(len(a)):
        for j in range(min(len(b), size-i)):
            z[i+j] += a[i]*b[j]
    return z


def pw(a, n, cap=None):
    z = [Q(1)]
    while n:
        if n & 1:
            z = mul(z, a, cap)
        a = mul(a, a, cap)
        n //= 2
    return z


def ev(a, t):
    z = Q(0)
    for b in reversed(a):
        z = z*t+b
    return z


def series_div(a, b, cap):
    z = []
    for k in range(cap+1):
        rhs = a[k] if k < len(a) else Q(0)
        rhs -= sum(b[j]*z[k-j] for j in range(1, min(k, len(b)-1)+1))
        z.append(rhs/b[0])
    return z


def det(a):
    a = [row[:] for row in a]
    ans = Q(1)
    for k in range(len(a)):
        pivot = next((j for j in range(k,len(a)) if a[j][k]), None)
        if pivot is None:
            return Q(0)
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            ans = -ans
        x = a[k][k]
        ans *= x
        for i in range(k+1,len(a)):
            lam = a[i][k]/x
            for j in range(k+1,len(a)):
                a[i][j] -= lam*a[k][j]
    return ans


BER = [Q(1)]
for n in range(1,90):
    BER.append(-sum(Q(comb(n+1,k))*BER[k] for k in range(n))/(n+1))


def weight(M, s, x):
    return int(x % M == s)-int(x % M == M-s)


def harm(M, s, j):
    return sum((Q(weight(M,s,k),k*k) for k in range(1,j+1)),Q(0))


def moment(M, s, e):
    # Direct residue-ball Volkenborn expansion, not source Bernoulli-polynomial call.
    n = 2*e+1
    return Q((-1)**(e+1),M)*sum(
        sign*sum(Q(comb(n,l))*b**(n-l)*M**l*BER[l] for l in range(n+1))
        for b,sign in ((s,1),(M-s,-1)))


def grid(M, n):
    z = [Q(1)]
    for k in range(1,n+1):
        z = mul(z,[Q((M*k)**2),Q(1)])
    return z


def exact_entry(M, s, h, N, e):
    J = N+h
    numerator = [Q(0)]*e+pw(grid(M,N),6)
    denominator = grid(M,J)
    # Reverse polynomial series gives the quotient and Laurent t^-1 coefficient.
    degree = len(numerator)-1-J
    laurent = series_div(numerator[::-1],denominator[::-1],max(degree+1,0))
    quotient = list(reversed(laurent[:degree+1])) if degree >= 0 else []
    B = laurent[degree+1] if degree >= -1 else Q(0)
    residues = []
    for k in range(N+1,J+1):
        t = -(M*k)**2
        deriv = Q((-1)**(k-1)*M**(2*J-2)*factorial(J-k)*factorial(J+k),2*k*k)
        residues.append((k,ev(numerator,t)/deriv))
    assert B == sum((z for _,z in residues),Q(0))
    assert B.denominator == 1
    A = sum((x*moment(M,s,k) for k,x in enumerate(quotient)),Q(0))
    A -= sum((z*harm(M,s,M*k) for k,z in residues),Q(0))
    # Exact function identity at three rational positive points; independent endpoint test.
    for t in (Q(0),Q(1,2),Q(3)):
        assert ev(numerator,t)/ev(denominator,t) == ev(quotient,t)+sum(
            (z/(t+(M*k)**2) for k,z in residues),Q(0))
    return A,B


def ball_series(M,b,h,N,e,cap):
    # g_R(b+Mu)/c(b), directly in u; first common D_N factor is cancelled.
    x = [Q(b),Q(M)]
    num = pw(x,2*e+1,cap)
    num = [(-1)**(e+1)*z for z in num]
    for k in range(1,N+1):
        num = mul(num,pw([Q((M*k)**2-b*b),Q(-2*b*M),Q(-M*M)],5,cap),cap)
    den = [Q(1)]
    for k in range(N+1,N+h+1):
        den = mul(den,[Q((M*k)**2-b*b),Q(-2*b*M),Q(-M*M)],cap)
    return series_div(num,den,cap)


counts = Counter()
examples = []
cases = [(3,3,1),(4,2,2),(5,5,1),(7,7,1),(8,2,3),(9,3,2),(16,2,4),(25,5,2),(27,3,3)]
for M,p,a in cases:
    # Full odd residue basis for small conductors; include highest nonzero valuations otherwise.
    highest_nonself = p**(a-1) if p > 2 else p**max(0,a-2)
    directions = list(range(1,(M+1)//2)) if M <= 9 else sorted(set([1,highest_nonself,min((M-1)//2,p+1)]))
    assert all(0 < z < M-z for z in directions)
    for s in directions:
        for R in (a,a+1,a+2):
            size = p**R
            def fs(x,j):
                c = weight(M,s,x)
                return Q(c,x-j) if c else Q(0)
            X = sum((fs(x,0) for x in range(size)),Q(0))/size
            assert val(X,p) >= -2*a+1
            counts['finite_X_bounds'] += 1
            for k in (1,2,4):
                for sign in (-1,1):
                    j = sign*M*k
                    fj = sum((fs(x,j) for x in range(size)),Q(0))/size
                    residual = fj-X+harm(M,s,abs(j))
                    assert val(residual,p) >= R-3*(a-1)
                    counts['signed_translation_congruences'] += 1
        for j in (M,2*M,5*M):
            assert val(harm(M,s,j),p) >= -2*(a-1)
            counts['harmonic_bounds'] += 1
        # Include r=-1, r<-1 and a=1 with arbitrarily improper/proper inputs.
        for h,N,d in ((1,0,0),(2,0,0),(3,0,1),(4,0,0),(4,0,3),(2,1,0),(3,1,2),(2,2,1)):
            matrix=[]
            for i in range(h):
                row=[]
                for j in range(h):
                    e=d+i+j
                    A,B=exact_entry(M,s,h,N,e)
                    r=e+5*N-h
                    bound=min(-a+(a-1)*min(0,2*r+1),-2*a+1)
                    assert val(A,p) >= bound
                    counts['constant_entry_bounds'] += 1
                    counts['Laurent_integer_B'] += 1
                    counts['partial_fraction_identity_points'] += 3
                    if d+5*N-h >= -1 or a == 1:
                        assert val(A,p) >= -2*a+1
                        counts['fixed_entry_clearing'] += 1
                    row.append(A)
                matrix.append(row)
            D=det(matrix)
            lower=sum(min(-a+(a-1)*min(0,2*(d+i+5*N-h)+1),-2*a+1) for i in range(h))
            assert val(D,p) >= lower
            counts['determinant_general_bounds'] += 1
            if d+5*N-h >= -1 or a == 1:
                assert val(D,p) >= -(2*a-1)*h
                counts['determinant_fixed_bounds'] += 1
            if M in (8,9,16,27) and s==highest_nonself and (h,N,d)==(2,0,0):
                examples.append({'M':M,'p':p,'a':a,'auxiliary_weight_pair':[s,M-s],
                                 'h':h,'N':N,'d':d,'r00':-2,
                                 'A00':str(matrix[0][0]),'v_A00':val(matrix[0][0],p),
                                 'general_bound_A00':min(-a-3*(a-1),-2*a+1),
                                 'fixed_bound_if_it_applied':-2*a+1})
        # Truncated local series certify the exact assignment at rational input level.
        cap=18
        for h,N,e in ((1,0,0),(2,0,0),(3,0,1),(2,1,0),(3,1,2)):
            r=e+5*N-h
            V=X=Q(0)
            gt=[]; xt=[]
            for b,sgn in ((s,1),(M-s,-1)):
                vb=val(b,p)
                z=ball_series(M,b,h,N,e,cap)
                for n,c in enumerate(z):
                    assert val(c,p) >= (2*r+1)*vb+n*(a-vb)
                    counts['Taylor_coefficient_bounds'] += 1
                V += Q(sgn,M)*sum(z[n]*BER[n] for n in range(cap+1))
                X += Q(sgn,M*b)*sum(Q(-M,b)**n*BER[n] for n in range(cap+1))
                gt.append(-a+(2*r+1)*vb+(cap+1)*(a-vb)-1)
                xt.append(-a-vb+(cap+1)*(a-vb)-1)
            A,B=exact_entry(M,s,h,N,e)
            assert val(V-A-B*X,p) >= min(min(gt),val(B,p)+min(xt))
            counts['local_series_assignment_congruences'] += 1
            assert val(X,p) >= -2*a+1
            assert val(V,p) >= -a+(a-1)*min(0,2*r+1)
            counts['local_series_integral_bounds'] += 2

# An original integer q direction, not just an auxiliary residue weight.
# M=9, I=(1,2,4), q=(1,-1,1). Exact arithmetic in Q[z]/(z^6+z^3+1).
def mod_phi9(c):
    c = list(c)+[Q(0)]*max(0,6-len(c))
    for k in range(len(c)-1,5,-1):
        c[k-3] -= c[k]
        c[k-6] -= c[k]
    return c[:6]

def mon9(k):
    z=[Q(0)]*9
    z[k%9]=Q(1)
    return mod_phi9(z)

def add9(a,b):
    return [x+y for x,y in zip(a,b)]

def scale9(a,k):
    return [k*x for x in a]

delta=add9(mon9(1),scale9(mon9(-1),-1))
C=scale9(add9(add9(mon9(0),mon9(2)),mon9(-2)),3)
for k in range(9):
    numerator=[Q(0)]*6
    for b,q in ((1,1),(2,-1),(4,1)):
        numerator=add9(numerator,scale9(add9(mon9(b*k),scale9(mon9(-b*k),-1)),q))
    expected=scale9(mod_phi9(mul(C,delta)),weight(9,3,k))
    assert numerator==expected
    counts['original_q_support_identity'] += 1
# Phi9(1+pi) is 3-Eisenstein, so v(pi)=1/6 and term valuations
# of a degree<6 rational polynomial in pi have distinct fractional parts.
pi_coeff=[sum(C[k]*comb(k,j) for k in range(j,6)) for j in range(6)]
vC=min(Q(val(x,3))+Q(j,6) for j,x in enumerate(pi_coeff) if x)
assert vC==Q(4,3)
Aaux,_=exact_entry(9,3,2,0,0)
assert Aaux==Q(1,97200)
vA=vC+val(Aaux,3)
assert vA==Q(-11,3) and vA < -3
counts['original_q_boundary_valuation'] += 1
original_boundary={'M':9,'indices':[1,2,4],'integer_q':[1,-1,1],
 'h':2,'N':0,'d':0,'r00':-2,'c3':'3*(zeta^3-zeta^6)/(zeta-zeta^-1)',
 'A00':'c3/97200','v3_c3':str(vC),'v3_A00':str(vA),
 'stronger_unconditional_claim_refuted':'v3(A00)>=-3 without the sufficient parameter condition'}

print(json.dumps({'status':'passed','method':'Original standard-library rational exact checks; no imported source QA or period approximation.',
    'conductors':[x[0] for x in cases], 'counts':dict(counts),'total_assertion_groups':sum(counts.values()),
    'boundary_examples':examples,'original_q_boundary_example':original_boundary,
    'scope':'Auxiliary integral odd residue-basis weights test the general local lemma coefficientwise. They do not assume new original-q relations; general-M proof is in the independent review.'},indent=2,ensure_ascii=False))
