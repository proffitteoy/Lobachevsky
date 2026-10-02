#!/usr/bin/env python3
"""Exact checks for the all-order local formulas, not an asymptotic proof."""
from fractions import Fraction as F
from functools import reduce
from math import comb, gcd, lcm, isqrt
from pathlib import Path
import hashlib
import json
import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form

x,z=sp.symbols('x z')

class Field:
    def __init__(self,M):
        self.M=M; self.h=M//2
        pol=sp.Poly(sp.resultant(sp.cyclotomic_poly(M,z),z*z-x*z+1,z),x).sqf_part().monic()
        self.r=pol.degree(); self.red=[int(pol.nth(i)) for i in range(self.r)]
        self.zero=(F(0),)*self.r; self.one=(F(1),)+(F(0),)*(self.r-1)
        self.theta=self.reduce([0,1]); self.I=[a for a in range(1,self.h) if gcd(a,M)==1]
        self.sines=[self.zero,self.one]
        for k in range(1,M):self.sines.append(self.sub(self.mul(self.theta,self.sines[-1]),self.sines[-2]))
        assert self.sines[M]==self.zero
    def reduce(self,a):
        a=list(map(F,a))+[F(0)]*max(0,self.r-len(a))
        for j in range(len(a)-1,self.r-1,-1):
            for k in range(self.r):a[j-self.r+k]-=a[j]*self.red[k]
        return tuple(a[:self.r])
    def add(self,a,b):return tuple(v+w for v,w in zip(a,b))
    def sub(self,a,b):return tuple(v-w for v,w in zip(a,b))
    def scale(self,a,t):return tuple(v*t for v in a)
    def mul(self,a,b):
        v=[F(0)]*(2*self.r-1)
        for j,t in enumerate(a):
            for k,u in enumerate(b):v[j+k]+=t*u
        return self.reduce(v)
    def U(self,k,q):
        ans=self.zero
        for a,c in zip(self.I,q):ans=self.add(ans,self.scale(self.sines[(a*k)%self.M],c))
        return ans
    def sigma(self,a,p):
        # sigma_p(theta)=zeta^p+zeta^-p = u_{p+1}-u_{p-1}.
        theta_p=self.sub(self.sines[(p+1)%self.M],self.sines[(p-1)%self.M])
        ans=self.zero; power=self.one
        for c in a:ans=self.add(ans,self.scale(power,c));power=self.mul(power,theta_p)
        return ans
    def multiplication(self,a):
        cols=[self.mul(a,tuple(F(i==j) for i in range(self.r))) for j in range(self.r)]
        return sp.Matrix(self.r,self.r,lambda i,j:sp.Rational(cols[j][i].numerator,cols[j][i].denominator))
    def ideal(self,*a):
        C=sp.Matrix.hstack(*(self.multiplication(v) for v in a))
        d=lcm(*(int(v.q) for v in C))
        return hermite_normal_form((d*C).applyfunc(int))/d
    def residue(self,a,P):
        return tuple(F((t.numerator*pow(t.denominator,-1,P))%P) for t in a)

def tails(w):
    ans=[0]*(len(w)+1)
    for j in range(len(w)-1,-1,-1):ans[j]=ans[j+1]+w[j]
    return ans
def weights(m):
    n=3*m
    w0=[comb(n,j)*comb(4*m+j,n) for j in range(n+1)]
    wx=[comb(n-1,j)*comb(4*m-1+j,n-1) for j in range(n)]+[0]
    w1=[4*a-3*b for a,b in zip(w0,wx)]
    b=[comb(n,j)*comb(4*m+j-1,n) for j in range(n+1)]
    assert w1==[7*t for t in b]
    assert sum((-1)**j*t for j,t in enumerate(b))==(-1)**n
    assert reduce(gcd,w1)==7
    return w0,wx,w1
def valuation(a,p):
    a=F(a);v=0
    if a==0:return 10**9
    n=abs(a.numerator);d=a.denominator
    while n%p==0:n//=p;v+=1
    while d%p==0:d//=p;v-=1
    return v
def hnf(C):
    d=lcm(*(int(v.q) for v in C))
    return hermite_normal_form((d*C).applyfunc(int))/d
def intersection(B,C):
    return hnf(hnf(sp.Matrix.hstack(B.inv().T,C.inv().T)).inv().T)
def inverse_ideal(K,B):
    ans=None
    for j in range(K.r):
        L=K.multiplication(tuple(F(v) for v in B[:,j])).inv()
        ans=L if ans is None else intersection(ans,L)
    return hnf(ans)

counts={'coefficient_identity_and_exact_gcd':0,'complete_finite_sum_identity':0,
        'local_p2_all_branch_ideal_formula':0,'upper_half_q_independence':0,
        'unrestricted_large_prime_denominator_formula':0,
        'global_numerator_denominator_decomposition':0,
        'small_prime_remainder_support_and_bound':0,
        'cyclotomic_automorphism_identity':0}
for m in range(1,101):weights(m);counts['coefficient_identity_and_exact_gcd']+=1

samples=[]
for M in [4,6,8,10,12,14,16,18,20,22,24]:
    K=Field(M)
    qs=[tuple(int(j==0) for j in range(K.r)),tuple((j+1)*(-1)**j for j in range(K.r))]
    if K.r>1:qs.append(tuple(int(j==0)-int(j==K.r-1) for j in range(K.r)))
    ms=range(1,9) if M!=12 else list(range(1,9))+[24]
    for q in qs:
      for m in ms:
        w0,wx,w1=weights(m);L0,L1=tails(w0),tails(w1)
        A=sum(w0);Z=sum(w1);T=4*K.h*m+K.r
        def J(k):return max(0,(k-K.r+K.h-1)//K.h-m)
        partial=[K.zero]
        for k in range(1,T+1):partial.append(K.add(partial[-1],K.scale(K.U(k,q),F(1,k*k))))
        B0=K.zero;B1=K.zero
        for j in range(3*m+1):
            B0=K.add(B0,K.scale(partial[K.h*(m+j)+K.r],w0[j]))
            B1=K.add(B1,K.scale(partial[K.h*(m+j)+K.r],w1[j]))
        direct0=K.zero;direct1=K.zero
        for k in range(1,T+1):
            direct0=K.add(direct0,K.scale(K.U(k,q),F(L0[J(k)],k*k)))
            direct1=K.add(direct1,K.scale(K.U(k,q),F(L1[J(k)],k*k)))
        assert [B0,B1]==[direct0,direct1]
        counts['complete_finite_sum_identity']+=1
        C0=K.ideal(K.scale(K.one,A),B0);C1=K.ideal(K.scale(K.one,Z),B1)
        Nratio=F(C1.det()/C0.det())
        den0=F(1/K.ideal(K.one,B0).det());den1=F(1/K.ideal(K.one,B1).det())
        assert den0.denominator==den1.denominator==1
        denratio=den0/den1
        # a_i=(B_i)*d_i is coprime to d_i; G_i=(A_i)+a_i.
        # Compute its norm independently via an explicit common rational denominator.
        def numerator_content_norm(Ai,Bi):
            # Recover the denominator ideal through exact ideal inversion, then
            # intersect the actual coprime numerator with the normalizer via ideal sum.
            invden=K.ideal(K.one,Bi)
            # d_i inverse = (1,B_i); numerator ideal = (Bi)*(1,B_i)^-1.
            if Bi==K.zero:return F(Ai**K.r)
            a_basis=K.multiplication(Bi)*inverse_ideal(K,invden)
            G=hnf(sp.Matrix.hstack(sp.eye(K.r)*Ai,a_basis))
            return F(abs(G.det()))
        G0=numerator_content_norm(A,B0);G1=numerator_content_norm(Z,B1)
        assert Nratio==G1/G0*denratio
        counts['global_numerator_denominator_decomposition']+=1
        U1=K.U(1,q);NU1=K.multiplication(U1).det()
        moving=F(1)
        for p in sp.primerange(isqrt(T)+1,T+1):
            p=int(p)
            if M%p==0:continue
            P=p*p;S=[K.zero,K.zero]
            for t in range(1,T//p+1):
                up=K.U(p*t,q)
                for i,L in enumerate([L0,L1]):S[i]=K.add(S[i],K.scale(up,F(L[J(p*t)],t*t)))
            ideals=[]
            for i,B in enumerate([B0,B1]):
                # Direct complete B is computed independently of the short S sum.
                fullres=K.residue(K.scale(B,P),P)
                sres=K.residue(S[i],P)
                assert fullres==sres
                ideals.append(K.ideal(K.scale(K.one,P),sres))
            # HNF encodes every split/inert branch, not just coordinate gcd.
            predicted_ratio=F(ideals[1].det()/ideals[0].det())
            exponent=valuation(predicted_ratio,p)
            assert valuation(denratio,p)==exponent
            moving*=F(p)**exponent
            counts['unrestricted_large_prime_denominator_formula']+=1
            if (A*Z)%p!=0:
                assert valuation(Nratio,p)==exponent
                counts['local_p2_all_branch_ideal_formula']+=1
            assert K.U(p,q)==K.mul(K.sines[p%M],K.sigma(U1,p))
            counts['cyclotomic_automorphism_identity']+=1
            if 2*p>T and (NU1==0 or int(NU1)%p!=0):
                expected=0 if NU1==0 else K.r*(min(valuation(L1[J(p)],p),2)-min(valuation(L0[J(p)],p),2))
                assert valuation(denratio,p)==expected
                counts['upper_half_q_independence']+=1
            if M==12 and q==(1,0) and (m,p) in [(7,137),(24,359)]:
                samples.append({'M':M,'q':q,'m':m,'p':p,'T':T,'J':J(p),'A_mod_p':A%p,
                    'Z_mod_p':Z%p,'L0_mod_p2':L0[J(p)]%P,'L1_mod_p2':L1[J(p)]%P,
                    'content_norm_ratio_p_valuation':valuation(Nratio,p)})
        remainder=denratio/moving
        for p in sp.primerange(2,T+1):
            p=int(p);v=valuation(remainder,p)
            assert v==0 or p<=isqrt(T) or M%p==0
            a=0;power=p
            while power<=T:a+=1;power*=p
            assert abs(v)<=2*K.r*a
            remainder/=F(p)**v
        assert remainder==1
        counts['small_prime_remainder_support_and_bound']+=1

assert len(samples)==2
out={'status':'pass','counts':counts,'samples':samples,
     'warning':'Finite conformance checks only. All-order local identities are proved in the report. No asymptotic content estimate, density, winning subsequence, or original conjecture is inferred.'}
Path(__file__).with_name('exact-checks.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(out,ensure_ascii=False,indent=2))
