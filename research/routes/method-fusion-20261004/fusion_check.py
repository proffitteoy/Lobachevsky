#!/usr/bin/env python3
"""Exact N=12 Rodrigues/Apéry fusion experiment.

Reconstructed from the finite formulas in proffitteoy/Lobachevsky,
observed main 8a5ce1e77e1e89be3294218b4beb0b13a015d78c (2026-10-04).
No repository code or remote data is required at runtime.

All constructed elements and error bounds are exact rational pairs in
Q(sqrt(3)). Floating logarithms are for reporting only. A conditional
norm bound < 1 would exclude the tested q, not prove all q independent.
"""
from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction as F
from math import comb, factorial, gcd, lcm, log
import json
from pathlib import Path

@dataclass(frozen=True)
class Quad:
    a: F = F(0)
    b: F = F(0)
    def __add__(self, other: Quad) -> Quad:
        return Quad(self.a+other.a,self.b+other.b)
    def __sub__(self, other: Quad) -> Quad:
        return Quad(self.a-other.a,self.b-other.b)
    def scale(self, t: F | int) -> Quad:
        return Quad(self.a*t,self.b*t)
    def data(self) -> dict:
        return {"rational":str(self.a),"sqrt3":str(self.b)}
    def integral_numerator(self) -> tuple[int,int,int]:
        D=lcm(self.a.denominator,self.b.denominator)
        return int(self.a*D),int(self.b*D),D
    def denominator_norm(self) -> int:
        """Exact index of {z in Z[sqrt3]: z*self is integral}."""
        A,B,D=self.integral_numerator()
        if A==B==0:return 1
        s1=gcd(abs(A),abs(B));s2=abs(A*A-3*B*B)//s1
        return (D//gcd(D,s1))*(D//gcd(D,s2))
    def norm(self)->F:return self.a*self.a-3*self.b*self.b

U12=[Quad(F(a),F(b)) for a,b in
     [(0,0),(1,0),(0,1),(2,0),(0,1),(1,0),(0,0),(-1,0),(0,-1),(-2,0),(0,-1),(-1,0)]]

def rod(m:int,q:tuple[int,int])->Quad:
    if m<1:raise ValueError('m must be positive')
    weights=[comb(3*m,j)*comb(4*m+j,3*m) for j in range(3*m+1)]
    acc=Quad();parts={};indices={6*(m+j)+2 for j in range(3*m+1)}
    for k in range(1,24*m+3):
        u=U12[k%12].scale(q[0])+U12[(5*k)%12].scale(q[1])
        acc=acc+u.scale(F(1,k*k))
        if k in indices:parts[k]=acc
    ans=Quad()
    for j,w in enumerate(weights):ans=ans+parts[6*(m+j)+2].scale(w)
    return ans.scale(F(1,sum(weights)))

def rod_delta(m:int)->F:
    n=3*m;h=6;r=2;A=sum(comb(n,j)*comb(4*m+j,n)for j in range(n+1))
    total=F(0)
    for k in range(r+1,r+h+1):
        if k%h==0:continue
        s=F(k,h);p=F(1);dp=F(0);Sn=F(1,2**n);Tn=F(0)
        for j in range(1,n+1):
            dp=((j-s)*dp-p)/j;p=p*(j-s)/j
            wt=F(2**j,2**n);Sn+=wt*abs(p);Tn+=wt*abs(dp)
        beta=F(factorial(n));H=F(0)
        for j in range(n+1):beta/=m+s+j;H+=1/(m+s+j)
        total+=beta*(Sn*H+Tn)
    return F(12,4*h*h*A)*total

def apery_sequences(A:int,B:int,ell:int,N:int)->tuple[list[int],list[F]]:
    u=[1,ell];v=[F(0),F(1)]
    for n in range(1,N):
        den=(n+1)**2;num=(A*n*(n+1)+ell)*u[n]-B*n*n*u[n-1]
        assert num%den==0
        u.append(num//den)
        v.append(((A*n*(n+1)+ell)*v[n]-B*n*n*v[n-1])/den)
    return u,v

def apery_error(u:list[int],v:list[F],n:int,A:int,B:int,ell:int,R:int)->F:
    """Bounds limit(v_j/u_j)-v_n/u_n by a geometric Casoratian tail.
    Ratio induction: u_(k+1)/u_k >= R for k>=n.
    The quadratic displayed below is increasing and nonnegative there.
    """
    assert n+1<len(u)
    assert F(u[n+1],u[n])>=R and R*R>B
    qa=F(A)-F(B,R)-R;qb=A-2*R;qc=ell-R
    assert qa>0 and 2*qa*n+qb>=0 and qa*n*n+qb*n+qc>=0
    for k in range(n,min(len(u)-1,n+5)):
        assert v[k+1]*u[k]-v[k]*u[k+1]==F(B**k,(k+1)**2)
    t=F(B**n,(n+1)**2*u[n]*u[n+1])
    return t/(1-F(B,R*R))

def apery(m:int,q:tuple[int,int])->tuple[Quad,F]:
    nc,ne=4*m,12*m
    uc,vc=apery_sequences(10,9,3,nc+2)
    ue,ve=apery_sequences(12,32,4,ne+2)
    ec=apery_error(uc,vc,nc,10,9,3,6)
    ee=apery_error(ue,ve,ne,12,32,4,7)
    ca=F(8,3)*(q[0]+q[1]);cb=F(3,4)*(q[0]-q[1])
    b=Quad(ca*ve[ne]/ue[ne],cb*vc[nc]/uc[nc])
    # sqrt(3)<7/4 is exact; applies to both real embeddings.
    err=abs(ca)*ee+F(7,4)*abs(cb)*ec
    return b,err

def lnf(x:F | int)->float:
    x=F(x)
    if x<=0:raise ValueError('log needs positive argument')
    return log(x.numerator)-log(x.denominator)

def candidate(b:Quad,err:F,q:tuple[int,int])->dict:
    den=b.denominator_norm();Q=sum(abs(t)for t in q)
    # Same normalized period in both embeddings; |xi_sigma| <= 6Q.
    cert=den*err*(6*Q+err)
    assert den*abs(b.norm())>=1 if b!=Quad() else True
    return {"b":b.data(),"denominator_norm":str(den),"error_bound":str(err),
            "log_denominator":lnf(den),"log_error":lnf(err),
            "conditional_certificate":str(cert),"log_conditional_certificate":lnf(cert),
            "nonzero":b!=Quad(),"excludes_tested_relation":b!=Quad() and cert<1}

def run(mmax:int=6,tmax:int=64)->dict:
    rows=[]
    for q in [(1,-2),(1,-1),(2,-3)]:
        for m in range(1,mmax+1):
            br=rod(m,q);er=sum(abs(x)for x in q)*rod_delta(m)
            ba,ea=apery(m,q)
            assert br!=ba
            cr=candidate(br,er,q);ca=candidate(ba,ea,q)
            best=None;genuine=None
            for t in range(-tmax,tmax+1):
                z=br.scale(t)+ba.scale(1-t)
                e=abs(t)*er+abs(1-t)*ea
                c=candidate(z,e,q);c['t']=t
                if best is None or F(c['conditional_certificate'])<F(best['conditional_certificate']):best=c
                if t not in (0,1) and (genuine is None or F(c['conditional_certificate'])<F(genuine['conditional_certificate'])):genuine=c
            rows.append({'q':q,'m':m,'n_C':4*m,'n_E':12*m,
                         'rodrigues':cr,'apery':ca,'best_with_endpoints':best,'best_genuine_fusion':genuine})
            print(q,m,'R',round(cr['log_conditional_certificate'],4),'A',round(ca['log_conditional_certificate'],4),
                  'mix',genuine['t'],round(genuine['log_conditional_certificate'],4),flush=True)
    return {'repository_sha':'8a5ce1e77e1e89be3294218b4beb0b13a015d78c',
            'status':'bounded_exact_experiment_not_an_infinite_order_theorem',
            'embedding_field':'Q(sqrt(3)), ring Z[sqrt(3)]',
            'q_directions_are_not_assumed_to_be_actual_relations':True,
            'coefficient_range':[-tmax,tmax],'rows':rows}

if __name__=='__main__':
    out=run();Path(__file__).with_name('fusion_results.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
