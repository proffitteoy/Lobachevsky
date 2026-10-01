#!/usr/bin/env python3
"""Original independent standard-library audit; no source-checker imports."""
from fractions import Fraction as F
from math import comb, gcd, factorial
from collections import Counter
from itertools import permutations
from functools import lru_cache
import json


def trim(a):
    a=list(a)
    while a and not a[-1]: a.pop()
    return a

def plus(a,b):
    c=[F(0)]*max(len(a),len(b))
    for i,z in enumerate(a): c[i]+=z
    for i,z in enumerate(b): c[i]+=z
    return trim(c)

def times(a,b):
    if not a or not b: return []
    c=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]+=x*y
    return trim(c)

def scale(a,b): return trim([b*x for x in a])
def power(a,n):
    c=[F(1)]
    for _ in range(n): c=times(c,a)
    return c

def divide(a,b):
    a,b=trim(a),trim(b)
    assert b
    q=[F(0)]*max(0,len(a)-len(b)+1)
    while len(a)>=len(b):
        k=len(a)-len(b); z=a[-1]/b[-1];q[k]=z
        for j,x in enumerate(b):a[k+j]-=z*x
        a=trim(a)
    return trim(q),a

def peval(a,t):
    z=F(0)
    for c in reversed(a):z=z*t+c
    return z

@lru_cache(None)
def cyclotomic(n):
    a=[F(-1)]+[F(0)]*(n-1)+[F(1)]
    for d in range(1,n):
        if n%d==0:
            a,r=divide(a,cyclotomic(d));assert not r
    return tuple(a)

class Field:
    def __init__(self,M):
        self.M=M;self.phi=cyclotomic(M);self.deg=len(self.phi)-1
        self.zero=(F(0),)*self.deg;self.one=self.red([F(1)])
        self.Z=[self.red([F(0)]*i+[F(1)]) for i in range(M)]
        self.delta=self.sub(self.Z[1],self.Z[-1]);self.idelta=self.inverse(self.delta)
    def red(self,a):
        r=divide(a,self.phi)[1]
        return tuple(r+[F(0)]*(self.deg-len(r)))
    def add(self,a,b):return tuple(x+y for x,y in zip(a,b))
    def sub(self,a,b):return tuple(x-y for x,y in zip(a,b))
    def mul(self,a,b):return self.red(times(a,b))
    def scale(self,a,c):return tuple(x*c for x in a)
    def total(self,terms):
        z=self.zero
        for a in terms:z=self.add(z,a)
        return z
    def inverse(self,a):
        r,s=trim(self.phi),trim(a);u,v=[],[F(1)]
        while s:
            q,t=divide(r,s);r,s=s,t;u,v=v,plus(u,scale(times(q,v),-1))
        assert len(r)==1 and r[0]
        return self.red(scale(u,1/r[0]))
    def field_det(self,A):
        n=len(A);out=self.zero
        for pi in permutations(range(n)):
            z=self.one
            for i in range(n):z=self.mul(z,A[i][pi[i]])
            inversions=sum(pi[i]>pi[j] for i in range(n) for j in range(i+1,n))
            out=self.add(out,self.scale(z,(-1)**inversions))
        return out


def vp(x,p):
    x=F(x)
    if not x:return 10**8
    a,b=abs(x.numerator),x.denominator;r=0
    while a%p==0:r+=1;a//=p
    while b%p==0:r-=1;b//=p
    return r

def coeff_bound(x,p):return min(vp(a,p) for a in x)
def ell(x,p):
    k=0
    while x>=p:x//=p;k+=1
    return k

BER=[F(1)]
for n in range(1,70):
    BER.append(-sum(F(comb(n+1,j))*BER[j] for j in range(n))/(n+1))

def c_sequence(K,Q,step=1,n=None,delta=None):
    if n is None:n=K.M
    inv=K.idelta if delta is None else K.inverse(delta)
    return [K.mul(inv,K.total(K.scale(K.Z[(step*u*k)%K.M],q) for u,q in enumerate(Q) if q)) for k in range(n)]

@lru_cache(None)
def bern_residue(M,k,e):
    # Residue-ball Bernoulli expansion for Hermite moment coefficient of c(k).
    n=2*e+1
    return F((-1)**(e+1),M)*sum(F(comb(n,j))*k**(n-j)*M**j*BER[j] for j in range(n+1))

def moments(K,M,c,count):
    return [K.total(K.scale(c[k],bern_residue(M,k,e)) for k in range(1,M)) for e in range(count)]

def H(K,M,c,j):
    return K.total(K.scale(c[k%M],F(1,k*k)) for k in range(1,j+1))

@lru_cache(None)
def rational_parts(M,h,N,e):
    J=N+h
    def grid(n):
        z=[F(1)]
        for k in range(1,n+1):z=times(z,[F((M*k)**2),F(1)])
        return z
    num=[F(0)]*e+power(grid(N),6);den=grid(J)
    # Quotient is recovered by interpolation-free reverse-series recurrence.
    degree=len(num)-1-J
    nr,dr=num[::-1],den[::-1]
    rev=[]
    for k in range(max(0,degree+2)):
        rev.append((nr[k] if k<len(nr) else F(0))-sum(dr[j]*rev[k-j] for j in range(1,min(k,J)+1)))
    quotient=rev[:degree+1][::-1] if degree>=0 else []
    B=rev[degree+1] if degree>=-1 else F(0)
    residues=[]
    for k in range(N+1,J+1):
        node=-(M*k)**2
        derivative=F((-1)**(k-1)*M**(2*J-2)*factorial(J-k)*factorial(J+k),2*k*k)
        residues.append((k,peval(num,node)/derivative))
    assert B==sum((x for _,x in residues),F(0))
    assert B.denominator==1
    return tuple(quotient),tuple(residues),B

def actual(K,M,c,mom,h,N,e):
    quotient,res,B=rational_parts(M,h,N,e)
    A=K.total(K.scale(mom[k],x) for k,x in enumerate(quotient))
    A=K.sub(A,K.total(K.scale(H(K,M,c,M*k),x) for k,x in res))
    return A,B

counts=Counter(); examples=[]
cases=[(6,2),(6,3),(10,2),(10,5),(12,2),(12,3),(14,2),(14,7),
       (15,3),(15,5),(18,2),(18,3),(20,2),(20,5),(21,3),(21,7),
       (24,2),(24,3),(28,2),(28,7),(30,2),(30,3),(30,5),(36,2),(36,3),(40,2),(40,5),(45,3),(45,5)]
for M,p in cases:
    K=Field(M);P=1;a=0;m=M
    while m%p==0:P*=p;a+=1;m//=p
    I=[u for u in range(1,(M+1)//2) if gcd(u,M)==1]
    directions=[{I[0]:1},{u:(1 if k%2==0 else -2) for k,u in enumerate(I)}]
    if M==12:directions.extend([{1:1,5:1},{1:1,5:-1}])
    if M==15:directions.append({1:1,2:1,4:1,7:-1})
    directions=[dict(items) for items in dict.fromkeys(tuple(sorted(q.items())) for q in directions)]
    for q in directions:
        Q=[0]*M
        for u,z in q.items():Q[u]=z;Q[M-u]=-z
        Qlow=[sum(Q[u] for u in range(v,M,m)) for v in range(m)]
        assert all(Qlow[(-v)%m]==-Qlow[v] for v in range(m))
        assert all(not Qlow[v] for v in range(m) if gcd(v,m)>1)
        counts['antisymmetric_lower_indexing']+=1
        c=c_sequence(K,Q)
        zero=not any(Qlow)
        if m==2:
            assert zero;alpha=K.zero;lower=[K.zero]*m
        else:
            dm=K.sub(K.Z[P%M],K.Z[-P%M]);alpha=K.mul(dm,K.idelta)
            assert coeff_bound(alpha,p)>=0 and coeff_bound(K.inverse(alpha),p)>=0
            lower=c_sequence(K,Qlow,step=P,n=m,delta=dm)
            counts['alpha_unit_certificates']+=1
        for k in range(m):
            assert c[P*k]==K.mul(alpha,lower[k])
            counts['primitive_direction_core_coefficients']+=1
        assert zero==all(c[P*k]==K.zero for k in range(m))
        # Direct finite weights and fiber formula on every P residue.
        L=1
        while L<max(2,m-1):L*=p
        den={u:K.inverse(K.sub(K.one,K.Z[(u*P*L)%M])) for u in range(M) if Q[u]}
        fiber_polys={v:[F(Q[v+m*k]) for k in range(P)] for v in range(m) if gcd(v,m)==1}
        for b in range(P):
            Av={v:K.total(K.scale(K.Z[((v+m*k)*b)%M],Q[v+m*k]) for k in range(P)) for v in fiber_polys}
            predicted=all(not divide(f,cyclotomic(p**(a-vp(b,p))))[1] for f in fiber_polys.values()) if b else zero
            fiber_zero=all(x==K.zero for x in Av.values())
            assert predicted==fiber_zero
            weights=[]
            for ell0 in range(min(L,len(fiber_polys)+1)):
                full=K.mul(K.idelta,K.total(K.scale(K.mul(K.Z[(u*(b+P*ell0))%M],den[u]),Q[u]) for u in den))
                folded=K.mul(K.idelta,K.total(K.mul(Av[v],K.mul(K.Z[(P*v*ell0)%M],K.inverse(K.sub(K.one,K.Z[(P*v*L)%M])))) for v in Av))
                assert full==folded
                weights.append(full)
                counts['finite_ball_fiber_identities']+=1
            assert fiber_zero==all(w==K.zero for w in weights)
            counts['complete_residue_support_tests']+=1
        mom=moments(K,M,c,24);lowmom=moments(K,m,lower,24)
        for j in (M,2*M,4*M):
            shell=K.total(K.scale(c[k%M],F(1,k*k)) for k in range(1,j+1) if k%P)
            assert H(K,M,c,j)==K.add(shell,K.scale(K.mul(alpha,H(K,m,lower,j//P)),F(1,P*P)))
            counts['finite_harmonic_decompositions']+=1
        for h,N,d in ((1,0,0),(2,0,0),(3,0,2),(2,1,0),(3,1,1),(2,2,1)):
            r0=d+5*N-h;J=N+h;C=vp(factorial(2*J),p)+2*ell(m*J,p)
            matrix=[]
            for i in range(h):
                row=[]
                for j in range(h):
                    e=d+i+j;r=e+5*N-h
                    A,B=actual(K,M,c,mom,h,N,e)
                    Al,Bl=actual(K,m,lower,lowmom,h,N,e)
                    if r<-1:assert B==0
                    else:assert (B/F(M)**(2*r+2)).denominator==1
                    assert B==F(P)**(2*r+2)*Bl
                    counts['Laurent_exact_scalings']+=1
                    E=K.sub(A,K.scale(K.mul(alpha,Al),F(P)**(2*r)))
                    shell_bound=2*(a-1)*min(r,0)
                    assert coeff_bound(E,p)>=shell_bound
                    counts['actual_core_error_bounds']+=1
                    bound=shell_bound if zero else min(2*a*r-C,shell_bound)
                    assert coeff_bound(A,p)>=bound
                    counts['actual_constant_entry_bounds']+=1
                    if zero and a==1 or zero and r>=0 or r>=0 and 2*a*r>=C:
                        assert coeff_bound(A,p)>=0
                        counts['sufficient_integrality_checks']+=1
                    row.append(A)
                matrix.append(row)
            if zero and r0==-1:
                assert coeff_bound(K.field_det(matrix),p)>=-2*(a-1)
                counts['minus_one_determinant_bounds']+=1
        # Separate finite quadrature checks for I_Omega-YB, including nonzero core.
        if M in (6,12,15,24) and q==directions[0]:
            R=a+3;T=p**R
            wden={u:K.inverse(K.sub(K.one,K.Z[(u*T)%M])) for u in range(M) if Q[u]}
            weights={x:K.mul(K.idelta,K.total(K.scale(K.mul(K.Z[(u*x)%M],wden[u]),Q[u]) for u in wden)) for x in range(T) if x%P}
            Y=K.total(K.scale(w,F(1,x*x)) for x,w in weights.items())
            for e in range(4):
                quad=K.total(K.scale(w,(2*e+1)*(-1)**e*x**(2*e)) for x,w in weights.items())
                exact=K.sub(mom[e],K.scale(K.mul(alpha,lowmom[e]),P**(2*e)))
                assert coeff_bound(K.sub(quad,exact),p)>=R
                counts['polynomial_shell_core_congruences']+=1
            for j in (M,-M,2*M,-2*M):
                quad=K.total(K.scale(w,F(1,(x-j)**2)) for x,w in weights.items())
                shellH=K.sub(H(K,M,c,abs(j)),K.scale(K.mul(alpha,H(K,m,lower,abs(j)//P)),F(1,P*P)))
                assert coeff_bound(K.add(K.sub(quad,Y),shellH),p)>=R-3*(a-1)
                counts['signed_shell_pole_congruences']+=1
        if M==6 and p==2 and q=={1:1}:
            A,_=actual(K,M,c,mom,1,0,0)
            assert A==K.scale(K.one,F(-459,400))
            examples.append({'M':6,'p':2,'actual_A00':'-459/400','v2':-4,'lower_qprime':Qlow})
# Threshold algebra is checked exactly; asymptotic inference is proved in the review.
thresholds=[]
for p in (2,3,5,7,11):
    for a in (1,2,3,4):
        lam=F(a*(p-1)+1,5*a*(p-1)-1)
        assert F(1,5)<lam<=F(1,2)
        assert a*(5*lam-1)==(lam+1)/F(p-1)
        counts['exact_threshold_algebra']+=1
        thresholds.append({'p':p,'a':a,'threshold':str(lam)})
print(json.dumps({'status':'passed','method':'Independent original Fraction/cyclotomic power-basis implementation; no author-code imports, no real-period evaluation.',
 'conductors':sorted(set(M for M,p in cases)),'mixed_prime_cases':len(cases),'counts':dict(counts),
 'counted_checks':sum(counts.values()),'boundary_examples':examples,'thresholds':thresholds,
 'valuation_note':'Coefficientwise rational p-adic lower bounds certify all places above p; they are not asserted to be exact ramified valuations.'},indent=2,ensure_ascii=False))
