#!/usr/bin/env python3
"""Pascal invariance, integral sign regularizers, Plucker tests, Borchardt audit."""
from core import *
from pathlib import Path
from itertools import combinations, product, permutations
import argparse, json, time, platform

def primitive_cauchy(h,n,n0,vs):
    X=[h*i for i in range(n)]; Y=[h*(n0+j)+vs[j] for j in range(n)]
    H=sp.Matrix([[sp.Rational(1,(a+b)**2) for b in Y] for a in X])
    C=[[F(1,a+b) for b in Y] for a in X]
    per=sum((prod(C[i][pp[i]] for i in range(n)) for pp in permutations(range(n))),F(0))
    vand=prod(X[j]-X[i] for i in range(n) for j in range(i+1,n))*prod(Y[j]-Y[i] for i in range(n) for j in range(i+1,n))
    rhs=F(vand,prod(a+b for a in X for b in Y))*per
    assert frac(H.det())==rhs
    return rhs

def run(maxB):
    rows=[]; plucker=[]; primitives=[]; regularizers=[]; ident_count=0
    for M in [8,10,12]:
        C=Field(M)
        for q in [(1,0),(1,-1),(1,-2)]:
            Z,zd=C.regularizer(q)
            regularizers.append(dict(M=M,q=q,Z=list(map(C.serial,Z)),**zd))
            R,vs=C.sequences(q,8*maxB+len(Z)+8)
            for B in range(2,maxB+1):
                for mode in ['base','cubic','regularized_cubic']:
                    m=0 if mode=='base' else B
                    z=Z if mode=='regularized_cubic' else [C.o]
                    Fcs=poly_mul(z,poly_pow(C.p0,m,C.o,C.z),C.z)
                    vals=[filt(Fcs,vs,1+i,C.z) for i in range(2*B+C.r-2)]
                    H=[[vals[i+j] for j in range(B)] for i in range(B)]
                    det=C.det(H); assert det!=C.z
                    P=pascal(C,B); T=C.mm(C.mm(P,H),C.trans(P))
                    assert C.det(T)==det
                    for i in range(B):
                        for j in range(B):
                            if i+j==0: assert T[i][j]==vals[0]
                            else:
                                cs=poly_mul(Fcs,[C.rat(comb(i+j-1,k)) for k in range(i+j)],C.z)
                                assert T[i][j]==filt(cs,R,1,C.z)
                            ident_count+=1
                    a=C.det([row[1:] for row in T[1:]])
                    T0=[row[:] for row in T]; T0[0][0]=C.z
                    assert det==T[0][0]*a+C.det(T0)
                    dd=C.denominator(det)
                    old=rowcol_scale(C,H); new=rowcol_scale(C,T)
                    mass=F(M*sum(map(abs,q))); zb=C.polybound(z)
                    aid,other=atomic_bounds(B,mass,zb,m)
                    net=F(int(dd['ideal_denominator_norm']))*aid*other**(C.r-1)
                    top=C.h*(1+2*B-2+len(Fcs)-1)-1
                    remaining=int(dd['ideal_denominator_norm']); prime_data=[]
                    for p in sp.primerange(2,top+1):
                        e=0
                        while remaining%p==0: remaining//=p; e+=1
                        if e: prime_data.append([int(p),e])
                    assert remaining==1
                    rows.append(dict(M=M,q=q,B=B,mode=mode,m=m,regularizer_degree=len(z)-1,
                                     **dd,arch_identity=fs(aid),arch_other=fs(other),log_net=lf(net),passes=net<1,
                                     original_rowcol=old,pascal_rowcol=new,prime_denominator_exponents=prime_data,
                                     exact_same_determinant=True,exact_same_denominator=True))
                    if q==(1,-2) and B<=4 and mode in ['base','cubic']:
                        minors=[]; mids=[]; maxa=F(0); maxo=F(0)
                        for J in combinations(range(B+1),B):
                            d=C.det([[vals[i+j] for j in range(B)] for i in J])
                            if d==C.z: continue
                            dat=C.denominator(d); E=sum(J)-B*(B-1)//2
                            aa,oo=atomic_bounds(B,mass,F(1),m,E)
                            nn=int(dat['ideal_denominator_norm'])*aa*oo**(C.r-1)
                            mids.append(dict(rows=J,ideal_norm=dat['ideal_denominator_norm'],log_net=lf(nn)))
                            maxa=max(maxa,aa); maxo=max(maxo,oo); minors.append(d)
                        gram=sum((d*d for d in minors),C.z); gd=C.denominator(gram); cnt=len(minors)
                        gn=int(gd['ideal_denominator_norm'])*(cnt*maxa**2)*(cnt*maxo**2)**(C.r-1)
                        plucker.append(dict(M=M,q=q,B=B,mode=mode,minors=mids,
                            best_minor_log_net=min(v['log_net'] for v in mids),principal_log_net=lf(net),
                            sum_of_squares=gd,gram_log_net=lf(gn),gram_passes=gn<1))
            print('finished Pascal',M,q,flush=True)
        q=(1,-2); R,_=C.sequences(q,10)
        for n in [2,3]:
            hmat=[[R[1+i+j] for j in range(n)] for i in range(n)]
            acc=C.z; count=0
            for residues in product(range(1,C.h),repeat=n):
                rhs=primitive_cauchy(C.h,n,1,residues)
                coefficient=prod((C.U(q,v) for v in residues),start=C.o)
                acc+=coefficient*C.rat(rhs); count+=1
            assert acc==C.det(hmat)
            primitives.append(dict(M=M,n=n,primitive_terms=count,mixed_identity=True))
    D=sp.Matrix([[sum(sp.Rational(1,4*(i+j)+v) for v in [1,2]) for j in range(2)] for i in range(2)])
    S=sp.Matrix([[sum(sp.Rational(1,(4*(i+j)+v)**2) for v in [1,2]) for j in range(2)] for i in range(2)])
    naive=D.det()*(D[0,0]*D[1,1]+D[0,1]*D[1,0]); assert S.det()!=naive
    return dict(baseline='f69af396ea53c66467f48f1902ad3dbff0cf91de',max_B=maxB,
        exact_parameter_cases=len(rows),entry_identity_checks=ident_count,passed=sum(r['passes'] for r in rows),
        rows=rows,regularizers=regularizers,plucker=plucker,borchardt=primitives,
        invalid_mixed_borchardt=dict(actual=str(S.det()),naive=str(naive),difference=str(S.det()-naive)),
        limitations='Finite arithmetic checks do not prove any infinite-order denominator estimate.')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--max-B',type=int,default=5);p.add_argument('--out',type=Path,default=Path(__file__).with_name('pascal_results.json'));a=p.parse_args()
    t=time.monotonic();d=run(a.max_B);d['seconds']=time.monotonic()-t;d['python']=platform.python_version()
    a.out.write_text(json.dumps(d,indent=2),encoding='utf8')
    print('DONE',d['exact_parameter_cases'],'pass',d['passed'],'seconds',d['seconds'],flush=True)
