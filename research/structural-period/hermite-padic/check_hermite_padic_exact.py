#!/usr/bin/env python3
"""Original standard-library exact checks, no numerical periods or external code."""
from fractions import Fraction as F
from math import comb, factorial, lcm, gcd
import json
class K:
    def __init__(self,a=0,b=0):
        if isinstance(a,K):self.a,self.b=a.a,a.b
        else:self.a,self.b=F(a),F(b)
    def __add__(self,o):o=K(o);return K(self.a+o.a,self.b+o.b)
    __radd__=__add__
    def __neg__(self):return K(-self.a,-self.b)
    def __sub__(self,o):return self+-K(o)
    def __rsub__(self,o):return K(o)+-self
    def __mul__(self,o):o=K(o);return K(self.a*o.a+3*self.b*o.b,self.a*o.b+self.b*o.a)
    __rmul__=__mul__
    def __truediv__(self,o):o=K(o);d=o.a*o.a-3*o.b*o.b;assert d;return self*K(o.a/d,-o.b/d)
    def __rtruediv__(self,o):return K(o)/self
    def __eq__(self,o):o=K(o);return self.a==o.a and self.b==o.b
    def out(self):return [str(self.a),str(self.b)]
    def integer(self):return self.a.denominator==self.b.denominator==1

def vp_int(n,p):
    if not n:return 10**9
    n=abs(n);v=0
    while n%p==0:v+=1;n//=p
    return v

def vp(x,p):
    x=F(x)
    return vp_int(x.numerator,p)-vp_int(x.denominator,p)
def kv(x,p):return min(vp(x.a,p),vp(x.b,p))
def lc(n):
    v=1
    for k in range(1,n+1):v=lcm(v,k)
    return v

def mul(a,b):
    z=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):z[i+j]+=x*y
    return z

def binpoly(n):
    z=[F(1)]
    for j in range(n):z=mul(z,[F(-j),F(1)])
    return [x/factorial(n) for x in z]

def det(a):
    a=[list(r) for r in a];n=len(a);v=K(1)
    for i in range(n):
        r=next((r for r in range(i,n) if a[r][i]!=0),None)
        if r is None:return K(0)
        if r!=i:a[r],a[i]=a[i],a[r];v=-v
        u=a[i][i];v=v*u
        for r in range(i+1,n):
            f=a[r][i]/u
            for j in range(i+1,n):a[r][j]-=f*a[i][j]
    return v

U12=list(map(K,[0,1]))+[K(0,1),K(2),K(0,1),K(1),K(0),K(-1),K(0,-1),K(-2),K(0,-1),K(-1)]
C12=[K(2),K(0,1),K(1),K(0),K(-1),K(0,-1),K(-2),K(0,-1),K(-1),K(0),K(1),K(0,1)]
data={4:([K(x) for x in (0,1,0,-1)],[K(x) for x in (2,0,-2,0)],[(1,1)],[3,5]),3:([K(0),K(1),K(-1)],[K(2),K(-1),K(-1)],[(1,1)],[2,5]),6:([K(x) for x in (0,1,1,0,-1,-1)],[K(x) for x in (2,1,-1,-2,-1,1)],[(1,1)],[2,3,5]),12:(U12,C12,[(1,1),(5,-2)],[2,3,5])}

def weight(M,N,s):
    U,C,qs,_=data[M]
    return sum((q*(U[(b*s)%M]+U[(b*(N-s))%M])/(2-C[(b*N)%M]) for b,q in qs),K())

mu={}
for M in data:
    a=[K(F(1,3)) if M==3 else K(1) if M==6 else K(F(1,2)) if M==4 else K(-2,3)]
    for n in range(1,71):
        if M==12:
            a.append(K(-2)-sum((2*2**(2*j)*comb(2*n,2*j)*a[n-j] for j in range(1,n+1)),K()))
        else:
            a.append(-K(F(2,3) if M==3 else 1 if M==4 else 2)*sum((comb(2*n,2*j)*a[n-j] for j in range(1,n+1)),K()))
    mu[M]=a

def oldmoment(M,j):return K() if j%2 else mu[M][j//2]
def hm(M,e):return (2*e+1)*(-1)**e*mu[M][e]
def apply(M,p):return sum((a*hm(M,e) for e,a in enumerate(p)),K())
counts={'compatibility':0,'local_ball_integrality':0,'finite_moment_congruence':0,'square_basis_values':0,'polynomial_hankel_content':0,'numerator_content':0,'scale_exponents':0,'uniform_bad_prime_moments':0,'volkenborn_moment_identity':0,'volkenborn_Int_bound':0}
for M,(_,_,_,primes) in data.items():
    for p in primes:
        for r in range(3):
            N=p**r
            for s in range(N):
                w=weight(M,N,s)
                assert kv(w,p)>=0;counts['local_ball_integrality']+=1
                assert w==sum((weight(M,p*N,s+b*N) for b in range(p)),K())
                counts['compatibility']+=1
        for r in (1,2,3):
            N=p**r
            for j in range(7):
                val=sum((s**j*weight(M,N,s) for s in range(N)),K())
                assert kv(val-oldmoment(M,j),p)>=r
                counts['finite_moment_congruence']+=1
assert weight(6,2,0)==K(F(1,3))
# Integer-valued square-node factor; complete exact finite product check.
for i in range(9):
    for z in range(-12,13):
        prod=F(1)
        for j in range(1,i+1):prod*=F(j*j-z*z,j*j)
        # Generalized integer binomial at possibly negative argument.
        def bi(a,k):
            p=F(1)
            for j in range(k):p*=F(a-j,j+1)
            return p
        assert prod==bi(i-z,i)*bi(i+z,i) and prod.denominator==1
        counts['square_basis_values']+=1
# Actual unboundedness of the Hermite functional on integer-valued polynomials.
sharp=[]
for M,p,r in ((3,5,1),(3,5,2),(3,7,1),(12,5,1),(12,5,2)):
    N=p**r;value=apply(M,binpoly(N));expected=-2*oldmoment(M,2)
    assert kv(value,p)==-r
    assert kv((p**r)*value-expected,p)>=1
    sharp.append({'M':M,'p':p,'r':r,'degree':N,'value':value.out(),'valuation':-r})
# Polynomial Hankel content in monic square-node and falling-factorial bases.
hankel=[]
for M in (3,6,12):
    for h in range(1,7):
        value=det([[hm(M,i+j) for j in range(h)] for i in range(h)])
        Csq=1;Cgen=1
        for i in range(h):
            L=lc(i)
            Csq*=(factorial(i)**2//L)**2
            Cgen*=(factorial(i)//(L//gcd(L,2)))**2
        # Remove all conductor primes from square-node content.
        sqgood=Csq
        for p in (2,3):
            if M%p==0:
                while sqgood%p==0 and sqgood>1:sqgood//=p
        if M==3:
            C=sqgood;z=value/C
            for x in (z.a,z.b):
                den=x.denominator
                while den%3==0:den//=3
                assert den==1
        else:
            C=lcm(sqgood,Cgen);assert (value/C).integer()
        counts['polynomial_hankel_content']+=1
        hankel.append({'M':M,'h':h,'certified_content':str(C),'determinant':value.out()})
# The genuine polynomial numerator t^d D_N(t)^6 only; no denominator.
for M in (3,12):
    for N in (1,2,3,5):
        D=[F(1)]
        for j in range(1,N+1):D=mul(D,[F((M*j)**2),F(1)])
        D6=[F(1)]
        for _ in range(6):D6=mul(D6,D)
        for d in (0,1,2):
            value=apply(M,[F(0)]*d+D6)
            for p in (2,5):
                if M%p==0:continue
                ell=0;k=p
                while k<=N:ell+=1;k*=p
                bound=12*vp_int(factorial(N),p)-max(0,ell-vp_int(6,p))
                assert kv(value,p)>=bound
                counts['numerator_content']+=1
# Pole-family countercheck and exact determinant scaling exponent.
M=3;h=3;nodes=[-(M*k)**2 for k in range(1,h+1)]
B=[]
for i in range(h):
    row=[]
    for j in range(h):
        v=F(0)
        for s in nodes:
            den=1
            for u in nodes:
                if u!=s:den*=s-u
            v+=F(s**(i+j),den)
        row.append(K(v))
    B.append(row)
assert det(B)==-1
for h in range(1,6):
    for N in range(4):
        J=N+h
        for d in range(4):
            before=h*(2*d+12*N-2*J+2)+2*h*(h-1)
            assert before==2*h*(d+5*N)
            counts['scale_exponents']+=1
# Uniform conductor clearing and the explicitly normalized Volkenborn identity.
Bern=[F(1)]
for j in range(1,22):Bern.append(-sum(F(comb(j+1,k))*Bern[k] for k in range(j))/F(j+1))
for M,p,a in ((3,3,1),(4,2,2)):
    U,_,qs,_=data[M]
    c=[sum((q*U[(b*r)%M] for b,q in qs),K()) for r in range(M)]
    for e in range(50):
        assert (M*hm(M,e)).integer()
        counts['uniform_bad_prime_moments']+=1
    for e in range(9):
        v=-(-1)**e*sum((c[b]*sum((F(comb(2*e+1,j))*Bern[j]*b**(2*e+1-j)*M**j for j in range(2*e+2)),F(0)) for b in range(M)),K())
        assert v==M*hm(M,e)
        counts['volkenborn_moment_identity']+=1
    for d in (1,2,3,4,8,9,16,25):
        value=apply(M,binpoly(d));ell=0;z=p
        while z<=2*d+2:ell+=1;z*=p
        assert kv(value,p)>=-a-ell
        counts['volkenborn_Int_bound']+=1
print(json.dumps({'status':'passed','scope':'finite exact implementation QA, not proofs of general content or real decay','checks':counts,'M6_local_not_global_ball_weight':weight(6,2,0).out(),'sharp_integer_valued_tests':sharp,'polynomial_hankel_tests':hankel,'rational_counterexample':{'M':3,'p':2,'h':3,'N':0,'d':0,'leading_X_coefficient':det(B).out(),'polynomial_content_divisible_by':4},'not_claimed':['rational pole measure integral','positive net content for the Hermite rational determinant','period p-adic values','numeric Galois action','conjecture proof']},ensure_ascii=False,indent=2))
