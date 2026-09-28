#!/usr/bin/env python3
"""Independent high-precision normalization audit of the conductor formula.
This is a finite numerical check of a proved formula, not its proof.
"""
from itertools import product
from math import gcd,lcm
from pathlib import Path
import json
import mpmath as mp
import sympy as sp

def characters(M):
    units=[a for a in range(M) if gcd(a,M)==1]
    components=[]
    for p,e in sp.factorint(M).items():
        pe=p**e
        if p!=2:
            g=int(sp.primitive_root(pe));o=int(sp.totient(pe))
            logs={pow(g,k,pe):k for k in range(o)}
            components.append((o,{a:logs[a%pe] for a in units}))
        elif e==2:
            components.append((2,{a:int(a%4==3) for a in units}))
        elif e>=3:
            o=2**(e-2);logs={pow(5,k,pe):k for k in range(o)}
            signs={a:int(a%4==3) for a in units}
            components.append((2,signs))
            components.append((o,{a:logs[((-1)**signs[a]*a)%pe] for a in units}))
    L=lcm(*(o for o,_ in components)) if components else 1
    for ts in product(*(range(o) for o,_ in components)):
        exps={a:sum(t*ls[a]*(L//o) for t,(o,ls) in zip(ts,components))%L for a in units}
        if (2*exps[M-1])% (2*L)!=L:continue
        for f in sp.divisors(M):
            vals={};ok=True
            for a in units:
                key=a%f
                if key in vals and vals[key]!=exps[a]:ok=False;break
                vals[key]=exps[a]
            if ok:break
        cv={a:mp.e**(2j*mp.pi*k/L) for a,k in exps.items()}
        primitive={a:mp.e**(2j*mp.pi*k/L) for a,k in vals.items()}
        yield int(f),cv,primitive

def main():
    mp.mp.dps=100;rows=[]
    for M in [8,10,12,14,16,18,20,24,28,30,32,36]:
        for f,chi,prim in characters(M):
            F={a:mp.im(mp.polylog(2,mp.e**(2j*mp.pi*a/M))) for a in chi}
            lhs=sum(chi[a]*F[a] for a in chi)
            tau=sum(prim.get(a,0)*mp.e**(2j*mp.pi*a/f) for a in range(f))
            L2=sum(mp.conj(prim.get(a,0))*mp.zeta(2,mp.mpf(a)/f) for a in range(1,f))/f**2
            factor=mp.mpc(1)
            for p in sp.factorint(M):
                if f%p:factor*=1-p*prim[p%f]
            rhs=-1j*tau*(mp.mpf(f)/M)*L2*factor
            rel=abs(lhs-rhs)/max(1,abs(lhs),abs(rhs))
            assert rel<mp.mpf('1e-90'),(M,f,rel)
            assert abs(abs(tau)**2-mp.mpf(f))<mp.mpf('1e-90')
            rows.append(dict(M=M,conductor=f,absolute_half_transform=mp.nstr(abs(lhs)/2,18),relative_error=mp.nstr(rel,10)))
    out=str(Path(__file__).with_name('lobachevsky_spectral_check_results_20260928.json'))
    Path(out).write_text(json.dumps(dict(precision_decimal_digits=100,number_of_odd_characters=len(rows),checks=rows),indent=2),encoding='utf-8')
    print(len(rows),'character transforms checked; max relative error',max(mp.mpf(x['relative_error']) for x in rows))
    print('Saved',out)
if __name__=='__main__':main()
