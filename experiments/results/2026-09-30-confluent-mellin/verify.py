#!/usr/bin/env python3
"""Exact arithmetic audit of recurrence-adapted Hankel / Schur approximants.
Python 3.10+; requires sympy and mpmath. No network access, no floating-point
arithmetic is used in field operations, determinant identities, or denominator
ideal norms. Numerical errors are exploratory diagnostics, not certificates.
"""
from __future__ import annotations
from fractions import Fraction as F
from dataclasses import dataclass
from functools import reduce
from math import gcd, lcm
from pathlib import Path
import json, argparse, time
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
import mpmath as mp

class Field:
    def __init__(self, coeffs, M):
        self.f = tuple(F(c) for c in coeffs)  # monic, increasing powers
        assert self.f[-1] == 1
        self.r = len(self.f)-1
        self.M = M
        self.zero = self.elt(0)
        self.one = self.elt(1)
        self.t = self.elt([0,1])
    def elt(self, a):
        if isinstance(a, E):
            assert a.K is self
            return a
        if isinstance(a, (int,F)):
            a=[F(a)]
        a=list(map(F,a))
        if len(a)<self.r:a += [F(0)]*(self.r-len(a))
        for k in range(len(a)-1,self.r-1,-1):
            c=a[k]
            for j in range(self.r):a[k-self.r+j]-=c*self.f[j]
        return E(self,tuple(a[:self.r]))

@dataclass(frozen=True)
class E:
    K: Field
    c: tuple
    def __bool__(self):return any(self.c)
    def __add__(self,o):
        o=self.K.elt(o);return self.K.elt([a+b for a,b in zip(self.c,o.c)])
    __radd__=__add__
    def __neg__(self):return self.K.elt([-a for a in self.c])
    def __sub__(self,o):return self+-self.K.elt(o)
    def __rsub__(self,o):return self.K.elt(o)+-self
    def __mul__(self,o):
        o=self.K.elt(o); n=self.K.r
        c=[F(0)]*(2*n-1)
        for i in range(n):
            for j in range(n):c[i+j]+=self.c[i]*o.c[j]
        return self.K.elt(c)
    __rmul__=__mul__
    def inverse(self):
        if not self: raise ZeroDivisionError('zero field element')
        # Extended Euclidean algorithm in Q[t].
        def trim(a):
            a=list(a)
            while len(a)>1 and not a[-1]:a.pop()
            return a
        def add(a,b,sgn=1):
            c=[F(0)]*max(len(a),len(b))
            for i,x in enumerate(a):c[i]+=x
            for i,x in enumerate(b):c[i]+=sgn*x
            return trim(c)
        def mul(a,b):
            c=[F(0)]*(len(a)+len(b)-1)
            for i,x in enumerate(a):
                for j,y in enumerate(b):c[i+j]+=x*y
            return trim(c)
        def divmodp(a,b):
            a=trim(a); b=trim(b)
            q=[F(0)]*max(1,len(a)-len(b)+1)
            while any(a) and len(a)>=len(b):
                d=len(a)-len(b);c=a[-1]/b[-1];q[d]=c
                for j,x in enumerate(b):a[d+j]-=c*x
                a=trim(a)
            return trim(q),a
        a,b=list(self.K.f),trim(self.c)
        s,t=[F(0)],[F(1)]
        while any(b):
            q,rem=divmodp(a,b);a,b=b,rem;s,t=t,add(s,mul(q,t),-1)
        assert len(a)==1
        return self.K.elt([x/a[0] for x in s])
    def __truediv__(self,o):return self*self.K.elt(o).inverse()
    def __rtruediv__(self,o):return self.K.elt(o)*self.inverse()
    def __pow__(self,n):
        if n<0:return self.inverse()**(-n)
        a,b=self.K.one,self
        while n:
            if n&1:a=a*b
            b=b*b;n//=2
        return a
    def values(self):
        out=[]
        for a in range(1,self.K.M//2):
            if gcd(a,self.K.M)==1:
                t=2*mp.cos(2*mp.pi*a/self.K.M)
                out.append(sum(mp.mpf(c.numerator)/c.denominator*t**i for i,c in enumerate(self.c)))
        return out
    def serial(self):return [str(c) for c in self.c]

def det(A):
    n=len(A)
    if not n:return F(1)
    B=[list(row) for row in A];d=B[0][0]*0+1
    for j in range(n):
        k=next((k for k in range(j,n) if B[k][j]),None)
        if k is None:return d*0
        if k!=j:B[k],B[j]=B[j],B[k];d=-d
        piv=B[j][j];d=d*piv
        for i in range(j+1,n):
            if not B[i][j]:continue
            s=B[i][j]/piv
            for k in range(j+1,n):B[i][k]-=s*B[j][k]
            B[i][j]=B[i][j]*0
    return d

def solve_det(A,b):
    n=len(A);B=[list(row)+[bi] for row,bi in zip(A,b)]
    K=b[0].K;d=K.one
    for j in range(n):
        k=next((k for k in range(j,n) if B[k][j]),None)
        if k is None:raise ValueError('singular principal block')
        if k!=j:B[k],B[j]=B[j],B[k];d=-d
        piv=B[j][j];d*=piv
        for i in range(j+1,n):
            if not B[i][j]:continue
            s=B[i][j]/piv
            for k in range(j+1,n+1):B[i][k]-=s*B[j][k]
            B[i][j]=K.zero
    x=[K.zero]*n
    for i in range(n-1,-1,-1):x[i]=(B[i][-1]-sum((B[i][j]*x[j] for j in range(i+1,n)),K.zero))/B[i][i]
    return x,d

def multiplication_matrix(b):
    K=b.K
    cols=[(b*(K.t**j)).c for j in range(K.r)]
    return [[cols[j][i] for j in range(K.r)] for i in range(K.r)]

def denominator_norm(b):
    # O_K = Z[2 cos(2 pi/M)] for these maximal real cyclotomic fields.
    # beta=D*b. [O_K : D*O_K+beta*O_K]=g. N d(b)=D**r/g.
    K=b.K;D=lcm(*(c.denominator for c in b.c));beta=D*b
    T=multiplication_matrix(beta)
    T=sp.Matrix([[int(c) for c in row] for row in T])
    S=smith_normal_form((D*sp.eye(K.r)).row_join(T),domain=sp.ZZ)
    g=1
    for i in range(K.r):g*=abs(int(S[i,i]))
    assert D**K.r%g==0
    return D**K.r//g

def norm(b):return det(multiplication_matrix(b))

POLYS={4:[0,1],8:[-2,0,1],10:[-1,-1,1],12:[-3,0,1],16:[2,0,-4,0,1],30:[1,-4,-4,1,1]}

def make_problem(M,q,max_n):
    K=Field(POLYS[M],M);h=M//2
    theta=2*mp.cos(2*mp.pi/M)
    assert abs(sum(mp.mpf(c.numerator)/c.denominator*theta**i for i,c in enumerate(K.f))) < mp.mpf(10)**(-mp.mp.dps+10), "wrong defining polynomial / embedding"
    inds=[a for a in range(1,h) if gcd(a,M)==1]
    assert len(inds)==len(q)==K.r
    u=[K.zero,K.one]
    for k in range(1,M):u.append(K.t*u[-1]-u[-2])
    assert u[M]==K.zero
    U=[sum((qj*u[(a*v)%M] for a,qj in zip(inds,q)),K.zero) for v in range(h)]
    R=[sum((U[v]/(v+h*n)**2 for v in range(1,h)),K.zero) for n in range(2*max_n+3)]
    b=[K.zero]
    for Rn in R:b.append(Rn-b[-1])
    # High-precision true period, computed independently from trigamma.
    xis=[]
    for embedding in inds:
        val=mp.mpf('0')
        for v in range(1,h):
            uv=sum(qj*mp.sin(2*mp.pi*embedding*a*v/M)/mp.sin(2*mp.pi*embedding/M) for a,qj in zip(inds,q))
            Tv=(mp.polygamma(1,mp.mpf(v)/(2*h))-mp.polygamma(1,mp.mpf(v+h)/(2*h)))/(4*h*h)
            val+=uv*Tv
        xis.append(val)
    return K,inds,R,b,xis

def run(max_n=6):
    mp.mp.dps=100
    cases=[(8,[1,-2]),(10,[1,-2]),(12,[1,-2]),(16,[1,-2,1,-1]),(30,[1,-2,1,-1])]
    output=[]
    for M,q in cases:
        K,inds,R,b,xis=make_problem(M,q,max_n)
        for n in range(1,max_n+1):
            C=[[R[i+j]+R[i+j+1] for j in range(n)] for i in range(n)]
            d=R[:n]
            try:c,D=solve_det(C,d)
            except ValueError:
                output.append(dict(M=M,q=q,n=n,status='singular_principal_block'));continue
            a=sum((di*ci for di,ci in zip(d,c)),K.zero)
            gamma=-D*a
            H=[[b[i+j] for j in range(n+1)] for i in range(n+1)]
            assert det(H)==gamma
            vals=a.values();gn=denominator_norm(gamma);an=denominator_norm(a)
            nn=norm(a)*an
            assert nn.denominator==1  # exact ideal-norm sanity check
            # determinant polynomial identity checked at two extra exact xi values
            for z in [1,2]:
                Hz=[[b[i+j]+((-1)**(i+j))*z for j in range(n+1)] for i in range(n+1)]
                assert det(Hz)==D*(z-a)
            err=abs(xis[0]-vals[0])
            lognet=mp.log(an)+mp.log(err)+sum(mp.log(abs(x)) for x in vals[1:])
            row=dict(M=M,q=q,n=n,status='ok',schur_a=a.serial(),det_C=D.serial(),gamma=gamma.serial(),
                denominator_norm_a=str(an),denominator_norm_gamma=str(gn),
                log_den_a=float(mp.log(an)),log_den_gamma=float(mp.log(gn)),
                log_abs_error=float(mp.log(err)),log_diagnostic_net=float(lognet),
                xi=float(xis[0]),a_value=float(vals[0]))
            output.append(row)
            print(f'M={M:2d} n={n} logden raw={row["log_den_gamma"]:8.3f} reduced={row["log_den_a"]:8.3f} logerr={row["log_abs_error"]:8.3f} lognet={row["log_diagnostic_net"]:8.3f}',flush=True)
    return output

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--max-n',type=int,default=6);ap.add_argument('--output',default='results.json');args=ap.parse_args()
    if not 1<=args.max_n<=30:ap.error('--max-n must be between 1 and 30')
    t=time.time();result=run(args.max_n)
    Path(args.output).write_text(json.dumps(dict(description='Exact identities and exact finite denominator ideals; error diagnostics are numerical, not rigorous bounds.',precision_decimal=mp.mp.dps,max_n=args.max_n,seconds=time.time()-t,results=result),ensure_ascii=False,indent=2),encoding='utf-8')
