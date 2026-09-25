#!/usr/bin/env python3
"""Floating-point diagnostics. These do not certify infinite-order statements."""
from __future__ import annotations
import json
from fractions import Fraction
from math import comb, factorial, gcd
from pathlib import Path
import mpmath as mp
from verify_exact import weights

mp.mp.dps=90

def aa(N):return [a for a in range(1,(N+1)//2) if 2*a<N and gcd(a,N)==1]
def enc(z):
    return {'real':mp.nstr(mp.re(z),35),'imag':mp.nstr(mp.im(z),35)}

def log_z(N,q,t):
    roots=[mp.e**(2j*mp.pi*a/N) for a in aa(N)]
    cc=[sum(v*(x**k-x**(-k)) for x,v in zip(roots,q)) for k in range(N)]
    kmax=int(mp.ceil(225/t))
    v=mp.e**(-t); vpow=v; total=mp.mpc(0)
    for k in range(1,kmax+1):
        total-=cc[k%N]*vpow/(k*(1-vpow))
        vpow*=v
    return total

def period(N,q):
    return sum(v*mp.im(mp.polylog(2,mp.e**(2j*mp.pi*a/N)))/2 for a,v in zip(aa(N),q))

def kappa(N,q):
    return sum(v*1j*mp.pi*(mp.mpf(1)/2-mp.mpf(a)/N) for a,v in zip(aa(N),q))

def bk(N,q,k):
    ss=2*k-1
    if k==1:
        return -1j*sum(v*mp.cot(mp.pi*a/N) for a,v in zip(aa(N),q))/12
    cotder=sum(v*mp.factorial(ss-1)/mp.pi**ss*
               (mp.zeta(ss,mp.mpf(a)/N)-mp.zeta(ss,1-mp.mpf(a)/N))
               for a,v in zip(aa(N),q))
    return -1j*mp.power(2,3-4*k)*mp.pi**(-2*k)*mp.zeta(2*k)*cotder

def main():
    out={'status':'FLOATING DIAGNOSTICS ONLY; NOT PROOF'}
    cache={}
    asym=[]
    for N,q in [(5,[1,-1]),(12,[1,-1])]:
        L=period(N,q); kap=kappa(N,q)
        for s in [2,3,4]:
            ww=weights(s); mu=mp.mpf(comb(2*s,s))/(2*s)
            nu=sum(ww); lead=(-1)**(s-1)*mp.factorial(2*s-1)*bk(N,q,s)
            for t0 in ['0.06','0.03','0.015']:
                t=mp.mpf(t0); val=mp.mpc(0)
                for m,w in enumerate(ww,1):
                    key=(N,tuple(q),mp.nstr(m*t,30))
                    if key not in cache:cache[key]=log_z(N,q,m*t)
                    val+=w*cache[key]
                rem=val+4j*mu*L/t-nu*kap
                asym.append({'N':N,'q':q,'s':s,'t':t0,
                             'remainder_over_first_term':enc(rem/(lead*t**(2*s-1)))})
    out['filtered_asymptotics']=asym
    growth=[]
    N=12;q=[1,-1]; A=4*mp.pi**2/N
    for k in [3,5,10,20,40]:
        pred=-2j/mp.pi*mp.factorial(2*k-2)/A**(2*k-1)
        growth.append({'k':k,'coefficient_over_nearest_pole_prediction':enc(bk(N,q,k)/pred)})
    out['factorial_growth']=growth
    const=[]
    for N,p in [(5,11),(8,17),(12,13),(15,31),(16,17)]:
        q=[1,-1]+[0]*(len(aa(N))-2)
        eta=mp.e**(2j*mp.pi/p)
        for s in [1,2,3]:
            w=weights(s); lc=mp.mpc(0); lu=mp.mpc(0)
            for m,wm in enumerate(w,1):
                for a,qa in zip(aa(N),q):
                    if not qa:continue
                    x=mp.e**(2j*mp.pi*a/N)
                    for k in range(1,p+1):
                        d=mp.log(1-x*eta**(m*k))-mp.log(1-x**(-1)*eta**(m*k))
                        lc+=qa*wm*(mp.mpf(1)/2-mp.mpf(k)/p)*d
                        if k<p:lu+=qa*wm*k*d
            err=abs(mp.exp(4*N*(p*lc+lu))-1)
            assert err<mp.mpf('1e-75')
            const.append({'N':N,'p':p,'q':q,'s':s,'kummer_constant_identity_error':mp.nstr(err,12)})
    out['root_constants']=const
    Path(__file__).with_name('DIAGNOSTICS.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print('FLOATING DIAGNOSTICS FINISHED')
    print('filtered expansions:',len(asym),'growth comparisons:',len(growth),'root constants:',len(const))
    print('largest root-constant identity discrepancy:',mp.nstr(max(mp.mpf(c['kummer_constant_identity_error']) for c in const),8))
    for z in growth:print(z)

if __name__=='__main__':main()
