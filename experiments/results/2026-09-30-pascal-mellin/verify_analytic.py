#!/usr/bin/env python3
"""Independent high-precision integral diagnostics (not proofs), and exact sign tests."""
from core import *
from verify_mellin import partials,moment,construct
from pathlib import Path
import mpmath as mp,json,time
mp.mp.dps=130

def ev(C,b,t):return sum((mp.mpf(c.numerator)/c.denominator*t**i for i,c in enumerate(C.cs(b))),mp.mpf(0))
def ef(v):v=F(v);return mp.mpf(v.numerator)/v.denominator

def run():
    checks=0;regs=0;cross=0;quad=[];dets=[]
    for M in [8,10,12]:
        C=Field(M)
        for q1 in range(-5,6):
            for q2 in range(-5,6):
                if q1==q2==0:continue
                q=(q1,q2);Z,zd=C.regularizer(q);regs+=1;cross+=zd['sign_changes']
                for j in range(1,20):
                    t=C.rat(F(j,20));P=sum((C.U(q,v)*t**(v-1) for v in range(1,C.h)),C.z)
                    zz=sum((c*t**(C.h*i) for i,c in enumerate(Z)),C.z)
                    assert C.sign(zz*P)>=0;checks+=1
        q=(1,-2);Z,_=C.regularizer(q)
        for aembed in C.I:
            theta=2*mp.pi/M;troot=2*mp.cos(aembed*theta)
            us=[ev(C,C.U(q,k),troot) for k in range(M)]
            xi=sum((us[v]*mp.polygamma(1,mp.mpf(v)/M)/M**2 for v in range(1,M)),mp.mpf(0))
            zc=[ev(C,c,troot) for c in Z]
            def G(t):return sum((us[v]*t**(v-1) for v in range(1,C.h)),mp.mpf(0))/(1+t**C.h)
            for m in [0,1,2]:
                f=poly_mul(Z,poly_pow(C.p0,m,C.o,C.z),C.z)
                S1,S2=partials(C,q,2*M+C.h*(len(f)-1))
                for a,b in [(0,0),(M,0),(M,M),(2*M,M)]:
                    c0=C.z;b0=C.z
                    for l,fl in enumerate(f):
                        cc,bb=moment(C,S1,S2,a+C.h*l,b+C.h*l);c0+=fl*cc;b0+=fl*bb
                    predicted=ev(C,b0,troot)+ev(C,c0,troot)*xi
                    def integrand(t):
                        if t==0:return mp.mpf(0)
                        z=t**C.h;weight=G(t)*sum(c*z**i for i,c in enumerate(zc))*(z*z*(1-z)**2*(1-2*z)**2)**m
                        k=-t**a*mp.log(t) if a==b else (t**a-t**b)/(b-a)
                        return weight*k
                    actual=mp.quad(integrand,[0,mp.mpf('.1'),mp.mpf('.5'),mp.mpf('.9'),1])
                    err=abs(actual-predicted)/max(1,abs(actual))
                    assert err<mp.mpf('1e-90')
                    quad.append(dict(M=M,embedding=aembed,m=m,a=a,b=b,scaled_error=mp.nstr(err,8)))
            for n in [1,2]:
                for m in [0,n]:
                    H,aux=construct(C,q,n,m);inds=aux['index'];fm=ev(C,aux['period_coefficient'],troot)
                    A=mp.matrix([[ev(C,v,troot) for v in row] for row in H])
                    true=mp.matrix([[A[i,j]+xi*fm*int(inds[i][0]+inds[j][0]==inds[i][1]+inds[j][1]) for j in range(len(H))] for i in range(len(H))])
                    dt=mp.det(true);da=ev(C,C.det(H),troot)
                    det_error=abs(mp.det(A)-da)/max(1,abs(da));assert det_error<mp.mpf('1e-80')
                    aid,other,_=mellin_bounds(n,F(M*3),C.polybound(Z),m)
                    assert abs(dt)<=ef(aid) and abs(da)<=ef(other)
                    if aembed==1:assert dt>0
                    dets.append(dict(M=M,embedding=aembed,n=n,m=m,true_over_bound=mp.nstr(abs(dt)/ef(aid),10),
                                     algebraic_over_other_bound=mp.nstr(abs(da)/ef(other),10),
                                     exact_vs_numeric_det_scaled_error=mp.nstr(det_error,8)))
        print('analytic completed',M,flush=True)
    return dict(exact_regularizers=regs,sign_changing_regularizers=cross,exact_sign_checks=checks,
                numerical_precision=mp.mp.dps,integral_checks=len(quad),determinant_checks=len(dets),
                integral_diagnostics=quad,determinant_diagnostics=dets,
                limitations='High-precision values are diagnostics only; the report gives separate algebraic and analytic proofs.')
if __name__=='__main__':
    t=time.monotonic();r=run();r['seconds']=time.monotonic()-t
    Path(__file__).with_name('analytic_results.json').write_text(json.dumps(r,indent=2),encoding='utf8')
    print('DONE',r['seconds'],flush=True)
