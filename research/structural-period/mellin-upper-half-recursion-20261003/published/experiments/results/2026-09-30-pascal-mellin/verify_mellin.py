#!/usr/bin/env python3
"""A two-variable Mellin module with exact cancellation of weight-one periods.
All denominator/norm tests are exact; optional numerical checks are separate.
"""
from core import *
from pathlib import Path
import argparse,json,time,platform

def partials(C,q,T):
    S1=[C.z];S2=[C.z]
    for k in range(1,T+1):
        v=C.U(q,k);S1.append(S1[-1]+v/C.rat(k));S2.append(S2[-1]+v/C.rat(k*k))
    return S1,S2

def moment(C,S1,S2,a,b):
    """Return (coefficient of xi, algebraic constant); a/h == b/h mod 2."""
    assert a%C.h==0 and b%C.h==0 and (a-b)%C.M==0
    sign=(-1)**(a//C.h)
    if a==b: return C.rat(sign),-C.rat(sign)*S2[a]
    return C.z,C.rat(sign)*(S1[b]-S1[a])/C.rat(b-a)

def construct(C,q,n,m):
    Z,zd=C.regularizer(q)
    f=poly_mul(Z,poly_pow(C.p0,m,C.o,C.z),C.z)
    bound=2*C.M*n+C.h*(len(f)-1)
    S1,S2=partials(C,q,bound)
    data={};coeff={};count=0
    fm=sum((c*C.rat((-1)**l) for l,c in enumerate(f)),C.z)
    for A in range(2*n+1):
        for B in range(2*n+1):
            v=C.z;c=C.z
            for l,fl in enumerate(f):
                if fl==C.z:continue
                aa=C.M*A+C.h*l;bb=C.M*B+C.h*l
                cc,vv=moment(C,S1,S2,aa,bb)
                # Two weight-one coefficients cancel identically off the diagonal.
                if aa!=bb: assert (-1)**(aa//C.h)==(-1)**(bb//C.h)
                c+=fl*cc;v+=fl*vv;count+=1
            assert c==(fm if A==B else C.z)
            data[A,B]=v;coeff[A,B]=c
    inds=[(i,j) for i in range(n+1) for j in range(n+1)]
    H=[[data[i+k,j+l] for k,l in inds] for i,j in inds]
    D=sp.Matrix([[int(i+k==j+l) for k,l in inds] for i,j in inds])
    assert D.rank()==2*n+1
    # Factorisation through differences: D=E J E^t, proving the exact rank.
    diffs=list(range(-n,n+1))
    E=sp.Matrix([[int(i-j==d) for d in diffs] for i,j in inds])
    J=sp.Matrix([[int(a==-b) for b in diffs] for a in diffs])
    assert D==E*J*E.T and E.rank()==2*n+1
    return H,dict(Z=Z,F=f,regularizer=zd,period_coefficient=fm,index=inds,
                  max_denominator_index=bound,identity_checks=count,residue_rank=2*n+1)

def run(maxn):
    rows=[];checks=0
    for M in [8,10,12]:
        C=Field(M)
        for q in [(1,0),(1,-1),(1,-2)]:
            for n in range(1,maxn+1):
                for m in [0,n]:
                    H,aux=construct(C,q,n,m);checks+=aux['identity_checks']
                    b=C.det(H);dd=C.denominator(b)
                    row=dict(M=M,q=q,n=n,m=m,dimension=len(H),residue_rank=aux['residue_rank'],
                        regularizer=list(map(C.serial,aux['Z'])),period_coefficient=C.serial(aux['period_coefficient']),
                        denominator_cutoff=aux['max_denominator_index'],**dd)
                    if b==C.z:
                        row.update(zero_algebraic_determinant=True,passes=None)
                    else:
                        mass=F(M*sum(map(abs,q)));zb=C.polybound(aux['Z'])
                        aid,other,details=mellin_bounds(n,mass,zb,m)
                        net=int(dd['ideal_denominator_norm'])*aid*other**(C.r-1)
                        scale=rowcol_scale(C,H)
                        T=hyperbola_basis(C,n)
                        Hnew=C.mm(C.mm(T,H),C.trans(T))
                        assert C.det(Hnew)==b
                        newscale=rowcol_scale(C,Hnew)
                        row['hyperbola_rowcol']=newscale
                        row['unimodular_boundary_block_check']=True
                        row.update(arch_identity=fs(aid),arch_other=fs(other),log_net=lf(net),passes=net<1,
                                   rowcol=scale,log_rowcol_net=lf(F(scale['scale'])**C.r*aid*other**(C.r-1)))
                        remaining=int(dd['ideal_denominator_norm']);pe=[]
                        for p in sp.primerange(2,aux['max_denominator_index']+1):
                            e=0
                            while remaining%p==0: remaining//=p;e+=1
                            if e:pe.append([int(p),e])
                        assert remaining==1
                        row['prime_denominator_exponents']=pe
                    rows.append(row)
                    print('Mellin',M,q,'n',n,'m',m,'dim',len(H),'lognet',row.get('log_net'),'zero',b==C.z,flush=True)
    return dict(baseline='f69af396ea53c66467f48f1902ad3dbff0cf91de',cases=len(rows),
                passes=sum(r['passes'] is True for r in rows),identity_checks=checks,rows=rows,
                limitations='Exact finite tests; no general infinite-order denominator bound has been proved.')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--max-n',type=int,default=2);p.add_argument('--out',type=Path,default=Path(__file__).with_name('mellin_results.json'));a=p.parse_args()
    t=time.monotonic();d=run(a.max_n);d['seconds']=time.monotonic()-t;d['python']=platform.python_version()
    a.out.write_text(json.dumps(d,indent=2),encoding='utf8')
    print('DONE',d['cases'],'pass',d['passes'],'seconds',d['seconds'],flush=True)
