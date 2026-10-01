#!/usr/bin/env python3
"""Original exact QA for the revived Legendre and separated-trace interfaces.

No network, third-party package, external code execution, or conjectural
period identities. All field arithmetic, traces, Mellin tests, and
denominator checks use Python's standard-library Fraction.
"""
from fractions import Fraction as Q
from math import comb, gcd, lcm
import json
from pathlib import Path
from functools import lru_cache


def mobius(n):
    ans, p = 1, 2
    while p * p <= n:
        if n % p == 0:
            n //= p
            ans = -ans
            if n % p == 0:
                return 0
            while n % p == 0:
                n //= p
        p += 1
    return -ans if n > 1 else ans


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def divide_monic_exact(a,b):
    a=list(a);b=list(b)
    assert b[-1]==1 and len(a)>=len(b)
    q=[0]*(len(a)-len(b)+1)
    for k in range(len(q)-1,-1,-1):
        q[k]=a[k+len(b)-1]
        for j,c in enumerate(b):a[k+j]-=q[k]*c
    assert not any(a)
    return q


@lru_cache(None)
def cyclotomic_coefficients(n):
    p=[-1]+[0]*(n-1)+[1]
    for d in divisors(n):
        if d<n:p=divide_monic_exact(p,cyclotomic_coefficients(d))
    return tuple(p)


class Cyclo:
    def __init__(self, m):
        self.m = m
        self.mod = list(cyclotomic_coefficients(m))
        self.d = len(self.mod)-1
        self.zero = (Q(0),)*self.d
        self.one = self.scalar(1)
        self.z = self.reduce([0,1])
        self.theta = self.add(self.z,self.pow(self.z,m-1))

    def scalar(self,c): return (Q(c),)+(Q(0),)*(self.d-1)
    def reduce(self,v):
        v = [Q(c) for c in v]+[Q(0)]*max(0,self.d-len(v))
        for k in range(len(v)-1,self.d-1,-1):
            c=v[k]
            for j in range(self.d): v[k-self.d+j]-=c*self.mod[j]
        return tuple(v[:self.d])
    def add(self,a,b): return tuple(x+y for x,y in zip(a,b))
    def scale(self,a,c): return tuple(Q(c)*x for x in a)
    def mul(self,a,b):
        v=[Q(0)]*(2*self.d-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b): v[i+j]+=x*y
        return self.reduce(v)
    def pow(self,a,n):
        r=self.one
        while n:
            if n&1: r=self.mul(r,a)
            a=self.mul(a,a); n//=2
        return r
    def trace(self,a):
        return sum(a[k]*sum(d*mobius(self.m//d) for d in divisors(gcd(self.m,k))) for k in range(self.d))
    def trace_real(self,a):
        assert self.add(a,self.scale(tuple(self.subst(a,self.m-1)),-1))==self.zero
        return self.trace(a)/2
    def subst(self,a,g):
        r=self.zero
        for k,c in enumerate(a): r=self.add(r,self.scale(self.pow(self.z,g*k),c))
        return r
    def u_table(self):
        u=[self.zero,self.one]
        for k in range(1,self.m): u.append(self.add(self.mul(self.theta,u[-1]),self.scale(u[-2],-1)))
        assert u[self.m]==self.zero
        return u[:self.m]


def frac(v): return str(v.numerator) if v.denominator==1 else f'{v.numerator}/{v.denominator}'


def legendre_case(m,q,nmax=6):
    F=Cyclo(m); h=m//2; inds=[a for a in range(1,h) if gcd(a,m)==1]; r=len(inds)
    assert len(q)==r
    u=F.u_table()
    U=[]
    for k in range(m):
        v=F.zero
        for a,c in zip(inds,q): v=F.add(v,F.scale(u[(a*k)%m],c))
        U.append(v)
    sums=[]
    s=F.zero
    for k in range(1,h*nmax+r+1):
        s=F.add(s,F.scale(U[k%m],Q(1,k*k)))
        if k>=r and (k-r)%h==0: sums.append(s)
    assert len(sums)==nmax+1
    a=F.add(F.scalar(3),F.theta)
    rows=[]
    for n in range(nmax+1):
        B=F.zero; BL=F.zero; A=0; AL=0
        for j in range(n+1):
            w=comb(n,j)*comb(n+j,j)
            wl=1 if j==0 else w//2
            assert j==0 or w%2==0
            A+=w;AL+=wl
            B=F.add(B,F.scale(sums[j],w)); BL=F.add(BL,F.scale(sums[j],wl))
        assert A==2*AL-1
        assert B==F.add(F.scale(BL,2),F.scale(sums[0],-1))
        an=F.pow(a,n)
        c=F.trace_real(F.mul(an,B))
        ell=lcm(*range(1,h*n+r+1))
        assert (c*ell*ell).denominator==1
        rows.append({'n':n,'A':A,'C_trace':frac(c),'trace_denominator':c.denominator,
                     'clearing_lcm':ell,'B_coefficients':[frac(v) for v in B]})
    return {'M':m,'q':q,'r':r,'h':h,'theta':list(map(frac,F.theta)),'rows':rows}


def mellin_checks():
    out=[]
    for n in [0,1,2,5,9,15]:
        for s in [Q(1,4),Q(1,3),Q(2,3),Q(5,4),Q(7,6)]:
            direct=sum(Q((-1)**j*comb(n,j)*comb(n+j,j),1)/(s+j) for j in range(n+1))
            logmoment=sum(Q((-1)**j*comb(n,j)*comb(n+j,j),1)/(s+j)**2 for j in range(n+1))
            product=1/s
            for j in range(1,n+1): product*=Q(j-s,j+s)
            derivative=product*(-1/s-sum(1/(Q(j)-s)+1/(Q(j)+s) for j in range(1,n+1)))
            assert direct==product and logmoment==-derivative
            out.append({'n':n,'s':frac(s),'V':frac(product),'minus_dV':frac(logmoment)})
    return out


def mod_prime_trace_checks():
    # Full-cyclotomic, unnormalised trace: p^2 Tr(a^p * delta B_p)
    # equals 2 Tr(a * delta S_h) mod p at pure-Legendre prime orders.
    out=[]
    for m,q in [(8,[1,-2]),(12,[1,-2]),(18,[1,-2,1])]:
        F=Cyclo(m);h=m//2;I=[a for a in range(1,h) if gcd(a,m)==1];r=len(I)
        u=F.u_table();U=[]
        for k in range(m):
            v=F.zero
            for a,c in zip(I,q):v=F.add(v,F.scale(u[(a*k)%m],c))
            U.append(v)
        delta=F.add(F.z,F.scale(F.pow(F.z,m-1),-1))
        Sh=F.zero
        for k in range(1,h+1):Sh=F.add(Sh,F.scale(U[k%m],Q(1,k*k)))
        St=F.mul(delta,Sh)
        a=F.add(F.scalar(2),F.z)
        target=2*F.trace(F.mul(a,St))
        for p in [11,13,17,19]:
            if p<=max(h,r) or m%p==0:continue
            sums=[];s=F.zero
            for k in range(1,h*p+r+1):
                s=F.add(s,F.scale(U[k%m],Q(1,k*k)))
                if k>=r and (k-r)%h==0:sums.append(s)
            B=F.zero
            for j in range(p+1):B=F.add(B,F.scale(sums[j],comb(p,j)*comb(p+j,j)))
            value=F.trace(F.mul(F.pow(a,p),F.mul(delta,B)))
            defect=p*p*value-target
            assert defect.denominator%p and defect.numerator%p==0
            out.append({'M':m,'q':q,'p':p,'constant':frac(target),'congruence_verified':True})
    return out


def trace_cancellation_example():
    F=Cyclo(12);u=F.u_table()
    U=[F.add(u[k%12],F.scale(u[(5*k)%12],-2)) for k in range(12)]
    delta=F.add(F.z,F.scale(F.pow(F.z,11),-1))
    Sh=F.zero
    for k in range(1,7):Sh=F.add(Sh,F.scale(U[k],Q(1,k*k)))
    S=F.mul(delta,Sh)
    v=F.add(F.scale(delta,-10125),F.scale(F.mul(F.theta,delta),-4544))
    a=F.add(F.add(F.scalar(3),F.theta),v)
    assert F.trace(F.mul(a,S))==0
    vals=[]
    for n in [1,11,13,17,19]:
        sums=[];s=F.zero
        for k in range(1,6*n+3):
            s=F.add(s,F.scale(U[k%12],Q(1,k*k)))
            if k>=2 and (k-2)%6==0:sums.append(s)
        B=F.zero
        for j in range(n+1):B=F.add(B,F.scale(sums[j],comb(n,j)*comb(n+j,j)))
        T=F.trace(F.mul(F.pow(a,n),F.mul(delta,B)))
        if n==1:assert T==Q(-150084,49)
        else:assert (n*T).denominator%n!=0
        vals.append({'n':n,'T_is_nonzero':T!=0,'denominator':T.denominator,
                     'claimed_p_layer_removed':n==1 or (n*T).denominator%n!=0,
                     'value':frac(T) if n==1 else 'exact numerator omitted for readability'})
    return {'M':12,'q':[1,-2],'a_coefficients':[frac(x) for x in a],
            'S_half_coefficients':[frac(x) for x in Sh],
            'trace_aS':frac(F.trace(F.mul(a,S))),'checks':vals}


def main():
    result={'exact_cyclotomic_cases':[legendre_case(m,q) for m,q in [(8,[1,-2]),(10,[1,-2]),(12,[1,-2]),(18,[1,-2,1])]],
            'mellin_rational_checks':mellin_checks(),'prime_trace_checks':mod_prime_trace_checks(),
            'trace_cancellation_example':trace_cancellation_example(),
            'scope':'Finite exact QA only. No zero period, numerical Galois action, or asymptotic budget is assumed.'}
    path=Path(__file__).with_name('exact-checks.json')
    path.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'cases':len(result['exact_cyclotomic_cases']),'mellin_checks':len(result['mellin_rational_checks']),
                      'prime_trace_checks':len(result['prime_trace_checks']),'output':str(path)},ensure_ascii=False))


if __name__=='__main__':main()
