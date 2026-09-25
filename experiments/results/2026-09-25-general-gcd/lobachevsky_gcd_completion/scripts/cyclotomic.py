"""Real cyclotomic power basis, integer arithmetic only.
Adapted from the previous conversation artifact's verify_general.py.
No external input files or network connections are needed.
"""
from functools import lru_cache
from math import gcd, comb
import sympy as sp
x,z=sp.symbols("x z")

@lru_cache(None)
def real_cyclotomic(M:int)->tuple[int,...]:
    if M<4 or M%2: raise ValueError('M must be even and >=4')
    r=int(sp.totient(M))//2
    rem=sp.Poly(sp.cyclotomic_poly(M,z),z)
    coeff=[0]*(r+1)
    for j in range(r,-1,-1):
        c=int(rem.nth(r+j));coeff[j]=c
        term=sum(comb(j,k)*z**(r+j-2*k) for k in range(j+1))
        rem-=sp.Poly(c*term,z)
    assert rem.is_zero and coeff[-1]==1
    return tuple(coeff)

class Field:
    def __init__(self,M:int):
        self.M=M;self.h=M//2;self.poly=real_cyclotomic(M);self.r=len(self.poly)-1
        self.I=[a for a in range(1,self.h) if gcd(a,M)==1]
        assert len(self.I)==self.r
        self.zero=(0,)*self.r;self.one=(1,)+(0,)*(self.r-1)
        self.powers=[self.one]
        for k in range(1,2*self.r+1):self.powers.append(self.mul_t(self.powers[-1]))
        # u_k=sin(2*pi*k/M)/sin(2*pi/M), integral in the real cyclotomic field.
        us=[self.zero,self.one]
        for k in range(1,M): us.append(tuple(a-b for a,b in zip(self.mul_t(us[k]),us[k-1])))
        assert us[M]==self.zero
        self.us=us[:M]
        assert self.u(M+1)==self.one
    def mul_t(self,v):
        top=v[-1]
        return tuple((v[j-1] if j else 0)-top*self.poly[j] for j in range(self.r))
    def u(self,k):return self.us[k%self.M]
    def mul_matrix(self,v):
        cols=[];w=tuple(v)
        for j in range(self.r):cols.append(w);w=self.mul_t(w)
        return sp.Matrix(self.r,self.r,lambda i,j:cols[j][i])

