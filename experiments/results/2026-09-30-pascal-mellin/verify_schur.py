#!/usr/bin/env python3
"""Audit normalization by the period-free block: inverse costs are included."""
from core import *
from verify_mellin import construct
from pathlib import Path
import json,time

def run():
    base=Path(__file__).parent
    source=json.loads((base/'mellin_results.json').read_text())['rows']+json.loads((base/'extension_results.json').read_text())['rows']
    rows=[]
    for r in source:
        C=Field(r['M']);q=tuple(r['q']);n=r['n'];m=r['m']
        H,aux=construct(C,q,n,m);T=hyperbola_basis(C,n);Hnew=C.mm(C.mm(T,H),C.trans(T));cut=2*n+1
        Delta=C.det([row[cut:] for row in Hnew[cut:]])
        assert Delta!=C.z
        gamma=C.det(H);beta=gamma/Delta
        dd=C.denominator(Delta);bd=C.denominator(beta)
        normdelta=abs(F(dd['norm']))
        aid,other,_=mellin_bounds(n,F(C.M*sum(map(abs,q))),C.polybound(aux['Z']),m)
        old=F(int(r['ideal_denominator_norm']))*aid*other**(C.r-1)
        net=F(int(bd['ideal_denominator_norm']))*aid*other**(C.r-1)/normdelta
        rows.append(dict(M=C.M,q=q,n=n,m=m,dimension=len(H),period_free_dimension=n*n,
            free_block=dd,normalized=bd,old_log_net=lf(old),new_log_net=lf(net),passes=net<1,
            improvement_exact=net<old,ratio_new_over_old=fs(net/old)))
        print('Schur',C.M,q,n,m,'delta_lognet',lf(net)-lf(old),flush=True)
    return dict(cases=len(rows),passes=sum(r['passes'] for r in rows),improved=sum(r['improvement_exact'] for r in rows),rows=rows,
                limits='Finite normalization audit; includes all new denominator primes. No asymptotic inverse-height theorem.')
if __name__=='__main__':
    t=time.monotonic();r=run();r['seconds']=time.monotonic()-t
    Path(__file__).with_name('schur_results.json').write_text(json.dumps(r,indent=2),encoding='utf8')
    print('DONE',r['cases'],r['passes'],r['improved'],r['seconds'],flush=True)
