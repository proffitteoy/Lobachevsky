#!/usr/bin/env python3
"""Independent numeric regression checks for the exact formulas in the note.
No numerical result substitutes for the all-m proofs.
"""
import json
from pathlib import Path
import mpmath as mp
mp.mp.dps=90

def T(b,w): return (b-w)/(1-b*w)
def B(m,b,z):
    a=mp.power(b,mp.mpf(1)/m)
    return T(b,mp.power((a-z)/(1-a*z),m))
def Bi(b,z): return T(b,mp.exp(mp.log(b)*(1+z)/(1-z)))
def cm(m,b):
    L=-mp.log(b)
    return 2*m*b*mp.sinh(L/m)/(1-b*b)
def ci(b): return -2*b*mp.log(b)/(1-b*b)
def numstr(x): return mp.nstr(x,35)

out={"kind":"numeric regression, exact formulas proved in accompanying note", "cases":[]}
for b in [mp.mpf(1)/3,mp.mpf(1)/2,mp.mpf('0.1')]:
    for m in [2,22,286,10000]:
        a=mp.power(b,mp.mpf(1)/m); L=-mp.log(b)
        deriv=mp.diff(lambda z:B(m,b,z),0)
        assert abs(B(m,b,0))<mp.mpf('1e-75')
        assert abs(B(m,b,a)-b)<mp.mpf('1e-75')
        assert abs(deriv-cm(m,b))<mp.mpf('1e-72')
        assert abs(cm(m,b)/ci(b)-mp.sinh(L/m)/(L/m))<mp.mpf('1e-75')
        assert cm(m,b)>ci(b)>0
        r=min(mp.mpf('.7'),a/2); s=r*mp.exp(L/m)
        delta=L**3/(3*m*m)*s*(1+s)/(1-s)**3
        bound=(1+b)/(1-b)*delta
        maxerr=max(abs(B(m,b,r*mp.exp(2j*mp.pi*k/101))-Bi(b,r*mp.exp(2j*mp.pi*k/101))) for k in range(101))
        assert maxerr<=bound
        out["cases"].append({"b":numstr(b),"m":m,"a":numstr(a),"C_m":numstr(cm(m,b)),"C_infty":numstr(ci(b)),"log_derivative_gain":numstr(mp.log(cm(m,b)/ci(b))),"r":numstr(r),"max_sample_error":numstr(maxerr),"proved_sup_error_bound":numstr(bound)})

# Verify the log-series cubic term analytically from a high precision derivative.
b=mp.mpf(1)/3; L=-mp.log(b); z=mp.mpc('.3','.2')
F=lambda h:mp.log((mp.exp(-h)-z)/(1-mp.exp(-h)*z))
coef3=mp.diff(F,0,3)/6
expected=-z*(1+z)/(3*(1-z)**3)
assert abs(coef3-expected)<mp.mpf('1e-75')
out['log_cubic_coefficient_verified']=True

# Independent Fourier quadrature check of Haar push-forward, low m (the
# concentration for enormous m makes fixed-grid quadrature inappropriate).
haar=[]
for m in [2,4,6]:
    K=16384
    maxmoment=mp.mpf('0')
    # Python complex is sufficient for this regression.
    import cmath
    bf=1/3; af=bf**(1/m)
    vals=[]
    for k in range(K):
        zz=cmath.exp(2j*float(mp.pi)*(k+0.37)/K)
        uu=((af-zz)/(1-af*zz))**m
        vals.append((bf-uu)/(1-bf*uu))
    moments=[abs(sum(v**j for v in vals)/K) for j in range(1,8)]
    assert max(moments)<1e-12
    haar.append({'m':m,'max_Fourier_moment_1_to_7':max(moments)})
out['haar_quadrature']=haar
p=Path(__file__).with_name('BLASCHKE_BUDGET_CHECKS.json')
p.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'passed':True,'cases':len(out['cases']),'output':str(p)},indent=2))
