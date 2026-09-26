"""Exact complete-sum Jacobi transform in a real cyclotomic field.

No prime-by-prime or summand-by-summand gcd estimates are used.
Python 3.10+, SymPy for exact field and Smith computations.
"""
from __future__ import annotations
from fractions import Fraction as F
from math import comb, gcd, lcm, log
from functools import reduce
from typing import Sequence
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

Vec = tuple[F, ...]

class RealCyclotomic:
    def __init__(self, M: int):
        if M < 4 or M % 2:
            raise ValueError('M must be even and >= 4.')
        self.M, self.h = M, M // 2
        self.I = [a for a in range(1, self.h) if gcd(a, M) == 1]
        self.r = len(self.I)
        z, x = sp.symbols('z x')
        phi = sp.Poly(sp.cyclotomic_poly(M,z),z)
        C = [sp.Integer(2),x]
        for k in range(2,self.r+1):
            C.append(sp.expand(x*C[-1]-C[-2]))
        f = phi.nth(self.r)
        for k in range(1,self.r+1):
            f += phi.nth(self.r+k)*C[k]
        self.f = sp.Poly(f,x)
        assert self.f.degree()==self.r and self.f.LC()==1
        self.fc = [int(self.f.nth(k)) for k in range(self.r)]
        self.zero = tuple(F(0) for _ in range(self.r))
        self.one = tuple(F(int(k==0)) for k in range(self.r))
        self.t = self.reduce([0,1])
        u = [self.zero,self.one]
        for k in range(1,M):
            u.append(self.sub(self.mul(self.t,u[-1]),u[-2]))
        assert u[M] == self.zero
        self.u = u[:M]

    def reduce(self, a: Sequence[int|F]) -> Vec:
        v=list(map(F,a))+[F(0)]*max(0,self.r-len(a))
        for j in range(len(v)-1,self.r-1,-1):
            c=v[j]
            if c:
                for k in range(self.r):
                    v[j-self.r+k]-=c*self.fc[k]
        return tuple(v[:self.r])
    def add(self,a:Vec,b:Vec)->Vec:
        return tuple(x+y for x,y in zip(a,b))
    def sub(self,a:Vec,b:Vec)->Vec:
        return tuple(x-y for x,y in zip(a,b))
    def scale(self,a:Vec,c:int|F)->Vec:
        return tuple(x*c for x in a)
    def mul(self,a:Vec,b:Vec)->Vec:
        v=[F(0)]*(2*self.r-1)
        for j,x in enumerate(a):
            for k,y in enumerate(b):
                v[j+k]+=x*y
        return self.reduce(v)
    def direction(self,q:Sequence[int])->list[Vec]:
        if len(q)!=self.r:
            raise ValueError(f'Expected {self.r} coordinates in the order {self.I}.')
        U=[]
        for k in range(self.M):
            v=self.zero
            for a,coef in zip(self.I,q):
                v=self.add(v,self.scale(self.u[(a*k)%self.M],int(coef)))
            U.append(v)
        return U
    def partials(self,q:Sequence[int],d:int)->tuple[list[Vec],list[Vec]]:
        U=self.direction(q)
        sums=[]
        acc=self.zero
        j=0
        for k in range(1,self.h*d+self.r+1):
            acc=self.add(acc,self.scale(U[k%self.M],F(1,k*k)))
            if k==self.h*j+self.r:
                sums.append(acc); j+=1
        assert len(sums)==d+1
        return U,sums
    def transform(self,q:Sequence[int],n:int,L:int=0)->dict:
        if n<0 or L<0:
            raise ValueError('n and L must be nonnegative.')
        U,S=self.partials(q,n+L)
        w=[comb(n,j)*comb(n+L+j,n) for j in range(n+1)]
        A=sum(w)
        B=self.zero
        for j,a in enumerate(w):
            B=self.add(B,self.scale(S[L+j],a))
        return {'A':A,'B':B,'b':self.scale(B,F(1,A)),'U':U,'S0':S[0]}
    def old_transform(self,q:Sequence[int],d:int)->dict:
        T=self.transform(q,d,0)
        A=(1+T['A'])//2
        B=self.scale(self.add(T['B'],T['S0']),F(1,2))
        assert 2*A==1+T['A']
        return {'A':A,'B':B,'b':self.scale(B,F(1,A))}
    def multiplication_matrix(self,v:Vec)->sp.Matrix:
        cols=[]
        for j in range(self.r):
            e=tuple(F(int(i==j)) for i in range(self.r))
            col=self.mul(v,e)
            cols.append([sp.Rational(x.numerator,x.denominator) for x in col])
        return sp.Matrix.hstack(*map(sp.Matrix,cols))
    def denominator_norm(self,v:Vec)->tuple[int,int,list[int]]:
        D=reduce(lcm,(x.denominator for x in v),1)
        c=self.scale(v,D)
        S=smith_normal_form(self.multiplication_matrix(c),domain=ZZ)
        si=[abs(int(S[j,j])) for j in range(self.r)]
        g=1
        for s in si:
            g*=gcd(D,s)
        assert D**self.r%g==0
        return D**self.r//g,D,si
    def evaluate(self,v:Vec, dps:int=80):
        import mpmath as mp
        with mp.workdps(dps):
            t=2*mp.cos(2*mp.pi/self.M)
            return sum(mp.mpf(x.numerator)/x.denominator*t**j for j,x in enumerate(v))

def mellin_dual(n:int,L:int,s:F)->tuple[F,F]:
    """V and dV/ds exactly; safe at a zero numerator."""
    v,d=F(1),F(0)
    for j in range(1,n+1):
        a=F(j)-s
        v,d=v*a,d*a-v
    for j in range(n+1):
        a=s+L+j
        if not a:
            raise ZeroDivisionError('Pole of Mellin rational function.')
        v,d=v/a,d/a-v/(a*a)
    return v,d

def jacobi_coefficients(n:int,L:int)->list[int]:
    """Coefficient of u^(L+j), j=0,...,n, of the Rodrigues polynomial."""
    return [(-1)**j*comb(n,j)*comb(n+L+j,n) for j in range(n+1)]

def log_int(n:int)->float:
    if n<=0: raise ValueError('positive integer required')
    return log(n)

def rational_error_certificate(M:int,n:int,L:int) -> F:
    """Uniform bound for |xi_q - b_q| / ||q||_1, valid in every embedding.

    Derived AFTER applying Rodrigues to the complete residual integral.
    No numerical integration and no unproved cancellation assumptions.
    """
    K=RealCyclotomic(M)
    A=sum(comb(n,j)*comb(n+L+j,n) for j in range(n+1))
    result=F(0)
    for k in range(K.r+1,K.r+K.h+1):
        if k%K.h==0:  # U_q(k)=0 identically for every direction
            continue
        s=F(k,K.h)
        b,db=F(1),F(0)
        S,T=F(1),F(0)
        for j in range(1,n+1):
            b,db=b*(j-s)/j,(db*(j-s)-b)/j
            S,T=abs(b)+S/2,abs(db)+T/2
        beta=F(1)
        for j in range(n+1):
            beta/=L+s+j
            if j: beta*=j
        H=sum((F(1)/(L+s+j) for j in range(n+1)),F(0))
        result+=beta*(S*H+T)
    return F(M,4*K.h*K.h*A)*result

def full_norm_certificate(M:int,q:Sequence[int],n:int,L:int)->dict:
    """Entire denominator-ideal norm with the rational global error bound."""
    K=RealCyclotomic(M)
    X=K.transform(q,n,L)
    norm,D,si=K.denominator_norm(X['b'])
    delta=rational_error_certificate(M,n,L)
    Q=sum(map(abs,q))
    if Q==0:
        raise ValueError('q must be nonzero')
    certificate=F(norm)*Q**K.r*delta*(F(M,2)+delta)**(K.r-1)
    return {'nonzero':X['b']!=K.zero,'A':X['A'],'denominator_norm':norm,
            'coordinate_denominator':D,'smith':si,'delta':delta,
            'norm_certificate':certificate}
