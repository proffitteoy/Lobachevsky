from __future__ import annotations
from whole_sum import *
import json
from pathlib import Path
import mpmath as mp

def xi_embedding(K,q,b,dps):
    with mp.workdps(dps):
        return sum(int(c)*mp.im(mp.polylog(2,mp.e**(2*mp.pi*1j*a*b/K.M))) for a,c in zip(K.I,q))/mp.sin(2*mp.pi*b/K.M)

def evaluate_embedding(K,v,b,dps):
    with mp.workdps(dps):
        t=2*mp.cos(2*mp.pi*b/K.M)
        return sum(mp.mpf(x.numerator)/x.denominator*t**j for j,x in enumerate(v))

cases=[(8,(1,0)),(8,(1,2)),(8,(1,-1)),(10,(1,-1)),(12,(1,2)),(16,(1,-1,1,-1)),(18,(1,-1,1))]
rows=[]; verifications=0
for M,q in cases:
    K=RealCyclotomic(M); U=K.direction(q)
    kstar=next(k for k in range(K.r+1,K.r+K.h+1) if U[k%M]!=K.zero)
    for m in [4,8,16]:
        n,L=3*m,m
        dps=100+4*m
        X=K.transform(q,n,L)
        cert=full_norm_certificate(M,q,n,L)
        old=K.old_transform(q,4*m)
        old_norm,_,_=K.denominator_norm(old['b'])
        delta=cert['delta']; Q=sum(map(abs,q))
        for b in K.I:
            with mp.workdps(dps):
                err=xi_embedding(K,q,b,dps)-evaluate_embedding(K,X['b'],b,dps)
                bound=Q*mp.mpf(delta.numerator)/delta.denominator
                assert abs(err)<=bound
                verifications+=1
        with mp.workdps(dps):
            err=xi_embedding(K,q,1,dps)-evaluate_embedding(K,X['b'],1,dps)
            s=mp.mpf(kstar)/K.h
            c=evaluate_embedding(K,U[kstar%M],1,dps)
            pref=(-1)**m*mp.sqrt(5)*mp.pi*c/(K.h**2*mp.power(12,s)*mp.gamma(1-s))*mp.power(m,-s)*mp.power(4096,-m)
            pred=pref*(mp.log(m)+mp.log(12)-mp.digamma(1-s))
            nc=cert['norm_certificate']
            lognc=mp.log(nc.numerator)-mp.log(nc.denominator)
            row={
                'M':M,'q':list(q),'m':m,'kernel_degree':4*m,'cutoff':4*K.h*m+K.r,
                'A':str(X['A']),'denominator_norm':str(cert['denominator_norm']),
                'delta_numerator':str(delta.numerator),'delta_denominator':str(delta.denominator),
                'new_H_per_degree':log(cert['denominator_norm'])/(4*m),
                'old_H_per_degree':log(old_norm)/(4*m),
                'new_exponential_threshold_per_degree':log(8),
                'old_exponential_threshold_per_degree':log(3+2*2**.5),
                'whole_norm_log_certificate_per_degree':mp.nstr(lognc/(4*m),24),
                'norm_test_passed':bool(nc<1),'new_b_nonzero':cert['nonzero'],
                'error':mp.nstr(err,40),'refined_asymptotic_ratio':mp.nstr(err/pred,24)
            }
            rows.append(row)
            print(M,q,m,'new-H',round(row['new_H_per_degree'],5),'whole-log-test',row['whole_norm_log_certificate_per_degree'],flush=True)
Path(__file__).with_name('numerical_checks.json').write_text(json.dumps({'embedding_checks':verifications,'records':rows,'warning':'All tested directions are diagnostics. None is assumed to be a period relation. No infinite arithmetic statement follows from these records.'},ensure_ascii=False,indent=2))
