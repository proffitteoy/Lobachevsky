"""Eventual exact rational-polynomial certificates; split integer progressions when requested."""
import sympy as S
from functools import lru_cache
from math import lcm
z=S.Symbol('z', integer=True)
class SplitRequired(Exception):
    def __init__(self, modulus): self.modulus=modulus

def canon(x): return S.cancel(x)

class Engine:
    def __init__(self): self.threshold=0; self.steps=[]
    def positive_after(self, p, allow_zero=False):
        p=S.Poly(p,z)
        if p.is_zero:
            assert allow_zero
            return 0
        assert p.LC()>0, p
        if p.degree()==0: return 0
        B=1+max(abs(c/p.LC()) for c in p.all_coeffs()[1:])
        return int(S.floor(B))+1
    def floor(self,x):
        x=canon(x); num,den=S.fraction(x)
        pn,pd=S.Poly(num,z),S.Poly(den,z)
        if pd.LC()<0: pn,pd=-pn,-pd
        u,v=S.div(pn,pd)
        h=1
        for (k,),c in u.terms():
            if k: h=lcm(h,int(S.denom(c)))
        if h!=1: raise SplitRequired(h)
        c=u.eval(0); f=u.as_expr()-c+S.floor(c)
        if c==S.floor(c) and not v.is_zero and v.LC()<0: f-=1
        w=S.Poly(pn.as_expr()-f*pd.as_expr(),z)
        threshold=max(self.positive_after(pd.as_expr()),self.positive_after(w.as_expr(),True),self.positive_after(pd.as_expr()-w.as_expr()))
        self.threshold=max(self.threshold,threshold)
        self.steps.append((str(x),str(f),threshold))
        return canon(f)
    @lru_cache(None)
    def moments(self,n,a,b,m):
        if n==0: return (S.Integer(0),)*3
        n_threshold=self.positive_after(n)
        self.threshold=max(self.threshold,n_threshold)
        self.steps.append(('n>0: '+str(n),'positive',n_threshold))
        qa=self.floor(a/m); qb=self.floor(b/m)
        ar=canon(a-qa*m); br=canon(b-qb*m)
        s1=canon(n*(n-1)/2);s2=canon(n*(n-1)*(2*n-1)/6)
        if ar==0: f0=f1=f2=S.Integer(0)
        else:
            ymax=self.floor((ar*(n-1)+br)/m)
            if ymax==0: f0=f1=f2=S.Integer(0)
            else:
                z0,z1,z2=self.moments(canon(ymax),canon(m),canon(m-br+ar-1),canon(ar))
                f0=canon(n*ymax-z0); f1=canon(ymax*s1-(z2-z0)/2); f2=canon(n*ymax*ymax-2*z1-z0)
        return tuple(map(canon,(qa*s1+qb*n+f0,qa*s2+qb*s1+f1,qa*qa*s2+2*qa*qb*s1+qb*qb*n+2*qa*f1+2*qb*f0+f2)))
    def alternating(self,n,inv,C):
        e0,e1,_=self.moments(canon(n/2),inv,S.Integer(0),canon(C/2))
        o0,o1,_=self.moments(canon(n/2),inv,canon((inv-1)/2),canon(C/2))
        H=canon(-inv*n/(2*C)-e0+o0+S.Rational(1,2))
        K=canon(-inv*n*(n-1)/(2*C)-2*e1+2*o1+o0+n/4)
        return H,K
    def column(self,M,C,inv,j):
        A=canon(C*j/M);B=canon(C-A)
        HC,KC=self.alternating(C,inv,C); HA,KA=self.alternating(A,inv,C); HB,KB=self.alternating(B,inv,C)
        return canon(((S.Rational(4*j,M)-2)*KC+2*(KB-KA+(B-A)*HC+A*HA-B*HB))/C)

def certificate(M, residue, modulus=1, offset=0):
    from math import gcd
    N=4*M;d=S.expand(N*(modulus*z+offset)+residue)
    C=S.expand(4*N*d**3);D=S.expand(1+2*N*d);A=S.expand(1-2*N*d+4*N*N*d*d)
    engine=Engine(); inds=[j for j in range(1,(M+1)//2) if gcd(j,M)==1]
    matrix=[[engine.column(M,C,inv,j) for j in inds] for inv in (D,A)]
    return engine,inds,matrix

def partition_certificates(M, residue, modulus=1, offset=0):
    """Finite exact progression partition. Cost can be large; no interpolation."""
    try:
        engine, inds, matrix = certificate(M,residue,modulus,offset)
        yield {'M':M,'r':residue,'modulus':modulus,'offset':offset,
               'threshold':engine.threshold,'indices':inds,
               'matrix':[[str(v) for v in row] for row in matrix],
               'floor_certificates':engine.steps}
    except SplitRequired as ex:
        for e in range(ex.modulus):
            yield from partition_certificates(M,residue,modulus*ex.modulus,offset+modulus*e)
