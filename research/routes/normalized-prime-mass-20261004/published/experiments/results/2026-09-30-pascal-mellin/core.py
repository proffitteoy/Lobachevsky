"""Exact arithmetic for the 2026-09-30 research audit.
Adapted, with independent checks, from the repository's RealCyclotomic interface.
No network access, credentials, or writes to a remote repository.
"""
from __future__ import annotations
from fractions import Fraction as F
from functools import reduce
from math import gcd, lcm, prod, log, factorial, comb, isqrt
import sympy as sp
from sympy.polys.domains import QQ, ZZ
from sympy.matrices.normalforms import smith_normal_form
import sys
sys.set_int_max_str_digits(0)
x=sp.Symbol('x')

def frac(v):
    if isinstance(v,F): return v
    return F(int(v.numerator),int(v.denominator))
def fs(v):
    v=frac(v); return str(v.numerator) if v.denominator==1 else f'{v.numerator}/{v.denominator}'
def lf(v):
    v=frac(v)
    if not v: return float('-inf')
    return log(abs(v.numerator))-log(v.denominator)
def lcms(vs): return reduce(lcm,vs,1)
def sgn(v): return (v>0)-(v<0)

def poly_mul(a,b,zero):
    c=[zero]*(len(a)+len(b)-1)
    for i,ai in enumerate(a):
        for j,bj in enumerate(b): c[i+j]+=ai*bj
    return c

def poly_pow(a,n,one,zero):
    out=[one]
    while n:
        if n&1: out=poly_mul(out,a,zero)
        n>>=1
        if n: a=poly_mul(a,a,zero)
    return out

def filt(cs,vs,n,zero): return sum((c*vs[n+i] for i,c in enumerate(cs)),zero)
def ffact(n): return F(factorial(n))

class Field:
    def __init__(self,M):
        if M<4 or M%2: raise ValueError('M must be even and >=4')
        self.M=M; self.h=M//2; self.I=[a for a in range(1,self.h) if gcd(a,M)==1]; self.r=len(self.I)
        ph=sp.Poly(sp.cyclotomic_poly(M,x),x)
        cc=[sp.Integer(2),x]
        for j in range(2,self.r+1): cc.append(sp.expand(x*cc[-1]-cc[-2]))
        self.psi=sp.Poly(ph.nth(self.r)+sum(ph.nth(self.r+j)*cc[j] for j in range(1,self.r+1)),x)
        self.K=QQ.alg_field_from_poly(self.psi); self.t=self.K.unit
        self.z=self.K.zero; self.o=self.K.one
        us=[self.z,self.o]
        for j in range(2,M+1): us.append(self.t*us[-1]-us[-2])
        assert us[M]==self.z
        self.us=us[:M]; self.pows=[self.o]
        for j in range(1,self.r): self.pows.append(self.pows[-1]*self.t)
        self.p0=[self.rat(v) for v in [0,0,1,-6,13,-12,4]]
    def rat(self,a):
        a=frac(a); return self.K.convert(QQ(a.numerator,a.denominator))
    def u(self,k): return self.us[k%self.M]
    def U(self,q,k): return sum((self.rat(v)*self.u(a*k) for v,a in zip(q,self.I)),self.z)
    def cs(self,b):
        arr=[frac(v) for v in reversed(b.to_list())]
        return arr+[F(0)]*(self.r-len(arr))
    def serial(self,b): return [fs(c) for c in self.cs(b)]
    def bound(self,b): return sum((abs(c)*2**j for j,c in enumerate(self.cs(b))),F(0))
    def polybound(self,cs): return sum((self.bound(c) for c in cs),F(0))
    def sign(self,b):
        """Exact sign in the largest real root embedding for r=2."""
        if self.r!=2: raise ValueError('sign is implemented only for degree two')
        a,c=self.cs(b); s=-int(self.psi.nth(1)); p=int(self.psi.nth(0)); disc=s*s-4*p
        a+=c*F(s,2); c/=2
        if not a: return sgn(c)
        if not c: return sgn(a)
        if sgn(a)==sgn(c): return sgn(a)
        diff=a*a-c*c*disc
        if not diff: return 0
        return sgn(a) if diff>0 else sgn(c)
    def det(self,H):
        n=len(H)
        if n==0: return self.o
        A=[row[:] for row in H]; ans=self.o
        for j in range(n):
            k=next((i for i in range(j,n) if A[i][j]!=self.z),None)
            if k is None: return self.z
            if j!=k: A[j],A[k]=A[k],A[j]; ans=-ans
            a=A[j][j]; ans*=a
            for i in range(j+1,n):
                if A[i][j]==self.z: continue
                v=A[i][j]/a
                for k in range(j+1,n): A[i][k]-=v*A[j][k]
                A[i][j]=self.z
        return ans
    def mm(self,A,B):
        return [[sum((A[i][k]*B[k][j] for k in range(len(B))),self.z) for j in range(len(B[0]))] for i in range(len(A))]
    def trans(self,A): return [list(row) for row in zip(*A)]
    def mulmat(self,b):
        cols=[self.cs(b*t) for t in self.pows]
        return sp.Matrix(self.r,self.r,lambda i,j:sp.Rational(cols[j][i].numerator,cols[j][i].denominator))
    def denominator(self,b):
        if b==self.z: return {'nonzero':False}
        cs=self.cs(b); D=lcms(c.denominator for c in cs)
        A=self.mulmat(b*self.rat(D)); assert all(v.q==1 for v in A)
        S=smith_normal_form(A,domain=ZZ)
        g=prod(gcd(D,abs(int(S[i,i]))) for i in range(self.r)); Nd=D**self.r//g
        N=F(int(A.det()),D**self.r); cert=abs(N)*Nd
        assert cert.denominator==1 and cert>=1
        return {'nonzero':True,'scalar_denominator':str(D),'ideal_denominator_norm':str(Nd),'norm':fs(N),
                'integral_norm_product':str(cert.numerator),'log_ideal_denominator_norm':log(Nd)}
    def sequences(self,q,L):
        U=[self.U(q,k) for k in range(self.M)]
        R=[sum((U[v]*self.rat(F(1,(v+self.h*n)**2)) for v in range(1,self.h)),self.z) for n in range(L+1)]
        vs=[self.z]
        for n in range(L): vs.append(R[n]-vs[-1])
        for n in range(L): assert vs[n]+vs[n+1]==R[n]
        return R,vs
    def regularizer(self,q):
        """Integral degree <=2 regularizer for every degree-two even conductor.
        The linear numerator is A X-B, X=t+1/t>2.
        Chebyshev doubling produces Z(x) with the same sign as the density.
        """
        if self.r!=2: raise ValueError('Degree-two regularizer only')
        ca=[self.u(a+1)-self.u(a-1) for a in self.I] # 2 cos(a theta)
        aa=[self.rat(v)*self.u(a) for v,a in zip(q,self.I)]
        A=aa[0]+aa[1]; B=aa[0]*ca[1]+aa[1]*ca[0]
        if A==self.z:
            sign=self.sign(-B); assert sign
            return [self.rat(sign)],{'sign_changes':0,'linear_A':self.serial(A),'linear_B':self.serial(B)}
        sign=self.sign(A)
        cross=self.sign((B-2*A)/A)>0
        if not cross:
            return [self.rat(sign)],{'sign_changes':0,'linear_A':self.serial(A),'linear_B':self.serial(B)}
        S0=2*self.o; S1=B
        for j in range(2,self.h+1): S0,S1=S1,B*S1-A*A*S0
        Ah=A**self.h
        scale=sign if self.h%2==0 else 1
        Z=[self.rat(scale)*Ah,-self.rat(scale)*S1,self.rat(scale)*Ah]
        assert all(c.denominator==1 for v in Z for c in self.cs(v))
        content=reduce(gcd,(abs(c.numerator) for v in Z for c in self.cs(v)),0)
        Z=[v/self.rat(content) for v in Z]
        # Check the exact polynomial identity after x=t^h.
        T=sp.Symbol('T'); X=T+1/T
        D0=sp.Integer(2); D1=X
        for j in range(2,self.h+1): D0,D1=D1,sp.expand(X*D1-D0)
        assert sp.expand(D1-(T**self.h+T**(-self.h)))==0
        return Z,{'sign_changes':1,'linear_A':self.serial(A),'linear_B':self.serial(B),'coefficients':list(map(self.serial,Z))}

def pascal(C,n):
    return [[C.rat(comb(i,j) if j<=i else 0) for j in range(n)] for i in range(n)]

def rowcol_scale(C,H):
    n=len(H); ds=[lcms(c.denominator for v in row for c in C.cs(v)) for row in H]
    A=[[v*C.rat(ds[i]) for v in row] for i,row in enumerate(H)]
    gs=[]
    for j in range(n):
        cs=[c for i in range(n) for c in C.cs(A[i][j])]
        assert all(c.denominator==1 for c in cs)
        g=reduce(gcd,(abs(c.numerator) for c in cs),0)
        if g==0: return None
        gs.append(g)
    scale=F(prod(ds),prod(gs))
    AA=[[A[i][j]/C.rat(gs[j]) for j in range(n)] for i in range(n)]
    assert all(c.denominator==1 for row in AA for v in row for c in C.cs(v))
    return {'row_lcms':list(map(str,ds)),'column_gcds':list(map(str,gs)),
            'scale':fs(scale),'log_scale':lf(scale)}

def atomic_bounds(B,Cmass,Zbound=F(1),m=0,E=0):
    sup=Zbound*F(1,108**m); atom=Zbound*36**m
    aid=F(B**B,factorial(B))*B**E*F(1,4**((B-1)**2))*(Cmass*sup)**B
    other=aid+F((B-1)**(B-1),factorial(B-1))*B**E*F(4**(B-1),4**((B-2)**2))*(Cmass*sup)**(B-1)*Cmass*atom
    return aid,other

def mellin_bounds(n,Cmass,Zbound=F(1),m=0):
    dim=(n+1)**2; rank=2*n+1
    a0,a1=1,3
    if n==0: a=1
    elif n==1: a=3
    else:
        for i in range(2,n+1): a0,a1=a1,6*a1-a0
        a=a1
    c=Cmass*Zbound*F(1,108**m)
    e=Cmass*Zbound*36**m*a**4
    root=isqrt(dim**dim); root+=bool(root*root<dim**dim)
    factor=F(root,2**(4*n*n*(n+1)))
    aid=factor*c**dim
    other=factor*sum((F(comb(dim,k))*c**(dim-k)*e**k for k in range(min(rank,dim)+1)),F(0))
    return aid,other,{'dimension':dim,'residue_rank':rank,'chebyshev_l1':a}

def hyperbola_basis(C,n):
    """Unimodular basis: 1,X,...,X^n,Y,...,Y^n; (XY-1)X^iY^j."""
    inds=[(i,j) for i in range(n+1) for j in range(n+1)];pos={v:i for i,v in enumerate(inds)}
    rows=[]
    for ij in [(i,0) for i in range(n+1)]+[(0,j) for j in range(1,n+1)]:
        row=[0]*len(inds);row[pos[ij]]=1;rows.append(row)
    for i in range(n):
        for j in range(n):
            row=[0]*len(inds);row[pos[i+1,j+1]]=1;row[pos[i,j]]=-1;rows.append(row)
    T=sp.Matrix(rows);assert abs(T.det())==1
    D=sp.Matrix([[int(i+k==j+l) for k,l in inds] for i,j in inds])
    TD=T*D*T.T;r=2*n+1
    assert all(TD[i,j]==0 for i in range(len(inds)) for j in range(len(inds)) if i>=r or j>=r)
    assert abs(TD[:r,:r].det())==1
    return [[C.rat(v) for v in row] for row in rows]
