from __future__ import annotations
from whole_sum import RealCyclotomic
import mpmath as mp
import json,time
from pathlib import Path

def value(K,q,dps):
    with mp.workdps(dps):
        return sum(int(c)*mp.im(mp.polylog(2,mp.e**(2*mp.pi*1j*a/K.M))) for a,c in zip(K.I,q))/mp.sin(2*mp.pi/K.M)

rows=[]
for M,q in [(8,(1,-1)),(8,(1,0)),(10,(1,-1)),(12,(1,-1)),(16,(1,-1,1,-1)),(18,(1,-1,1))]:
    K=RealCyclotomic(M); U=K.direction(q)
    kstar=next(k for k in range(K.r+1,K.r+K.h+1) if U[k%M]!=K.zero)
    for m in [4,8,16,32]:
        dps=100+4*m
        with mp.workdps(dps):
            X=K.transform(q,3*m,m)
            s=mp.mpf(kstar)/K.h
            c=K.evaluate(U[kstar%M],dps)
            xi=value(K,q,dps)
            err=xi-K.evaluate(X['b'],dps)
            pred=(-1)**m*mp.sqrt(5)*mp.pi*c/(K.h**2*12**s*mp.gamma(1-s))*m**(-s)*mp.log(m)*mp.mpf(4096)**(-m)
            A=mp.mpf(X['A']); Apred=mp.sqrt(mp.mpf(3)/(10*mp.pi*m))*mp.mpf(432)**m
            row={'M':M,'q':list(q),'m':m,'kstar':kstar,'s':str(s),'error':mp.nstr(err,30),'predicted_error':mp.nstr(pred,30),'error_ratio':mp.nstr(err/pred,20),'normalizer_ratio':mp.nstr(A/Apred,20)}
            rows.append(row)
            print(M,q,m,mp.nstr(err/pred,16),flush=True)
Path(__file__).with_name('asymptotics.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
