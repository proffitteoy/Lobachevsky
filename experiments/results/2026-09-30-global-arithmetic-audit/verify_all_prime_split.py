"""Exact finite checks for REPORT_ZH.md; they do not prove an asymptotic budget.
Usage: python verify_all_prime_split.py --repo /path/to/Lobachevsky
Requires sympy and the frozen repository Field and local Smith implementation.
"""
import argparse, json, sys, hashlib
from pathlib import Path
from math import comb, gcd, isqrt, lcm, log
from fractions import Fraction
import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form


def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--repo',type=Path,default=(Path(__file__).resolve().parents[3] if (Path(__file__).resolve().parents[3]/'proof/MAIN.md').exists() else Path('/workspace/shared/Lobachevsky'))); ap.add_argument('--output',type=Path,default=Path(__file__).with_name('checks.json')); args=ap.parse_args()
    base=args.repo/'experiments/results'
    sys.path.insert(0,str(base/'2026-09-30-pascal-mellin'))
    from core import Field
    sys.path.insert(0,str(base/'2026-09-30-arithmetic-integration'))
    from algorithms import smith_profile
    def ideal_norm(C,D,V):
        mat=C.mulmat(V)
        assert all(x.q==1 for x in mat)
        return abs(int(hermite_normal_form((D*sp.eye(C.r)).row_join(mat)).det()))
    def denominator(C,x):
        D=lcm(*(v.denominator for v in C.cs(x)))
        return D**C.r//ideal_norm(C,D,x*C.rat(D))
    def vp(a,p):
        z=0
        while a%p==0 and a:
            a//=p;z+=1
        return z
    def residue(C,x,p):
        mod=p*p
        cs=[v.numerator*pow(v.denominator,-1,mod)%mod for v in C.cs(x)]
        return sum((C.rat(v)*t for v,t in zip(cs,C.pows)),C.z)
    rows=[]; assertions=0
    for M in [4,6,8,10,12,14,16,18,20,24,30,32]:
        C=Field(M)
        qs=[[1]+[0]*(C.r-1),[1 if i%2==0 else -2 for i in range(C.r)]]
        for q in qs:
            for m in range(1,6):
                T=4*C.h*m+C.r
                a=[comb(3*m,j)*comb(4*m+j,3*m) for j in range(3*m+1)]; A=sum(a)
                suffix=[0]*(3*m+2)
                for j in range(3*m,-1,-1):suffix[j]=suffix[j+1]+a[j]
                def J(k):return max(0,(k-C.r+C.h-1)//C.h-m)
                B=sum((C.U(q,k)*C.rat(Fraction(suffix[J(k)],k*k)) for k in range(1,T+1)),C.z)
                assert B!=C.z
                D=lcm(*(v.denominator for v in C.cs(B))); V=B*C.rat(D)
                g0=ideal_norm(C,D,V);g1=ideal_norm(C,A*D,V)
                CB=g1//g0; assert g1%g0==0 and A**C.r%CB==0
                dB=denominator(C,B);db=denominator(C,B/C.rat(A))
                assert db==dB*A**C.r//CB
                assertions+=4
                high=[]; small=1;big=1
                for p in sp.primerange(2,T+1):
                    ex=vp(dB,p)
                    if p<=isqrt(T) or M%p==0:
                        small*=int(p)**ex
                        assert ex<=2*C.r*int(log(T,p)+1e-12)
                        assertions+=1
                    else:
                        S=sum((C.U(q,v)*C.rat(Fraction(suffix[J(p*v)],v*v)) for v in range(1,T//p+1)),C.z)
                        profile=smith_profile(C.mulmat(residue(C,S,p)).tolist(),p,2)
                        e=sum(2-v for v in profile)
                        assert ex==e
                        high.append([int(p),e]);big*=int(p)**e;assertions+=1
                assert small*big==dB;assertions+=1
                rows.append(dict(M=M,q=q,m=m,A=str(A),normalizer_cancel_norm=str(CB),dB=str(dB),db=str(db),high=high,small=str(small),rate_H=log(db)/m,rate_normalizer=(C.r*log(A)-log(CB))/m))
    # Independent subgroup test: sigma_a(b)/sigma_a(c) = b/c.
    subgroup_checks=0
    for M in [8,10,12,16,18,20,24,30,32]:
        C=Field(M)
        def sigma(x,a):
            ta=C.u(a+1)-C.u(a-1)
            return sum((C.rat(v)*ta**i for i,v in enumerate(C.cs(x))),C.z)
        for q in ([1]*C.r,[1 if i%2==0 else -1 for i in range(C.r)]):
            c=next(C.U(q,k) for k in range(1,C.M) if C.U(q,k)!=C.z)
            H=[]
            for a in C.I:
                # Equality of all ratios is the intrinsic projective stabilizer.
                if all(sigma(C.U(q,k),a)*c==C.U(q,k)*sigma(c,a) for k in range(C.M)):
                    H.append(a)
            for a in H:
                for m in range(1,4):
                    weights=[comb(3*m,j)*comb(4*m+j,3*m) for j in range(3*m+1)]
                    b=sum((C.rat(w)*sum((C.U(q,k)/C.rat(k*k) for k in range(1,C.h*(m+j)+C.r+1)),C.z) for j,w in enumerate(weights)),C.z)/C.rat(sum(weights))
                    assert sigma(b/c,a)==b/c
                    subgroup_checks+=1
    sources={str(p.relative_to(args.repo)):hashlib.sha256(p.read_bytes()).hexdigest() for p in [base/'2026-09-30-pascal-mellin/core.py',base/'2026-09-30-arithmetic-integration/algorithms.py']}
    out=dict(status='finite exact checks only',python=sys.version,sympy=sp.__version__,configurations=len(rows),arithmetic_assertions=assertions,subgroup_checks=subgroup_checks,sources=sources,rows=rows)
    args.output.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({k:out[k] for k in ['configurations','arithmetic_assertions','subgroup_checks','sympy']},ensure_ascii=False))

if __name__=='__main__':main()
