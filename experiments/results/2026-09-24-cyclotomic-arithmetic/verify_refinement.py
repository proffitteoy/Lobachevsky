#!/usr/bin/env python3
"""Independent exact identity checks and explicitly non-rigorous numerical diagnostics."""
from pathlib import Path
from fractions import Fraction as F
import sys,json,math,platform,time
import sympy as sp
import mpmath as mp
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import cancellation_refinement as cr
from arithmetic_audit import divisors,read_lift
mp.mp.dps=85

def mprat(x):
    x=F(x);return mp.mpf(x.numerator)/x.denominator

def evalanp(a,T):
    z=mp.mpf(0)
    for x in a.to_list():z=z*T+mprat(cr.fraction(x))
    return z

def main():
    records=[];cache={}
    data=json.loads((HERE/'CANCELLATION_CERTIFICATES.json').read_text())
    for rec in data:
        N,n,m=rec['N'],rec['n'],rec['m'];f=cache.setdefault(N,cr.RealCyclotomic(N));r=f.r
        old=json.loads((cr.BASE/'results'/f'N{N}_n{n}_m{m}.json').read_text());model=cr.combine(f,old)
        cert=cr.score(rec['best_combined']['rows'],model);assert cert==rec['best_combined']
        # Independently convert Bernstein representation back to monomial coefficients.
        d=model['degree'];Z=f.zero
        for ell in range(r):
            p=[Z]*(d+1)
            for j in range(d+1):
                b=model['B'][j][ell]*f.rational(math.comb(d,j))
                for k in range(d-j+1):p[j+k]+=b*f.rational((-1)**k*math.comb(d-j,k))
            W=model['W'][ell]+[Z]*(d+1-len(model['W'][ell]));assert p==W
        T=2*mp.cos(2*mp.pi/N);sin=mp.sin(2*mp.pi/N)
        values=[mp.im(mp.polylog(2,mp.exp(2j*mp.pi*a/N)))/2 for a in f.I]
        Q=sp.Matrix(cert['rows']);worst=mp.mpf(0)
        for q,b in zip(Q.tolist(),cert['row_bounds']):
            actual=abs(sum(int(c)*v for c,v in zip(q,values)));bb=mprat(b)
            assert actual<=bb*(1+mp.mpf('1e-70'))
            worst=max(worst,actual/bb)
        # At t rational, exact field identity between the combined numerator and pair sum.
        M=old['model']['M'];P=[[[cr.anp(f,c) for c in p] for p in ps] for ps in old['model']['P']]
        for t0 in [F(1,5),F(1,2),F(4,5)]:
            t=f.rational(t0.numerator,t0.denominator)
            phi=sum((f.rational(int(c))*t**j for j,c in enumerate(reversed(f.phi.all_coeffs()))),Z)
            for ell in range(r):
                direct=Z
                for a,pa in zip(f.I,P[ell]):
                    R=sum((p*t**(n-j)*(f.u[(a*(M-j))%N]-t*f.u[(a*(M-j-1))%N]) for j,p in enumerate(pa)),Z)
                    direct+=R/(f.one-f.v[a]*t+t*t)
                W=model['W'][ell];num=(f.one-t)**m*sum((c*t**j for j,c in enumerate(W)),Z)
                assert num/phi==direct
        # Numerical integral: not used in the exact certificates.
        integral_err=mp.mpf(0)
        for ell in range(r):
            wc=[evalanp(c,T) for c in model['W'][ell]]
            ph=[mp.mpf(int(c)) for c in f.phi.all_coeffs()]
            fun=lambda t: t**(M-n-1)*(1-t)**m*(-mp.log(t))*mp.polyval(list(reversed(wc)),t)/mp.polyval(ph,t)
            val=sin/2*mp.quad(fun,[0,mp.mpf('.25'),mp.mpf('.5'),mp.mpf('.75'),1])
            err=abs(val-values[ell]);integral_err=max(integral_err,err)
            assert err<mp.mpf('1e-60')
        records.append({'N':N,'n':n,'m':m,'exact_bound_recalculation':True,'exact_Bernstein_roundtrip':True,
          'exact_pair_to_combined_kernel_checks':3*r,'mpmath_dps':mp.mp.dps,
          'numerical_integral_max_error':str(integral_err),'largest_actual_to_bound_ratio':str(worst)})
        print(N,n,m,'verified',str(integral_err)[:16],flush=True)
        (HERE/'VERIFICATION_REFINEMENT.json').write_text(json.dumps({'records':records,'all_passed':True,
           'python':platform.python_version(),'sympy':sp.__version__,'mpmath':mp.__version__,
           'claims_not_made':['Milnor B proved','all-order normality','score tends to zero','global optimal lattice']},indent=2),encoding='utf-8')
if __name__=='__main__':main()
