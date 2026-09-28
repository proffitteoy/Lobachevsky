#!/usr/bin/env python3
"""Exact finite tests for cyclotomic coefficient-space projection.

All polynomial arithmetic, Rodrigues coefficients, Gram closest-vector search,
Smith denominator norms, and error certificates use rational/integer arithmetic.
mpmath is used only for descriptive numerical diagnostics, never for the CVP or
for the proven pass/fail inequalities. This script does NOT prove Milnor B.

Dependencies: Python >=3.10, sympy, mpmath. No network access required.
"""
from __future__ import annotations
import argparse
from fractions import Fraction as F
from functools import lru_cache
from math import comb, factorial, gcd, isqrt, prod
import json
import platform
from pathlib import Path
from typing import Any
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
import mpmath as mp

X = sp.Symbol('X')

def frac(x: Any) -> F:
    p,q=sp.fraction(x)
    return F(int(p),int(q))

def nearest(x: F) -> int:
    return (2*x.numerator+x.denominator)//(2*x.denominator)

def ceil_sqrt(x:F) -> int:
    if x<0: raise ValueError('negative square-root argument')
    k=isqrt(x.numerator//x.denominator)
    return k if k*k*x.denominator==x.numerator else k+1

def sqrt_upper(x:F,bits:int=128) -> F:
    return F(ceil_sqrt(x*(1<<(2*bits))),1<<bits)

def decimal(x:F|int, digits:int=18) -> str:
    if isinstance(x,int): return mp.nstr(mp.mpf(x),digits)
    return mp.nstr(mp.mpf(x.numerator)/x.denominator,digits)

def log10q(x:F|int) -> str:
    if isinstance(x,int): return mp.nstr(mp.log10(x),18)
    return mp.nstr(mp.log10(x.numerator)-mp.log10(x.denominator),18)

def rsum(M:int,k:int) -> int:
    return sum(int(sp.mobius(e))*(M//e) for e in sp.divisors(M) if (M//e) and k%(M//e)==0)

class Cyclotomic:
    def __init__(self,M:int):
        if M<4 or M%2: raise ValueError('M must be even and >=4')
        self.M=M; self.h=M//2; self.r=int(sp.totient(M))//2
        r=self.r
        phi=sp.Poly(sp.cyclotomic_poly(M,X),X)
        C=[sp.Poly(2,X),sp.Poly(X,X)]
        for j in range(2,r+1): C.append(sp.Poly(X*C[-1].as_expr()-C[-2].as_expr(),X))
        psi=sp.Poly(phi.nth(r),X)
        for j in range(1,r+1): psi+=phi.nth(r+j)*C[j]
        self.psi=psi
        assert psi.degree()==r and psi.LC()==1
        U=[sp.Poly(0,X),sp.Poly(1,X)]
        for k in range(2,M+1):
            U.append(sp.rem(sp.Poly(X*U[-1].as_expr()-U[-2].as_expr(),X),psi))
        assert U[M].is_zero
        self.Upoly=U
        self.basis=sp.Matrix(r,r,lambda i,j:U[j+1].nth(i))
        assert self.basis.det()==1
        self.binv=self.basis.inv()
        self.u=[]
        for k in range(M):
            v=self.binv*sp.Matrix([U[k].nth(i) for i in range(r)])
            assert all(x.q==1 for x in v)
            self.u.append(tuple(map(int,v)))
        self.reps=[a for a in range(1,self.h) if gcd(a,M)==1]
        assert len(self.reps)==r
        self.G=[[F(rsum(M,j-k)-rsum(M,j+k),4) for k in range(1,r+1)] for j in range(1,r+1)]
        self.Gsp=sp.Matrix([[sp.Rational(x.numerator,x.denominator) for x in row] for row in self.G])
        self.L,self.dd=self.ldl()
        self.theta=2*mp.pi/M
        self.Ftarget=[mp.im(mp.polylog(2,mp.e**(1j*a*self.theta))) for a in self.reps]
        T=mp.matrix([[mp.sin(a*j*self.theta) for j in range(1,r+1)] for a in self.reps])
        self.T=T
        self.gram_numeric_error=max(abs((T.T*T)[i,j]-mp.mpf(self.G[i][j].numerator)/self.G[i][j].denominator) for i in range(r) for j in range(r))
        H=mp.matrix([[mp.im(mp.polylog(2,mp.e**(1j*a*b*self.theta))) for a in self.reps] for b in self.reps])
        self.sigma_min_H=min(mp.svd(H,compute_uv=False))
        assert self.sigma_min_H > mp.pi**2/(30*M)
    def ldl(self):
        r=self.r; L=[[F(int(i==j)) for j in range(r)] for i in range(r)]; d=[F(0)]*r
        for j in range(r):
            d[j]=self.G[j][j]-sum(L[j][k]**2*d[k] for k in range(j))
            assert d[j]>0
            for i in range(j+1,r):
                L[i][j]=(self.G[i][j]-sum(L[i][k]*L[j][k]*d[k] for k in range(j)))/d[j]
        return L,d
    def norm2(self,delta:list[F]) -> F:
        return sum(delta[i]*self.G[i][j]*delta[j] for i in range(self.r) for j in range(self.r))
    def round_by_conditional_expectation(self,x:list[F]) -> tuple[list[int],F]:
        """Polynomial-time rational rounding with E <= trace(G)/4.

        This need not solve the CVP. It gives an all-dimension certified fallback;
        the exact CVP below is exponential in r and tested here only for r<=8.
        """
        z=[]; delta=[]
        for i,xi in enumerate(x):
            floor=xi.numerator//xi.denominator
            cross=sum(self.G[i][j]*delta[j] for j in range(i))
            zi=min((floor,floor+1), key=lambda k:self.G[i][i]*(F(k)-xi)**2+2*(F(k)-xi)*cross)
            z.append(zi);delta.append(F(zi)-xi)
        E=self.norm2(delta)
        assert E <= sum(self.G[i][i] for i in range(self.r))/4
        return z,E
    def closest(self,x:list[F]) -> tuple[list[int],F,int,F]:
        r=self.r
        simple=[nearest(v) for v in x]
        simpleE=self.norm2([F(simple[i])-x[i] for i in range(r)])
        best=list(simple); bestE=simpleE; cur=[0]*r; delta=[F(0)]*r; nodes=0
        def walk(k:int,used:F):
            nonlocal best,bestE,nodes
            if k<0:
                if used<bestE: best=cur.copy(); bestE=used
                return
            remaining=bestE-used
            if remaining<0:return
            offset=sum(self.L[j][k]*delta[j] for j in range(k+1,r))
            center=x[k]-offset
            width=ceil_sqrt(remaining/self.dd[k])+1
            c=center.numerator//center.denominator
            vals=range(c-width,c+width+2)
            for z in sorted(vals,key=lambda z:abs(F(z)-center)):
                nodes+=1
                term=self.dd[k]*(F(z)-center)**2
                if used+term>bestE:continue
                cur[k]=z;delta[k]=F(z)-x[k]
                walk(k-1,used+term)
        walk(r-1,F(0))
        assert self.norm2([F(best[i])-x[i] for i in range(r)])==bestE
        return best,bestE,nodes,simpleE
    @lru_cache(maxsize=None)
    def rodrigues(self,m:int) -> tuple[int,tuple[F,...],F]:
        M,h,r=self.M,self.h,self.r
        weights=[comb(3*m,j)*comb(4*m+j,3*m) for j in range(3*m+1)]
        A=sum(weights); sums=[F(0)]*r; accum=[F(0)]*r
        cutoffs={h*(m+j)+r:weights[j] for j in range(3*m+1)}
        for k in range(1,4*h*m+r+1):
            for i,v in enumerate(self.u[k%M]):
                if v:sums[i]+=F(v,k*k)
            if k in cutoffs:
                w=cutoffs[k]
                for i in range(r):accum[i]+=w*sums[i]
        Delta=self.certificate(m,A)
        return A,tuple(accum),Delta
    def certificate(self,m:int,A:int) -> F:
        n=3*m;L=m;h=self.h;r=self.r
        total=F(0)
        for k in range(r+1,r+h+1):
            if k%h==0:continue
            s=F(k,h);p=F(1);dp=F(0)
            S=F(1,1<<n);T=F(0)
            for j in range(1,n+1):
                dp=(dp*(j-s)-p)/j
                p=p*(j-s)/j
                wt=F(2**j,2**n)
                S+=wt*abs(p);T+=wt*abs(dp)
            den=prod(F(L+j)+s for j in range(n+1))
            beta=F(factorial(n))/den
            harmonic=sum(F(1)/(L+s+j) for j in range(n+1))
            total+=beta*(S*harmonic+T)
        return F(self.M,4*h*h*A)*total
    def beta_coords(self,z:list[int],q:list[int]) -> list[int]:
        return [sum(q[t]*z[j-1]*self.u[(a*j)%self.M][i] for t,a in enumerate(self.reps) for j in range(1,self.r+1)) for i in range(self.r)]
    def denominator_norm(self,beta:list[int],D:int) -> int:
        r=self.r
        polynomial=sum(beta[j]*self.Upoly[j+1] for j in range(r))
        mat=[]
        for j in range(r):
            rem=sp.rem(polynomial*self.Upoly[j+1],self.psi)
            vec=self.binv*sp.Matrix([rem.nth(i) for i in range(r)])
            mat.append(vec)
        mult=sp.Matrix.hstack(*mat)
        S=smith_normal_form(mult,domain=sp.ZZ)
        return prod(D//gcd(D,abs(int(S[i,i]))) for i in range(r))
    def audit(self,m:int,scale:str) -> dict[str,Any]:
        if m < 1: raise ValueError('m must be positive')
        if scale not in ('old-A', 'free-D'): raise ValueError('unknown scaling mode')
        A,raw,Delta=self.rodrigues(m)
        D=A if scale=='old-A' else 2**max(1,(6*m)//self.r)
        x=[F(D,A)*v for v in raw]
        z,E,nodes,simpleE=self.closest(x)
        _,rounding_bound=self.round_by_conditional_expectation(x)
        assert E <= rounding_bound
        # sin(2*pi/M)>=4/M. All entries: Delta+sqrt(E)/(D*sin theta).
        eps=Delta+F(self.M,4*D)*sqrt_upper(E)
        rankmat=sp.Matrix.hstack(*[sp.Matrix(self.beta_coords(z,[int(i==j) for i in range(self.r)])) for j in range(self.r)])
        determinant=int(rankmat.det())
        q=[(-1)**j for j in range(self.r)];Q=sum(map(abs,q))
        beta=self.beta_coords(z,q)
        denorm=self.denominator_norm(beta,D)
        budget=denorm*(Q**self.r)*eps*(F(self.M,2)+eps)**(self.r-1)
        actualE=max(abs(sum(mp.mpf(z[j])*self.T[i,j]/D for j in range(self.r))-self.Ftarget[i]) for i in range(self.r))/mp.sin(self.theta)
        assert actualE<=mp.mpf(eps.numerator)/eps.denominator*(1+mp.mpf('1e-70'))
        if eps<F(3,10*self.M*self.r):assert determinant!=0
        return dict(M=self.M,r=self.r,m=m,scale=scale,A=str(A),D=str(D),CVP_energy=decimal(E),coordinate_round_energy=decimal(simpleE),energy_ratio=decimal(E/simpleE) if simpleE else '1',CVP_nodes=nodes,eps_certificate=decimal(eps),actual_max_error_diagnostic=mp.nstr(actualE,18),normality_certified=eps<F(3,10*self.M*self.r),rank_exact=rankmat.rank(),q=q,denominator_ideal_norm=str(denorm),gcd_ideal_norm=str(D**self.r//denorm),log10_denominator_ideal_norm=log10q(denorm),log10_certified_budget=log10q(budget),certified_budget_below_one=budget<1,rounding_energy_fraction={'numerator':str(E.numerator),'denominator':str(E.denominator)})

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--moduli',default='8,10,12,14,16,18,20,24,28,30,32,36')
    ap.add_argument('--orders',default='1,2,3,4,6,8')
    ap.add_argument('--scales',default='old-A,free-D')
    ap.add_argument('--output',default='lobachevsky_joint_projection_results_20260928.json')
    args=ap.parse_args();mp.mp.dps=100
    rows=[];meta=[]
    for M in map(int,args.moduli.split(',')):
        field=Cyclotomic(M)
        meta.append(dict(M=M,r=field.r,real_cyclotomic_polynomial=str(field.psi.as_expr()),Gram=[[str(x) for x in row] for row in field.G],Gram_identity_numeric_residual=mp.nstr(field.gram_numeric_error,10),sigma_min_period_matrix=mp.nstr(field.sigma_min_H,18),proved_sigma_min_lower_bound=mp.nstr(mp.pi**2/(30*M),18)))
        for m in map(int,args.orders.split(',')):
            for scale in args.scales.split(','):
                row=field.audit(m,scale);rows.append(row)
                print(f'M={M:2} r={field.r} m={m:2} {scale:6} ratio={row["energy_ratio"]} logbudget={row["log10_certified_budget"]}',flush=True)
        Path(args.output).write_text(json.dumps(dict(status='Finite verification only; Milnor conjecture B is not proved',arithmetic='Exact rationals/integers for CVP, certificates, ranks and Smith norms',precision='100 decimal digits for numerical diagnostics only',environment=dict(python=platform.python_version(),sympy=sp.__version__,mpmath=mp.__version__),fields=meta,tests=rows),ensure_ascii=False,indent=2),encoding='utf-8')
    print('Saved',args.output,flush=True)
if __name__=='__main__': main()
