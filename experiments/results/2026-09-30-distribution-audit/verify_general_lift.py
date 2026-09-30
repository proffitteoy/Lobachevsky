#!/usr/bin/env python3
from math import gcd,comb,prod
from fractions import Fraction as F
from reduce_distribution import reduce_symbol,add_scaled,prime_divisors
import sympy as S
import json

def T(q,p,N):
    out={}
    for a,v in q.items():
        b=(pow(p,-1,N)*a)%N
        if 2*b>N:b=N-b;v=-v
        out[b]=out.get(b,F())+v
    return {a:v for a,v in out.items() if v}

def inv(q,p,N):
    ell=1;z=p%N
    while z!=1:z=z*p%N;ell+=1
    out={};cur=q
    for j in range(ell):
        add_scaled(out,cur.items(),F(p**j,1-p**ell));cur=T(cur,p,N)
    return out

def poly(q,k,N,scale=1):
    co={}
    for a,v in q.items():
        for j,c in [((scale*a*k)%N,v),((-scale*a*k)%N,-v)]:co[j]=co.get(j,F())+c
    return co

def equal_polys(co,cy,x):
    p=S.Poly.from_dict({(j,):S.Rational(v.numerator,v.denominator) for j,v in co.items() if v},x,domain=S.QQ)
    return p.rem(cy).is_zero

def partial(q,L,N,scale=1):
    co={}
    for k in range(1,L+1):add_scaled(co,poly(q,k,N,scale).items(),F(1,k*k))
    return co

def verify():
    x=S.Symbol('x');pairs=checks=double=multi=0
    for N in [4,6,8,10,12,18]:
        I=[a for a in range(1,N//2) if gcd(a,N)==1]
        q={a:F((-1)**j*(j+1)) for j,a in enumerate(I)}
        for mult in [2,3,5,6,10,15,21]:
            M=N*mult;ps=[p for p in prime_divisors(M) if N%p];R=prod(ps);t=mult//R
            w=q
            for p in ps:w=T(inv(w,p,N),p,N)
            qm={}
            for a,c in q.items():add_scaled(qm,reduce_symbol(a,N,M),c)
            cy=S.Poly(S.cyclotomic_poly(M,x),x,domain=S.QQ)
            for k in range(1,M+1):
                co=poly(qm,k,M)
                if k%t==0:
                    n=k//t;c=t*t*prod(p*(p*(n%p==0)-1) for p in ps)
                    add_scaled(co,poly(w,n,M,M//N).items(),-c)
                assert equal_polys(co,cy,x),(N,M,k)
                checks+=1
            pairs+=1
        if N in [4,6,8]:
            h=N//2;r=len(I)
            for p in [3,5]:
                if N%p==0:continue
                M=p*N;cy=S.Poly(S.cyclotomic_poly(M,x),x,domain=S.QQ)
                v=inv(q,p,N);tv=T(v,p,N);qm={}
                for a,c in q.items():add_scaled(qm,reduce_symbol(a,N,M),c)
                for m in [1,2]:
                    co={}
                    for j in range(3*m+1):
                        a=comb(3*m,j)*comb(4*m+j,3*m)
                        L=p*h*(m+j)+(p-1)*r
                        add_scaled(co,partial(qm,L,M).items(),a)
                        add_scaled(co,partial(v,L//p,M,p).items(),-a)
                        add_scaled(co,partial(tv,L,M,p).items(),p*a)
                    assert equal_polys(co,cy,x),(N,p,m,'double-scale')
                    double+=1
    for N,mult in [(4,15),(4,45),(6,35),(8,15)]:
        I=[a for a in range(1,N//2) if gcd(a,N)==1]
        q={a:F((-1)**j*(j+1)) for j,a in enumerate(I)}
        M=N*mult;ps=[p for p in prime_divisors(M) if N%p];R=prod(ps);t=mult//R
        A=prod(p-1 for p in ps);r=len(I);h=N//2;w=q
        for p in ps:w=T(inv(w,p,N),p,N)
        qm={}
        for a,c in q.items():add_scaled(qm,reduce_symbol(a,N,M),c)
        cy=S.Poly(S.cyclotomic_poly(M,x),x,domain=S.QQ)
        m=1;co={}
        for j in range(3*m+1):
            aa=comb(3*m,j)*comb(4*m+j,3*m)
            L=t*(R*h*(m+j)+A*r)
            add_scaled(co,partial(qm,L,M).items(),aa)
            for d in S.divisors(R):
                sw=w
                # S_d multiplies a by d, hence T with inverse residue d^-1.
                if d>1:sw=T(w,pow(int(d),-1,N),N)
                cut=(R//d)*h*(m+j)+(A*r)//d
                coeff=F((-1)**len(ps)*R*int(S.mobius(d)),int(d))
                add_scaled(co,partial(sw,cut,M,M//N).items(),-aa*coeff)
        assert equal_polys(co,cy,x),(N,M,'multi-scale')
        multi+=1
    return {'method':'exact rational polynomial remainders modulo cyclotomic polynomial',
      'arbitrary_multiple_pairs':pairs,'frequency_checks':checks,'double_scale_complete_sum_checks':double,'multi_scale_complete_sum_checks':multi,
      'result':'all passed','scope':'finite verification of formulas (11), (15), and (17); does not prove arithmetic asymptotics'}
if __name__=='__main__':print(json.dumps(verify(),indent=2))
