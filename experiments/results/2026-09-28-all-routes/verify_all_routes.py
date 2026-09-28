#!/usr/bin/env python3
"""Exact finite tests of three trial constructions for Milnor B.
Arithmetic certificates use QQ and real cyclotomic fields, not floating point.
Finite tests are not all-order proofs. No network access or repository writes.
"""
from __future__ import annotations
import argparse, json, math, sys, time
from fractions import Fraction as F
from pathlib import Path
import sympy as sp
from sympy.polys.domains import QQ, ZZ
from sympy.matrices.normalforms import smith_normal_form
sys.set_int_max_str_digits(0)
X=sp.Symbol('X')
def lcm_all(xs):
    r=1
    for x in xs:r=math.lcm(r,int(x))
    return r
def frac(x):
    if isinstance(x,F):return x
    if hasattr(x,'numerator'):return F(int(x.numerator),int(x.denominator))
    return F(int(sp.numer(x)),int(sp.denom(x)))
def fstr(x):
    x=frac(x)
    return str(x.numerator) if x.denominator==1 else f'{x.numerator}/{x.denominator}'
def logf(x):
    x=frac(x)
    return math.log(abs(x.numerator))-math.log(x.denominator)
class RealCyclotomic:
    def __init__(self,M):
        assert M>=4 and M%2==0
        self.M=M;self.h=M//2
        self.I=[a for a in range(1,self.h) if math.gcd(a,M)==1]
        self.r=len(self.I)
        ph=sp.Poly(sp.cyclotomic_poly(M,X),X)
        Cs=[sp.Integer(2),X]
        for j in range(2,self.r+1):Cs.append(sp.expand(X*Cs[-1]-Cs[-2]))
        psi=ph.nth(self.r)+sum(ph.nth(self.r+j)*Cs[j] for j in range(1,self.r+1))
        self.psi=sp.Poly(psi,X);self.K=QQ.alg_field_from_poly(self.psi)
        self.t=self.K.unit;self.zero=self.K.zero;self.one=self.K.one
        us=[self.zero,self.one]
        for k in range(2,M+1):us.append(self.t*us[-1]-us[-2])
        assert us[M]==self.zero
        self.us=us[:M]
        for a in self.I:
            for k in range(M):assert self.u(a*(k+self.h)) == -self.u(a*k)
        self.pows=[self.one]
        for j in range(1,self.r):self.pows.append(self.pows[-1]*self.t)
    def u(self,k):return self.us[k%self.M]
    def rat(self,x):
        x=frac(x);return self.K.convert(QQ(x.numerator,x.denominator))
    def U(self,q,k):return sum((self.rat(c)*self.u(a*k) for a,c in zip(self.I,q)),self.zero)
    def coeffs(self,b):
        cs=[frac(v) for v in reversed(b.to_list())]
        return cs+[F(0)]*(self.r-len(cs))
    def determinant(self,mat):
        a=[list(row) for row in mat];n=len(a);ans=self.one
        for j in range(n):
            k=next((k for k in range(j,n) if a[k][j]!=self.zero),None)
            if k is None:return self.zero
            if k!=j:a[j],a[k]=a[k],a[j];ans=-ans
            piv=a[j][j];ans=ans*piv
            for i in range(j+1,n):
                if a[i][j]==self.zero:continue
                t=a[i][j]/piv
                for k in range(j+1,n):a[i][k]=a[i][k]-t*a[j][k]
                a[i][j]=self.zero
        return ans
    def denominator_data(self,b):
        assert b!=self.zero
        cs=self.coeffs(b);D=lcm_all(v.denominator for v in cs)
        beta=b*self.rat(D)
        cols=[self.coeffs(beta*tj) for tj in self.pows]
        assert all(v.denominator==1 for col in cols for v in col)
        A=sp.Matrix(self.r,self.r,lambda i,j:int(cols[j][i]))
        S=smith_normal_form(A,domain=ZZ)
        gs=[math.gcd(D,abs(int(S[i,i]))) for i in range(self.r)]
        common=math.prod(gs);Nd=D**self.r//common
        norm=F(int(A.det()),D**self.r);integer=frac(Nd*abs(norm))
        assert integer.denominator==1 and integer>=1
        return dict(scalar_denominator=str(D),denominator_ideal_norm=str(Nd),
            ideal_gcd_norm=str(common),norm=fstr(norm),integral_norm_product=str(integer.numerator),
            log_denominator_ideal_norm=math.log(Nd))
    def directions(self):
        a=[0]*self.r;a[0]=1;out=[tuple(a)]
        if self.r>1:
            b=a[:];b[1]=-1;out.append(tuple(b));out.append(tuple([1]*self.r))
        return out
def certificate(C,b,E,Q):
    if b==C.zero:return dict(nonzero=False,pass_under_hypothesis=False)
    dat=C.denominator_data(b)
    eta=int(dat['denominator_ideal_norm'])*E*(C.M*Q+E)**(C.r-1)
    return dict(nonzero=True,error_bound=fstr(E),log_net_bound=logf(eta),
                pass_under_hypothesis=bool(eta<1),**dat)
def run_beta(Ms):
    out=[]
    for M in Ms:
        C=RealCyclotomic(M)
        for q in C.directions():
            Q=sum(map(abs,q));maxn=24;maxcut=2*maxn+C.r
            R=[sum((C.U(q,a)*C.rat(F(1,(a+C.h*j)**2)) for a in range(1,C.h)),C.zero) for j in range(maxcut)]
            S=[C.zero]
            for j in range(maxcut):S.append(S[-1]+C.rat((-1)**j)*R[j])
            for n in [1,2,4,8,12,16,24]:
                for ell in range(C.r):
                    b=sum((C.rat(math.comb(n,j))*S[n+ell+j] for j in range(n+1)),C.zero)/C.rat(2**n)
                    E=F(M*Q,8**n)
                    out.append(dict(route='beta_derivative_filter',M=M,r=C.r,q=q,n=n,ell=ell,**certificate(C,b,E,Q)))
        print('beta',M,'rows',len(out),flush=True)
    return out
def weighted_hankel(Ms):
    out=[]
    for M in Ms:
        C=RealCyclotomic(M);Bs=[2,3,4,6,8] if M!=30 else [2,3,4]
        for q in C.directions():
            Q=sum(map(abs,q));V=[C.zero]
            for n in range(2*max(Bs)+C.r+3):
                R=sum((C.U(q,a)*C.rat(F(1,(a+C.h*n)**2)) for a in range(1,C.h)),C.zero)
                V.append(R-V[-1])
            W=[v/C.rat(n+1) for n,v in enumerate(V)]
            for B in Bs:
                I=list(range(B));b=C.determinant([[W[1+i+j] for j in range(B)] for i in I])
                if b==C.zero:
                    from itertools import combinations
                    for It in combinations(range(B+C.r-1),B):
                        trial=C.determinant([[W[1+i+j] for j in range(B)] for i in It])
                        if trial!=C.zero:I=list(It);b=trial;break
                assert b!=C.zero,('finite algebraic matrix rank failed',M,q,B)
                dd=C.denominator_data(b);E=sum(I)-B*(B-1)//2
                base=F(B**B,math.factorial(B))*B**E
                arch_id=base*F(1,4**((B-1)**2))*(M*Q)**B
                arch_other=base*F(4**(B-1),2**(B*(B-1)))*(2*M*Q)**B
                eta=int(dd['denominator_ideal_norm'])*arch_id*arch_other**(C.r-1)
                out.append(dict(route='weighted_combined_tail_hankel',M=M,r=C.r,q=q,B=B,rows=I,n0=1,alpha=1,
                    arch_id=fstr(arch_id),arch_other=fstr(arch_other),log_net_bound=logf(eta),
                    pass_under_hypothesis=bool(eta<1),**dd))
        print('hankel',M,'rows',len(out),flush=True)
    return out
def bernstein_bound(cs,depth=5):
    N=len(cs)-1
    bs=[sum((cs[i]*F(math.comb(k,i),math.comb(N,i)) for i in range(k+1)),F(0)) for k in range(N+1)]
    chunks=[bs]
    for _ in range(depth):
        nxt=[]
        for b in chunks:
            tri=[b]
            for j in range(N):tri.append([(tri[-1][i]+tri[-1][i+1])/2 for i in range(len(tri[-1])-1)])
            left=[tri[j][0] for j in range(N+1)];right=[tri[N-j][j] for j in range(N+1)]
            nxt.extend([left,right])
        chunks=nxt
    return min(F(1),max(abs(v) for b in chunks for v in b))
def multipoint_data(h,n):
    d=h-1;N=d*n
    indices=sorted([(a,k) for k in range(n) for a in range(1,h)],key=lambda ak:ak[0]+h*ak[1])
    A=sp.Matrix([[sp.Rational(1,(a+h*(k+j))**2) for j in range(N)] for a,k in indices])
    rhs=sp.Matrix([-sp.Rational(1,(a+h*(k+N))**2) for a,k in indices])
    sol=A.inv(method='DM')*rhs
    cs=[frac(c) for c in sol]+[F(1)]
    for a,k in indices:assert sum((cs[j]*F(1,(a+h*(k+j))**2) for j in range(N+1)),F(0))==0
    pminus=sum((c*((-1)**j) for j,c in enumerate(cs)),F(0));assert pminus!=0
    assert all(cs[j]*((-1)**(N-j))>0 for j in range(N+1))
    top=[-c for c in cs];top[0]+=pminus;div=[F(0)]*N
    for j in range(N,0,-1):div[j-1]=top[j];top[j-1]-=div[j-1]
    assert top[0]==0
    bs=[sum((div[j]*F(1,(a+h*j)**2) for j in range(N)),F(0))/pminus for a in range(1,h)]
    sup=bernstein_bound(cs,depth=5);common=F(7,4)*F(3,17)**n*sup/abs(pminus)
    return dict(N=N,cs=cs,bs=bs,sup=sup,pminus=pminus,common=common,moment_matrix_det=fstr(frac(A.det())))
def run_pade(Ms):
    out=[];construct=[]
    for M in Ms:
        C=RealCyclotomic(M);ns=[1,2,3] if M<=12 else ([1,2] if M==16 else [1])
        for n in ns:
            dat=multipoint_data(C.h,n)
            construct.append(dict(M=M,n=n,degree=dat['N'],p_coefficients=[fstr(c) for c in dat['cs']],
                bernstein_sup_bound=fstr(dat['sup']),p_minus_one=fstr(dat['pminus']),
                rational_approximants=[fstr(b) for b in dat['bs']],moment_matrix_det=dat['moment_matrix_det']))
            for q in C.directions():
                Q=sum(map(abs,q));b=sum((C.U(q,a)*C.rat(ba) for a,ba in enumerate(dat['bs'],1)),C.zero)
                E=C.h*Q*dat['common']*sum((F(1,a*a) for a in range(1,C.h)),F(0))
                out.append(dict(route='simultaneous_boundary_pade',M=M,r=C.r,q=q,n=n,degree=dat['N'],**certificate(C,b,E,Q)))
            print('pade',M,n,'degree',dat['N'],flush=True)
    return out,construct
def main():
    p=argparse.ArgumentParser();p.add_argument('--route',choices=['beta','hankel','pade','all'],default='all')
    p.add_argument('--M',type=int,nargs='+',default=[8,10,12,16,30]);p.add_argument('--out',type=Path,default=Path(__file__).parent)
    args=p.parse_args();args.out.mkdir(exist_ok=True,parents=True)
    for route in ['beta','hankel','pade']:
        if args.route not in ['all',route]:continue
        t=time.monotonic()
        if route=='beta':rows=run_beta(args.M)
        elif route=='hankel':rows=weighted_hankel(args.M)
        else:
            rows,con=run_pade(args.M);(args.out/'pade_constructions.json').write_text(json.dumps(con,indent=2),encoding='utf8')
        report=dict(route=route,arithmetic='exact QQ and real cyclotomic field; logarithms for display only',
            scope='Finite directions and orders; conditional majorants, not a proof of Milnor B.',
            tested_moduli=args.M,total=len(rows),passed=sum(bool(r['pass_under_hypothesis']) for r in rows),
            elapsed_seconds=time.monotonic()-t,rows=rows)
        (args.out/(route+'_results.json')).write_text(json.dumps(report,indent=2),encoding='utf8')
        print(route,'DONE',report['total'],report['passed'],report['elapsed_seconds'],flush=True)
if __name__=='__main__':main()
