#!/usr/bin/env python3
"""Original exact QA for periodic square-factorial seeds; no period numerics."""
from fractions import Fraction as F
from math import comb, factorial, gcd, lcm
from collections import Counter
import json

C = Counter()

def trim(a):
    a=list(map(F,a))
    while len(a)>1 and not a[-1]: a.pop()
    return a

def add(a,b):
    out=[F(0)]*max(len(a),len(b))
    for i,x in enumerate(a): out[i]+=x
    for i,x in enumerate(b): out[i]+=x
    return trim(out)

def scale(a,s): return trim([s*x for x in a])
def mul(a,b):
    out=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): out[i+j]+=x*y
    return trim(out)

def shift(a,s):
    out=[F(0)]*len(a)
    for i,x in enumerate(a):
        for j in range(i+1): out[j]+=x*comb(i,j)*s**(i-j)
    return trim(out)

def derivative(a): return trim([i*a[i] for i in range(1,len(a))] or [0])
def at(a,x):
    out=F(0)
    for y in reversed(a): out=out*x+y
    return out

def divrem(a,b):
    a=trim(a); b=trim(b); out=[F(0)]*max(1,len(a)-len(b)+1)
    while a != [0] and len(a)>=len(b):
        j=len(a)-len(b); v=a[-1]/b[-1]; out[j]=v
        a=add(a,[0]*j+scale(b,-v))
    return trim(out),a

def power(a,n):
    out=[F(1)]
    for _ in range(n): out=mul(out,a)
    return out

def bernoulli(n):
    out=[F(1)]
    for j in range(1,n+1):
        out.append(-sum(F(comb(j+1,k))*out[k] for k in range(j))/F(j+1))
    return out

BN=bernoulli(90)
def bpoly(n): return [F(comb(n,k))*BN[n-k] for k in range(n+1)]
def bval(n,x): return at(bpoly(n),x)
def mu(M,c,e):
    return -F(M**e,e+1)*sum(c[r]*bval(e+1,F(r,M)) for r in range(1,M))
def moment(M,c,e): return (2*e+1)*(-1)**e*mu(M,c,2*e)
def functional(M,c,p): return sum(x*moment(M,c,e) for e,x in enumerate(p))
def grid(M,n):
    out=[F(1)]
    for k in range(1,n+1): out=mul(out,[(M*k)**2,1])
    return out

def bx(M,n):
    if not n: return [F(1)]
    out=[0,0,1]
    for k in range(1,n): out=mul(out,[-(M*k)**2,0,1])
    return out

def fx(M,n):
    out=[0,1]
    for k in range(1,n+1): out=mul(out,[-(M*k)**2,0,1])
    return out

def poch(a,j):
    out=F(1)
    for k in range(j): out*=a+k
    return out

def seed(M,c,n):
    out=F(0)
    for r in range(1,M):
        alpha=F(r,M)
        out-=c[r]*alpha*sum(F(factorial(n-j)**2,factorial(2*(n-j)+1))*
                     poch(1-alpha,j)*poch(1+alpha,j)/factorial(2*j+1)
                     for j in range(n+1))
    return out

def vp(x,p):
    if not x: return 10**9
    out=0; a,b=abs(x.numerator),x.denominator
    while a%p==0: a//=p; out+=1
    while b%p==0: b//=p; out-=1
    return out

def ell(n,p):
    v=0
    while n>=p: n//=p; v+=1
    return v

def harm(M,c,k): return sum(F(c[r%M],r*r) for r in range(1,M*k+1))

def boundary_polynomial(M,p):
    # Δ_M G = d[x p(-x²)]/dx, with exact Bernoulli primitive.
    out=[F(0)]
    for e,v in enumerate(p):
        term=[v*(-1)**e*M**(2*e)*b/F(M**k) for k,b in enumerate(bpoly(2*e+1))]
        out=add(out,term)
    return out

def boundary_pole(M,k,r):
    return (sum(F(1,(r+M*l)**2) for l in range(k))-
            sum(F(1,(r-M*l)**2) for l in range(1,k+1)))/2

def matrix_data(M,c,N,h,d,square=False):
    DN=grid(M,N); DJ=grid(M,N+h); A=[]; B=[]
    for i in range(h):
        ar=[]; br=[]
        for j in range(h):
            num=mul([0]*(d+i+j)+[1],power(DN,6)) if not square else mul(mul([0]*d+[1],power(DN,6)),mul(grid(M,i),grid(M,j)))
            Q,_=divrem(num,DJ); val=functional(M,c,Q); aug=F(0)
            for k in range(N+1,N+h+1):
                s=-(M*k)**2; res=at(num,s)/at(derivative(DJ),s)
                aug+=res; val-=res*harm(M,c,k)
            ar.append(val); br.append(aug)
        A.append(ar); B.append(br)
    return A,B

def newton_expansion(M,p):
    rem=trim(p); out=[F(0)]*len(rem)
    while rem != [0]:
        n=len(rem)-1; v=rem[-1]; out[n]=v
        rem=add(rem,scale(grid(M,n),-v))
    return out

def det(a):
    a=[row[:] for row in a]; v=F(1)
    for i in range(len(a)):
        k=next((k for k in range(i,len(a)) if a[k][i]),None)
        if k is None:return F(0)
        if k!=i:a[k],a[i]=a[i],a[k];v=-v
        pivot=a[i][i];v*=pivot
        for k in range(i+1,len(a)):
            r=a[k][i]/pivot
            for j in range(i+1,len(a)):a[k][j]-=r*a[i][j]
    return v

def series_mul(a,b,T): return (mul(a,b)+[F(0)]*(T+1))[:T+1]
def series_div(a,b,T):
    assert b[0]
    out=[]
    for n in range(T+1):
        out.append(((a[n] if n<len(a) else 0)-sum(b[j]*out[n-j] for j in range(1,min(n,len(b)-1)+1)))/b[0])
    return out

def int_binom(a,n):
    v=F(1)
    for j in range(n):v*=F(a-j,j+1)
    return v

for M in range(3,10):
    for n in range(11):
        f=fx(M,n); rhs=[F(0)]
        for j in range(n+1):
            coefficient=(-1)**(n-j)*M**(2*(n-j))*factorial(n-j)**2*comb(2*n+1,2*j)
            rhs=add(rhs,scale(bx(M,j),coefficient))
        assert derivative(f)==rhs
        C['central_factorial_derivative_polynomial_identities']+=1
        if n:
            assert add(shift(f,M),scale(shift(f,-M),-1))==scale(bx(M,n),2*M*(2*n+1))
            C['central_difference_polynomial_identities']+=1
    for a in range(1,(M+1)//2):
        if a==M-a:continue
        c=[0]*M;c[a]=1;c[M-a]=-1
        for n in range(9):
            actual=functional(M,c,grid(M,n))
            claimed=F(M**(2*n)*factorial(2*n+1))*seed(M,c,n)
            assert actual==claimed
            C['square_seed_vs_direct_bernoulli']+=1
            for p in (2,3,5,7,11,13):
                if M%p:
                    assert vp(seed(M,c,n),p)>=-2*ell(2*n+1,p)
                    C['good_prime_seed_clearing']+=1
            # Hypergeometric ODE coefficient relation.
            for alpha in (F(0),F(a,M)):
                b0=poch(1-alpha,n)*poch(1+alpha,n)/factorial(2*n+1)
                b1=poch(1-alpha,n+1)*poch(1+alpha,n+1)/factorial(2*n+3)
                assert 2*(n+1)*(2*n+3)*b1==((n+1)**2-alpha**2)*b0
                C['hypergeometric_seed_equations']+=1
        for k in range(1,6):
            assert sum(c[r]*boundary_pole(M,k,r) for r in range(1,M))==harm(M,c,k)
            C['rational_boundary_harmonic_values']+=1
        for e in range(8):
            p=[0]*e+[1];g=boundary_polynomial(M,p)
            target=[0]*(2*e)+[(2*e+1)*(-1)**e]
            assert add(shift(g,M),scale(g,-1))==trim(target)
            assert -sum(c[r]*at(g,F(r)) for r in range(1,M))==moment(M,c,e)
            C['bernoulli_antidifference_and_boundary']+=2
        # Compose the actual coefficient seed with the ramified algebraic map,
        # independently checking the rational-times-log formula at w=1.
        T=12
        wp=[int_binom(M,j) for j in range(T+3)]
        wm=[int_binom(-M,j) for j in range(T+3)]
        z=[F(0)]+[-wp[j]-wm[j] for j in range(1,T+1)]
        Nw=[sum(F(c[r])*int_binom(r,j) for r in range(1,M)) for j in range(T+3)]
        logw=[F(0)]+[F((-1)**(j-1),j) for j in range(1,T+3)]
        numerator=scale(series_mul(series_mul(wp,Nw,T+2),logw,T+2),-2*M)
        minus=wp[:];minus[0]-=1
        plus=wp[:];plus[0]+=1
        denominator=series_mul(series_mul(minus,minus,T+2),plus,T+2)
        assert numerator[:2]==[0,0] and denominator[:2]==[0,0]
        rhs=series_div(numerator[2:],denominator[2:],T)
        lhs=[F(0)]*(T+1);zn=[F(1)]+[F(0)]*T
        for n in range(T//2+1):
            for j in range(T+1):lhs[j]+=seed(M,c,n)*zn[j]
            zn=series_mul(zn,z,T)
        assert lhs==rhs
        C['algebraic_logarithm_ramified_series_identity']+=1

for M in (3,4,5):
    c=[0]*M;c[1]=1;c[M-1]=-1
    for N in range(3):
        for h in range(1,4):
            for d in range(3):
                for square in (False,True):
                    DN=grid(M,N);DJ=grid(M,N+h)
                    for i in range(h):
                        for j in range(h):
                            num=mul([0]*(d+i+j)+[1],power(DN,6)) if not square else mul(mul([0]*d+[1],power(DN,6)),mul(grid(M,i),grid(M,j)))
                            Q,_=divrem(num,DJ);qs=newton_expansion(M,Q)
                            assert all(x.denominator==1 for x in qs)
                            via_seed=sum(qs[n]*M**(2*n)*factorial(2*n+1)*seed(M,c,n) for n in range(len(qs)))
                            assert via_seed==functional(M,c,Q)
                            C['actual_quotient_integer_newton_seed_reconstructions']+=1
                A,B=matrix_data(M,c,N,h,d)
                for r in (2,3):
                    L=M*r;cl=[0]*L
                    for k in range(L):
                        if k%r==0:cl[k]=r*r*c[(k//r)%M]
                    AL,BL=matrix_data(L,cl,N,h,d)
                    for i in range(h):
                        for j in range(h):
                            factor=F(r)**(2*(d+5*N-h+i+j+1))
                            assert AL[i][j]==factor*A[i][j]
                            assert BL[i][j]==factor*B[i][j]
                            C['pure_kubert_full_pencil_scaling_entries']+=2
                    assert det(AL)==F(r)**(2*h*(d+5*N))*det(A)
                    C['pure_kubert_determinant_scaling']+=1

# Exact orbit-coefficient differences for every proper pole basis input.
for k in range(1,25):
    g=Counter()
    for j in range(k):g[-j]+=F(1,2)
    for j in range(1,k+1):g[j]-=F(1,2)
    dg=Counter()
    for j,v in g.items():dg[j-1]+=v;dg[j]-=v
    expected=Counter({k:F(1,2),-k:F(1,2),0:F(-1)})
    assert {j:v for j,v in dg.items() if v}==dict(expected)
    assert sum(dg.values())==0
    C['rational_discrete_residue_and_antidifference']+=2

result={'status':'passed','counts':dict(C),'total_counted_checks':sum(C.values()),
        'scope':'Finite exact implementation QA only; general proofs are in the report.',
        'period_numerics':False,'floating_proof_steps':False,
        'example_M3_seed_coefficients':[str(seed(3,[0,1,-1],n)) for n in range(5)]}
print(json.dumps(result,ensure_ascii=False,indent=2))
