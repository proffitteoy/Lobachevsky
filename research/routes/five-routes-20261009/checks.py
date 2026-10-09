#!/usr/bin/env python3
"""Exact finite-field checks for the five-route Lobachevsky audit.

Requires Python >=3.10 and sympy. Uses integer and modular arithmetic only.
Finite checks validate formulas and implementations, not the all-order claim.
No source repository or user files are modified.
"""
from __future__ import annotations
import json
import math
import platform
import random
from fractions import Fraction
from pathlib import Path
import sympy as sp

Z = sp.Symbol('Z')

class CyclotomicRing:
    def __init__(self, m: int):
        self.m = m
        self.phi = list(reversed([int(x) for x in sp.Poly(sp.cyclotomic_poly(m,Z),Z).all_coeffs()]))
        self.d = len(self.phi)-1
        self.zero = (0,)*self.d
        self.one = (1,)+(0,)*(self.d-1)
        self.z = self.reduce([0,1])
        self.zinv = self.power(self.z,m-1)
        t=self.add(self.z,self.zinv)
        self.u=[self.zero,self.one]
        for k in range(1,m):
            self.u.append(self.sub(self.mul(t,self.u[-1]),self.u[-2]))
        assert self.u[m] == self.zero
    def reduce(self, a):
        a=list(a)+[0]*max(0,self.d-len(a))
        for i in range(len(a)-1,self.d-1,-1):
            c=a[i]
            if c:
                for j in range(self.d):
                    a[i-self.d+j]-=c*self.phi[j]
        return tuple(a[:self.d])
    def add(self,a,b): return tuple(x+y for x,y in zip(a,b))
    def sub(self,a,b): return tuple(x-y for x,y in zip(a,b))
    def scale(self,a,c): return tuple(c*x for x in a)
    def mul(self,a,b):
        x=[0]*(2*self.d-1)
        for i,ai in enumerate(a):
            for j,bj in enumerate(b): x[i+j]+=ai*bj
        return self.reduce(x)
    def power(self,a,n):
        v=self.one
        while n:
            if n&1: v=self.mul(v,a)
            a=self.mul(a,a); n//=2
        return v
    def automorphism(self,a,b):
        z=self.power(self.z,b); v=self.zero
        for c in reversed(a): v=self.add(self.mul(v,z),self.scale(self.one,c))
        return v
    def eval(self,a,z,mod):
        x=0
        for c in reversed(a): x=(x*z+c)%mod
        return x

def rank_mod(A,p):
    if not A: return 0
    A=[[x%p for x in row] for row in A]
    n=len(A); m=len(A[0]); r=0
    for c in range(m):
        pivot=next((i for i in range(r,n) if A[i][c]),None)
        if pivot is None: continue
        A[r],A[pivot]=A[pivot],A[r]
        inv=pow(A[r][c],-1,p)
        A[r]=[(x*inv)%p for x in A[r]]
        for i in range(r+1,n):
            fac=A[i][c]
            if fac: A[i]=[(x-fac*y)%p for x,y in zip(A[i],A[r])]
        r+=1
        if r==n: break
    return r

def valuation_det_cap(A,p,E):
    """v_p(det A), capped at E, via exact local elimination.

The matrix is known modulo p**E. A capped output is a lower bound.
"""
    A=[row[:] for row in A]; modulus=p**E; total=0; n=len(A); i=0
    while i<n:
        pivot=next(((r,c) for r in range(i,n) for c in range(i,n) if A[r][c]%p),None)
        if pivot is None:
            total+=n-i
            if total>=E: return E
            modulus//=p
            if modulus==1: return E
            for r in range(i,n):
                for c in range(i,n): A[r][c]=(A[r][c]% (modulus*p))//p
            continue
        r,c=pivot
        A[i],A[r]=A[r],A[i]
        for row in A: row[i],row[c]=row[c],row[i]
        inv=pow(A[i][i]%modulus,-1,modulus)
        for r in range(i+1,n):
            fac=A[r][i]*inv%modulus
            for c in range(i+1,n): A[r][c]=(A[r][c]-fac*A[i][c])%modulus
            A[r][i]=0
        i+=1
    return min(total,E)

def lift_root(z,m,p,E):
    modulus=p
    for _ in range(1,E):
        nxt=modulus*p
        err=(pow(z,m,nxt)-1)%nxt
        # err is divisible by the previous modulus.
        corr=(-(err//modulus)*pow((m*pow(z,m-1,p))%p,-1,p))%p
        z+=modulus*corr; modulus=nxt
        assert pow(z,m,modulus)==1
    return z

def finite_matrices(ring,U,m,n,k0,p,z,E=3):
    mod=p**E; z=lift_root(z,m,p,E)
    v=[ring.eval(u,z,mod) for u in U]
    J=n-1; T=m*J
    R1=[0]*(T+1); R2=[0]*(T+1); P1=[0]*(T+1); P2=[0]*(T+1)
    for k in range(1,T+1):
        R1[k]=R1[k-1]; R2[k]=R2[k-1]; P1[k]=P1[k-1]; P2[k]=P2[k-1]
        uk=v[k%m]
        if k%p:
            inv=pow(k,-1,mod)
            R1[k]=(R1[k]+uk*inv)%mod; R2[k]=(R2[k]+uk*inv*inv)%mod
        else:
            assert k%(p*p)
            inv=pow(k//p,-1,mod)
            P1[k]=(P1[k]+uk*inv)%mod; P2[k]=(P2[k]+uk*inv*inv)%mod
    h=(k0*p+m-1)//m
    assert 0<h<n
    c=v[(p*k0)%m]*pow(k0*k0,-1,mod)%mod
    if c%p==0: return None
    B=[[0]*n for _ in range(n)]
    leading=[[0]*n for _ in range(n)]
    for r in range(n):
        active=int(r>=h)
        if not active:
            # The relevant coefficients vanish in the algebraic field,
            # not merely modulo the testing prime.
            assert P1[m*r]==P2[m*r]==0
            B[r][r]=-R2[m*r]%mod
        else:
            assert (P2[m*r]-c)%mod==0
            B[r][r]=(-p*p*R2[m*r]-P2[m*r])%mod
            leading[r][r]=-c%p
        for s in range(r+1,n):
            scale=active+int(s>=h)
            reg=(R1[m*s]-R1[m*r])%mod
            pp=(P1[m*s]-P1[m*r])%mod
            if scale==0:
                assert pp==0
                entry=reg
            else:
                entry=(p**scale*reg+p**(scale-1)*pp)%mod
            B[r][s]=B[s][r]=entry*pow(m*(s-r),-1,mod)%mod
    # Independent expression for the Schur complement modulo p.
    S=[[B[r][s]%p for s in range(h)] for r in range(h)]
    for r in range(h):
        for s in range(h):
            correction=0
            for j in range(h,n):
                br=v[(p*k0)%m]*pow(k0*m*(j-r),-1,p)%p
                bs=v[(p*k0)%m]*pow(k0*m*(j-s),-1,p)%p
                assert B[r][j]%p == br
                correction+=br*bs
            S[r][s]=(S[r][s]+correction*pow(c,-1,p))%p
    rs=rank_mod(S,p)
    rb=rank_mod([[x%p for x in row] for row in B],p)
    assert rb==n-h+rs
    val=valuation_det_cap(B,p,E)
    assert (val==0)==(rs==h)
    assert val>=min(E,h-rs)
    # Full-period, unimodular column filter: upper bidiagonal C.
    C=[[int(i==j)+int(j==i+1) for j in range(n)] for i in range(n)]
    filt=[[sum(leading[i][k]*C[k][j] for k in range(n))%p for j in range(n)] for i in range(n)]
    assert rank_mod(filt,p)==n-h
    return {"M":m,"n":n,"k0":k0,"p":p,"embedding_root_mod_p":z%p,
            "active_p2_rank":n-h,"schur_size":h,"schur_nullity_mod_p":h-rs,
            "valuation_of_scaled_determinant_cap3":val,
            "valuation_of_original_determinant": (-2*(n-h)+val if val<3 else None),
            "valuation_lower_bound_if_capped": (-2*(n-h)+3 if val==3 else None)}

def independent_integer_crosschecks():
    rng=random.Random(20261009); count=0
    for p in [3,5,7,11]:
        for n in range(1,7):
            for mode in range(6):
                A=[[rng.randrange(-30,31) for j in range(n)] for i in range(n)]
                if mode==1: A[0]=[p*x for x in A[0]]
                if mode==2: A=[[p*x for x in row] for row in A]
                if mode==3 and n>1: A[-1]=[x+p*y for x,y in zip(A[0],A[-1])]
                if mode==4 and n>1: A[-1]=A[0][:]
                if mode==5: A[0]=[p*p*x for x in A[0]]
                det=abs(int(sp.Matrix(A).det())); v=0
                if det==0: v=3
                else:
                    while det%p==0: det//=p; v+=1
                assert valuation_det_cap([[x%(p**3) for x in row] for row in A],p,3)==min(3,v)
                count+=1
    return count

def main():
    cases=[]; exceptional=[]; summaries=[]; identities=0
    moduli=[8,10,12,14,16,18,20,24,30,32]
    for m in moduli:
        ring=CyclotomicRing(m)
        I=[a for a in range(1,m//2) if math.gcd(a,m)==1]
        qs=[tuple([1]+[0]*(len(I)-1)),tuple([1]*len(I)),tuple((-1)**j for j in range(len(I)))]
        if m%4==0 and len(I)>1:
            qs.append(tuple([1]+[0]*(len(I)-2)+[-1]))
        qs=list(dict.fromkeys(qs))
        for q in qs:
            U=[]
            for k in range(m):
                s=ring.zero
                for a,qa in zip(I,q): s=ring.add(s,ring.scale(ring.u[(a*k)%m],qa))
                U.append(s)
            k0=next(k for k in range(1,m//2) if U[k]!=ring.zero)
            for b in I:
                for k in range(1,m):
                    assert U[(b*k)%m]==ring.mul(ring.u[b],ring.automorphism(U[k],b))
                    identities+=1
            summary={"M":m,"I":I,"q":q,"k0":k0,"tested_branches":0,"schur_singular":0}
            for n in [8,12,16,24]:
                T=m*(n-1)
                lo=T//(k0+1)
                hi=(T+k0-1)//k0
                for p0 in sp.primerange(lo+1,hi):
                    p=int(p0)
                    if p%m!=1 or p<=n+(n//4) or p*p<=m*(n+n//4): continue
                    root=pow(int(sp.primitive_root(p)),(p-1)//m,p)
                    for a in I:
                        z=pow(root,a,p)
                        v=finite_matrices(ring,U,m,n,k0,p,z)
                        if v is None:
                            exceptional.append({"M":m,"q":q,"n":n,"p":p,"embedding":a})
                            continue
                        v['q']=q; v['embedding']=a
                        cases.append(v); summary['tested_branches']+=1
                        summary['schur_singular']+=int(v['schur_nullity_mod_p']>0)
            summaries.append(summary)
    histogram={}
    for c in cases:
        key=str(c['valuation_of_scaled_determinant_cap3'])
        histogram[key]=histogram.get(key,0)+1
    budgets=[]
    for m in moduli:
        r=int(sp.totient(m))//2
        # Exact rational coefficient for the complete finite-place upper bound.
        coef=Fraction(r)*(Fraction(m)+Fraction(1,m))
        budgets.append({"M":m,"degree":r,"finite_place_quadratic_coefficient":str(coef),
                        "net_upper_certificate_coefficient":float(coef)-math.log(4)})
    out={"date":"2026-10-09","python":platform.python_version(),"sympy":sp.__version__,
         "independent_integer_determinant_crosschecks":independent_integer_crosschecks(),
         "scope":"Exact finite checks, not an all-order independence proof. Only split primes in experiments; the report's algebraic argument is broader.",
         "moduli":moduli,"cyclotomic_galois_identities_checked":identities,
         "local_branch_cases":len(cases),"scaled_det_valuation_cap3_histogram":histogram,
         "fixed_coefficient_exceptions":exceptional,"direction_summaries":summaries,
         "cases":cases,"full_cost_upper_certificates":budgets}
    target=Path(__file__).with_name('results.json')
    target.write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({k:out[k] for k in ['cyclotomic_galois_identities_checked','local_branch_cases','scaled_det_valuation_cap3_histogram']},ensure_ascii=False,indent=2))
    print('exceptions',len(exceptional))
    print('nontrivial cancellation examples',json.dumps([c for c in cases if c['valuation_of_scaled_determinant_cap3']>0][:5],ensure_ascii=False))
    print('saved',target)
if __name__=='__main__': main()
