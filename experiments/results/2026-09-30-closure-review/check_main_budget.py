from __future__ import annotations
import sys,json,math,platform,time
from fractions import Fraction as F
from pathlib import Path
ROOT=Path(__file__).resolve().parent/'dependencies'
sys.path.insert(0,str(ROOT/'2026-09-30-arithmetic-integration'))
from algorithms import Field,rodrigues_exact,lf,fs
import mpmath as mp
import sympy as sp

def certificate(M,m):
    h=M//2;r=int(sp.totient(M))//2;n=3*m
    A=sum(math.comb(n,j)*math.comb(4*m+j,n) for j in range(n+1))
    out=F(0)
    for k in range(r+1,r+h+1):
        if k%h==0:continue
        s=F(k,h); p=F(1);dp=F(0);S=F(1,2**n);Tp=F(0)
        for j in range(1,n+1):
            p,dp=F(j-s,j)*p,F(j-s,j)*dp-p/j
            S+=2**j*abs(p)/2**n
            Tp+=2**j*abs(dp)/2**n
        beta=F(math.factorial(n));H=F(0)
        for j in range(n+1):
            beta/=m+s+j;H+=1/(m+s+j)
        out+=beta*(S*H+Tp)
    return F(M,4*h*h*A)*out

def run():
    rows=[];start=time.monotonic()
    for M in [8,10,12,14,16]:
        C=Field(M); q=tuple((-1)**i*(i+1) for i in range(C.r));Q=sum(map(abs,q))
        for m in [1,2,4,8,16,32]:
            b,A,T=rodrigues_exact(C,q,m);den=C.denominator(b);delta=certificate(M,m)
            net=int(den['ideal_denominator_norm'])*Q**C.r*delta*(F(M,2)+delta)**(C.r-1)
            mp.mp.dps=140
            theta=2*mp.pi/M;t=2*mp.cos(theta)
            xi=sum(int(qi)*mp.im(mp.polylog(2,mp.e**(1j*int(a)*theta)))/mp.sin(theta) for a,qi in zip(C.I,q))
            ev=sum(mp.mpf(ci.numerator)/ci.denominator*t**j for j,ci in enumerate(C.cs(b)))
            dv=mp.mpf(delta.numerator)/delta.denominator
            assert abs(xi-ev)<=Q*dv
            row=dict(M=M,q=q,m=m,r=C.r,log_den=den['log_ideal_denominator_norm'],log_delta=lf(delta),log_net=lf(net),passes=bool(net<1),log_den_per_m=den['log_ideal_denominator_norm']/m,log_error_diagnostic=float(mp.log(abs(xi-ev))),log_bound=float(mp.log(Q*dv)),delta_exact=fs(delta),net_exact=fs(net))
            rows.append(row)
            print(M,m,'lognet',round(lf(net),4),'den/m',round(row['log_den_per_m'],4),flush=True)
    result=dict(baseline='a23fc19f394bbc4e5aa7d2fe87485c8bdda9fa2f',python=platform.python_version(),sympy=sp.__version__,mpmath=mp.__version__,diagnostic_decimal_digits=140,certificate='MAIN lemma03 R8 exactly; target directions not assumed to be relations',rows=rows,seconds=time.monotonic()-start)
    Path(__file__).with_name('main_budget.json').write_text(json.dumps(result,indent=2),encoding='utf8')

if __name__=='__main__': run()
