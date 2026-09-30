#!/usr/bin/env python3
"""Exact audit of filtered Lobachevsky Hankel matrices.

Requires Python >=3.11 and SymPy. All algebra/valuation checks use exact
rational arithmetic. Logarithms are only used to summarize exact certificates.
No test direction is asserted to be an actual period relation.
"""
from __future__ import annotations
import argparse, csv, itertools, json, math, platform, time
from pathlib import Path
from functools import reduce
from fractions import Fraction
from math import gcd, lcm
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form

x = sp.Symbol('x')
MODULI = {
    8: x**2-2,
    10: x**2-x-1,
    12: x**2-3,
    16: x**4-4*x**2+2,
    30: x**4+x**3-4*x**2-4*x+1,
}

class Field:
    def __init__(self, M: int):
        self.M = M
        self.K = sp.QQ.alg_field_from_poly(sp.Poly(MODULI[M], x))
        self.r = sp.degree(MODULI[M], x)
        self.r = int(self.r)
        self.zero, self.one, self.t = self.K.zero, self.K.one, self.K.unit
        self.powers = [self.t**j for j in range(self.r)]
    def rat(self, a: int, b: int=1):
        return self.K.convert(sp.Rational(a,b))
    def coeffs(self, a):
        out = [Fraction(int(c.numerator),int(c.denominator)) for c in a.rep][::-1]
        return out + [Fraction(0)]*(self.r-len(out))
    def mulmat(self, a):
        cols = [self.coeffs(a*t) for t in self.powers]
        return [[cols[j][i] for j in range(self.r)] for i in range(self.r)]
    def det(self, A):
        n=len(A)
        if not n: return self.one
        a=[row[:] for row in A]; det=self.one
        for j in range(n):
            k=next((k for k in range(j,n) if a[k][j]),None)
            if k is None:return self.zero
            if k!=j:a[k],a[j]=a[j],a[k];det=-det
            p=a[j][j];det*=p
            for i in range(j+1,n):
                if not a[i][j]:continue
                c=a[i][j]/p
                for k in range(j+1,n): a[i][k]-=c*a[j][k]
                a[i][j]=self.zero
        return det
    def denominator_data(self, a):
        if not a: raise ValueError('denominator audit requires nonzero element')
        D=lcm(*(c.denominator for c in self.coeffs(a)))
        mat=self.mulmat(a*self.rat(D))
        assert all(c.denominator==1 for row in mat for c in row)
        S=smith_normal_form(sp.Matrix([[int(c) for c in row] for row in mat]),domain=sp.ZZ)
        invariants=[abs(int(S[i,i])) for i in range(self.r)]
        den=math.prod(D//gcd(D,s) for s in invariants)
        return D,invariants,den

def valuation(a:int,p:int)->int:
    if a==0: raise ValueError('infinite valuation not used here')
    a=abs(a);v=0
    while a%p==0:a//=p;v+=1
    return v

def rank_mod(A:list[list[int]],p:int)->int:
    if not A:return 0
    a=[[z%p for z in row] for row in A];m=len(a);n=len(a[0]);k=0
    for j in range(n):
        i=next((i for i in range(k,m) if a[i][j]),None)
        if i is None:continue
        a[k],a[i]=a[i],a[k]
        inv=pow(a[k][j],-1,p)
        a[k]=[(z*inv)%p for z in a[k]]
        for i in range(k+1,m):
            c=a[i][j]
            if c:a[i]=[(a[i][t]-c*a[k][t])%p for t in range(n)]
        k+=1
        if k==m:break
    return k

def two_layers(A:list[list[int]],p:int)->tuple[int,int]:
    """Counts Smith exponents equal to 0, and at most 1, over Z_p.
    The input is an integral matrix modulo p^2. This does NOT simply take
    the rank of the original matrix divided by p.
    """
    modulus=p*p;a=[[z%modulus for z in row] for row in A]
    m=len(a);n=len(a[0]);k=0
    while k<min(m,n):
        pivot=next(((i,j) for i in range(k,m) for j in range(k,n) if a[i][j]%p),None)
        if pivot is None:break
        i,j=pivot;a[k],a[i]=a[i],a[k]
        if j!=k:
            for row in a:row[k],row[j]=row[j],row[k]
        inv=pow(a[k][k],-1,modulus)
        a[k]=[(z*inv)%modulus for z in a[k]]
        for i in range(k+1,m):
            c=a[i][k]
            if c:a[i]=[(a[i][j]-c*a[k][j])%modulus for j in range(n)]
        k+=1
    residual=[row[k:] for row in a[k:]]
    assert all(z%p==0 for row in residual for z in row)
    lifted=[[z//p for z in row] for row in residual]
    k1=k+rank_mod(lifted,p) if lifted and lifted[0] else k
    return k,k1

def scaled_regular_matrix(F:Field,A,p:int):
    """Regular representation of p^2*A modulo p^2, in the power integral basis."""
    m=len(A);n=len(A[0]);r=F.r;mod=p*p
    out=[[0]*(n*r) for _ in range(m*r)]
    for i,row in enumerate(A):
        for j,a in enumerate(row):
            for u,rr in enumerate(F.mulmat(a)):
                for v,z in enumerate(rr):
                    z*=mod
                    assert z.denominator%p!=0, (F.M,p,z)
                    out[r*i+u][r*j+v]=(z.numerator*pow(z.denominator,-1,mod))%mod
    return out

def construction(F:Field,B:int,q:tuple[int,...],filtered:bool=True):
    M=F.M;h=M//2;r=F.r;n0=1
    units=[a for a in range(1,h) if gcd(a,M)==1]
    assert len(q)==len(units)==r
    uu=[F.zero,F.one]
    for k in range(2,M+1):uu.append(F.t*uu[-1]-uu[-2])
    assert uu[M]==F.zero
    U=[sum((F.rat(c)*uu[(a*k)%M] for a,c in zip(units,q)),F.zero) for k in range(M)]
    kernel=sp.Poly((x*x*(1-x)**2*(1-2*x)**2)**B,x) if filtered else sp.Poly(1,x)
    cf=[int(kernel.nth(j)) for j in range(kernel.degree()+1)]
    rows=B+r-1;nmax=n0+(rows-1)+(B-1)+len(cf)-1;T=h*nmax-1
    R=[sum((U[v]*F.rat(1,(h*n+v)**2) for v in range(1,h)),F.zero) for n in range(nmax+1)]
    vv=[F.zero]
    for n in range(nmax):vv.append(R[n]-vv[-1])
    fn=[sum((F.rat(c)*vv[n+j] for j,c in enumerate(cf) if c),F.zero) for n in range(nmax-len(cf)+2)]
    gn=[sum((F.rat(c)*R[n+j] for j,c in enumerate(cf) if c),F.zero) for n in range(nmax-len(cf)+2)]
    full=[[fn[n0+i+j] for j in range(B)] for i in range(rows)]
    for J in itertools.combinations(range(rows),B):
        H=[full[i] for i in J];gamma=F.det(H)
        if gamma:break
    else:raise ArithmeticError('no nonzero minor: not automatically impossible outside relation hypothesis')
    bordered=[[fn[n0+i]]+[gn[n0+i+j-1] for j in range(1,B)] for i in J]
    assert F.det(bordered)==gamma
    return H,bordered,gamma,J,T,cf

def log_upper(M,B,q,J,filtered=True):
    r=len(q);C=M*sum(abs(c) for c in q);e=sum(J)-B*(B-1)//2
    S=-B*math.log(108) if filtered else 0.0
    atom=B*math.log(36) if filtered else 0.0
    A=B*math.log(B)-math.lgamma(B+1)+e*math.log(B)-(B-1)**2*math.log(4)+B*(math.log(C)+S)
    D=(B-1)*math.log(B-1)-math.lgamma(B)+e*math.log(B)+(B-1-(B-2)**2)*math.log(4)+(B-1)*(math.log(C)+S)+math.log(C)+atom
    Cb=max(A,D)+math.log1p(math.exp(-abs(A-D)))
    return A+(r-1)*Cb, r*Cb

def primitive_border(F:Field,A,gamma):
    B=len(A)
    cs=[]
    for i in range(B):
        mat=[row[1:] for j,row in enumerate(A) if i!=j]
        cs.append(F.rat((-1)**i)*F.det(mat))
    assert sum((cs[i]*A[i][0] for i in range(B)),F.zero)==gamma
    L=lcm(*(z.denominator for c in cs for z in F.coeffs(c)))
    integers=[int(z*L) for c in cs for z in F.coeffs(c)]
    g=reduce(gcd,integers,0)
    if not g:raise ArithmeticError('cofactor vector is zero')
    scale=Fraction(L,abs(g));ell=[F.rat(scale.numerator,scale.denominator)*c for c in cs]
    assert all(z.denominator==1 for c in ell for z in F.coeffs(c))
    for j in range(1,B):assert sum((ell[i]*A[i][j] for i in range(B)),F.zero)==F.zero
    delta=F.rat(scale.numerator,scale.denominator)*gamma
    _,_,den=F.denominator_data(delta)
    maxbits=max(abs(int(z)).bit_length() for c in ell for z in F.coeffs(c))
    return scale,den,maxbits

def run_case(M,B,q,filtered=True):
    start=time.monotonic();F=Field(M);r=F.r
    H,bordered,gamma,J,T,cf=construction(F,B,q,filtered)
    D,invariants,den=F.denominator_data(gamma)
    norm_matrix=sp.Matrix([[sp.Rational(z.numerator,z.denominator) for z in row] for row in F.mulmat(gamma)])
    norm=norm_matrix.det()
    integral_norm=den*abs(norm)
    assert integral_norm > 0 and integral_norm.q == 1
    rawD=lcm(*range(1,T+1))**2
    assert (gamma*F.rat(rawD**B)).rep
    assert all(z.denominator==1 for z in F.coeffs(gamma*F.rat(rawD**B)))
    prime_rows=[];budget=0.;small=0.;actual_small=0.;checks=0
    for p in list(sp.primerange(2,T+1)):
        p=int(p)
        actual=sum(max(0,valuation(D,p)-valuation(s,p)) for s in invariants)
        if p*p<=T or M%p==0:
            bound=2*r*B*valuation(lcm(*range(1,T+1)),p)
            small+=bound*math.log(p);actual_small+=actual*math.log(p)
            assert actual<=bound
            continue
        A=scaled_regular_matrix(F,H,p)
        k0,k1=two_layers(A,p);bound=k0+k1
        kb0,kb1=two_layers(scaled_regular_matrix(F,bordered,p),p)
        assert (k0,k1)==(kb0,kb1), 'unimodular column operation changed local Smith layers'
        assert actual<=bound, (M,B,q,p,actual,bound)
        checks+=1;budget+=bound*math.log(p)
        prime_rows.append(dict(M=M,B=B,q=str(q),filtered=filtered,p=p,rho0=k0,rho1=k1,valuation_actual=actual,bound=bound))
    logden=math.log(den);upper,uncond=log_upper(M,B,q,J,filtered)
    scale,newden,maxbits=primitive_border(F,bordered,gamma)
    assert rawD**r%newden==0, 'primitive-border scalar denominator exceeds one-column bound'
    logscale=math.log(scale.numerator)-math.log(scale.denominator)
    summary=dict(M=M,B=B,q=str(q),filtered=filtered,r=r,T=T,rows=str(J),
       log_den=logden,log_den_per_B2=logden/B**2,
       two_layer_large_bound=budget,small_prime_bound=small,
       actual_small_prime_log=actual_small,
       complete_rank_bound=budget+small,log_net_upper=logden+upper,
       unconditional_net_upper=logden+uncond,
       primitive_log_den=math.log(newden),primitive_cofactor_max_bits=maxbits,
       single_column_log_bound=r*math.log(rawD),primitive_small_prime_bound=small/B,
       primitive_log_scale=logscale,
       primitive_log_net_upper=math.log(newden)+upper+r*logscale,
       large_prime_checks=checks,seconds=time.monotonic()-start)
    return summary,prime_rows

def self_test_layers():
    import random
    rng=random.Random(20260930);count=0
    for p in (2,3,5,7,11):
        for n in range(1,6):
            for _ in range(3):
                A=[[rng.randrange(p*p) for _ in range(n)] for _ in range(n)]
                S=smith_normal_form(sp.Matrix(A),domain=sp.ZZ)
                vals=[valuation(int(S[i,i]),p) if S[i,i] else 100 for i in range(n)]
                assert two_layers(A,p)==(sum(v==0 for v in vals),sum(v<=1 for v in vals))
                count+=1
    return count

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--out',default=str(Path(__file__).parent/'results'))
    ap.add_argument('--max-b',type=int,default=4);ap.add_argument('--moduli',type=int,nargs='+',default=[8,10,12,16,30]);args=ap.parse_args()
    out=Path(args.out);out.mkdir(parents=True,exist_ok=True)
    tests=self_test_layers();summaries=[];prime_rows=[]
    for M in args.moduli:
        r=int(sp.degree(MODULI[M],x));directions=[tuple([1]+[0]*(r-1)),tuple((-1)**i for i in range(r))]
        for B in range(2,args.max_b+1):
            for q in directions:
                for filtered in (False,True):
                    summary,pr=run_case(M,B,q,filtered);summaries.append(summary);prime_rows+=pr
                    print(json.dumps(summary),flush=True)
                    (out/'summary.json').write_text(json.dumps(summaries,indent=2),encoding='utf-8')
    for name,rows in [('summary.csv',summaries),('prime_layers.csv',prime_rows)]:
        with (out/name).open('w',newline='',encoding='utf-8') as f:
            w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    (out/'environment.json').write_text(json.dumps(dict(python=platform.python_version(),sympy=sp.__version__,platform=platform.platform(),smith_unit_tests=tests,cases=len(summaries),large_prime_checks=len(prime_rows),all_passed=True),indent=2),encoding='utf-8')
if __name__=='__main__':main()
