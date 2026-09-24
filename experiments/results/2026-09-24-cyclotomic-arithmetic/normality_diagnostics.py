#!/usr/bin/env python3
"""Checks the confluent Vandermonde factor exactly and the asymptotic numerically.
The all-order conclusion is proved in the accompanying report, not inferred here.
"""
import math,json,itertools
from pathlib import Path
import sympy as sp
import mpmath as mp
OUT=Path(__file__).resolve().parent

def leading_constant(xs,bs,s,fac,prod):
    r=len(xs);d=r*s
    return ((-1)**(r*s*(s-1)//2)*prod(fac(l) for l in range(d))
      *prod(fac(h) for h in range(s))**r*prod(b**s*x**(s*s) for x,b in zip(xs,bs))
      *prod((xs[b]-xs[a])**(s*s) for a in range(r) for b in range(a+1,r)))

def main():
    exact=[]
    for r,s in [(2,1),(2,2),(2,4),(3,1),(3,2),(4,1),(4,2),(4,4)]:
        xs=[sp.Rational((-1)**j*(j+1),j+2) for j in range(r)];bs=[sp.Rational(j+2,j+1) for j in range(r)]
        V=sp.Matrix([[sp.factorial(s+l-j-1)*bs[a]*xs[a]**(s+l-j) for a in range(r) for j in range(s)] for l in range(r*s)])
        det=V.det();formula=leading_constant(xs,bs,s,sp.factorial,sp.prod)
        assert det==formula and det!=0
        exact.append({'r':r,'s':s,'confluent_determinant_formula_exact':True,'determinant':str(det)})
    mp.mp.dps=190;records=[]
    for N in [5,8,12,15,16]:
        I=[a for a in range(1,(N+1)//2) if math.gcd(a,N)==1];r=len(I);s0=mp.sin(2*mp.pi/N)
        xs=[1/(2*mp.cos(2*mp.pi*a/N)) for a in I]
        bs=[mp.arg(1+mp.exp(4j*mp.pi*a/N))/s0 for a in I]
        for m in [8,32,128]:
            pol=[];sins=[]
            for a in I:
                theta=2*mp.pi*a/N;c=-2*mp.cos(theta);p=[mp.mpf(1)]
                for _ in range(m):
                    q=[mp.mpf(0)]*(len(p)+2)
                    for j,t in enumerate(p):q[j]+=t;q[j+1]+=c*t;q[j+2]+=t
                    p=q
                pol.append(p);sins.append([mp.sin(theta*k)/s0 for k in range(2*m+r*2+5)])
            for s in [1,2]:
                d=r*s;V=mp.matrix([[mp.factorial(s+l-j-1)*bs[a]*xs[a]**(s+l-j) for a in range(r) for j in range(s)] for l in range(d)])
                c={}
                for a in range(r):
                    for v in range(1,s+d):
                        k=2*m+v
                        c[a,v]=mp.fsum(pol[a][j]*sins[a][k-j]/((k-j)**2) for j in range(len(pol[a])))*m**v
                W=mp.matrix([[c[a,s+l-j] for a in range(r) for j in range(s)] for l in range(d)])
                detV=mp.det(V);constant=leading_constant(xs,bs,s,mp.factorial,mp.fprod)
                assert abs(detV/constant-1)<mp.mpf('1e-150')
                rat=mp.det(W)/detV
                rec={'N':N,'s':s,'m':m,'n':2*m+s,'auxiliary_size':d,
                 'determinant_decay_power':r*(r+1)*s*s//2,'scaled_determinant_ratio_to_limit_diagnostic':str(rat),
                 'relative_entrywise_max_error_diagnostic':str(max(abs(W[i,j]/V[i,j]-1) for i in range(d) for j in range(d)))}
                records.append(rec)
                print(N,s,m,mp.nstr(rat,10),flush=True)
    (OUT/'NORMALITY_DIAGNOSTICS.json').write_text(json.dumps({'exact_tests':exact,'numerical_dps':mp.mp.dps,'diagnostics':records,
       'warning':'These ratios are diagnostics, not finite nonvanishing or eventual-normality certificates.'},indent=2),encoding='utf-8')
if __name__=='__main__':main()
