#!/usr/bin/env python3
"""Independent Rodrigues identities, rational remainder bounds and asymptotics.
No PSLQ or finite check is used as proof. Python 3 + mpmath only.
"""
from fractions import Fraction as F
from math import comb, factorial, gcd
import json, platform
from pathlib import Path
import mpmath as mp

def A(n,L): return sum(comb(n,j)*comb(n+L+j,n) for j in range(n+1))
def V_and_derivative(n,L,s):
    # Product and derivative recurrences work even at integral s / zero factors.
    p,dp=F(1),F(0)
    for j in range(1,n+1): p,dp=p*(j-s),dp*(j-s)-p
    d,dd=F(1),F(0)
    for j in range(n+1): d,dd=d*(L+s+j),dd*(L+s+j)+d
    return p/d,(dp*d-p*dd)/(d*d)
def D(n,L,s):
    p,dp=F(1),F(0); S,T=p,dp
    for j in range(1,n+1):
        p,dp=p*(j-s)/j,(dp*(j-s)-p)/j
        S,T=abs(p)+S/2,abs(dp)+T/2
    B=F(factorial(n)); H=F(0)
    for j in range(n+1): B/=L+s+j; H+=1/(L+s+j)
    return B*(S*H+T)
def fm(x): return mp.mpf(x.numerator)/x.denominator

def Tnum(n,L,s):
    s=fm(s)
    return mp.fsum([(-1)**j*comb(n,j)*comb(n+L+j,n)*(mp.polygamma(1,(L+j+s)/2)-mp.polygamma(1,(L+j+s+1)/2))/4 for j in range(n+1)])

def phi(n): return sum(gcd(k,n)==1 for k in range(1,n+1))
def delta(M,m):
    h=M//2;r=phi(M)//2;n=3*m;L=m
    return F(M,4*h*h*A(n,L))*sum((D(n,L,F(k,h)) for k in range(r+1,r+h+1) if k%h),F(0))

def main():
    assertions=0
    for n in range(0,13):
      for L in range(0,5):
       for s in (F(1,3), F(1,2), F(1), F(3,2), F(7,3)):
        v,dv=V_and_derivative(n,L,s)
        assert v == sum((F((-1)**j*comb(n,j)*comb(n+L+j,n),1)/(L+j+s) for j in range(n+1)),F(0));assertions+=1
        assert dv == -sum((F((-1)**j*comb(n,j)*comb(n+L+j,n),1)/(L+j+s)**2 for j in range(n+1)),F(0));assertions+=1
    exact_assertions=assertions
    mp.mp.dps=140
    max_bound_ratio=mp.mpf(0)
    for m in (1,2,4,8):
     for s in (F(1,4),F(2,3),F(1),F(3,2)):
      t=Tnum(3*m,m,s)
      for J in (0,1,2,3,5):
       p=sum(((-1)**j*(-V_and_derivative(3*m,m,s+j)[1]) for j in range(J)),F(0))
       residual=t-fm(p); shifted=(-1)**J*Tnum(3*m,m,s+J)
       assert abs(residual-shifted)<mp.mpf('1e-90'); assertions+=1
       bound=fm(D(3*m,m,s+J))
       assert abs(residual)<=bound*(1+mp.mpf('1e-90')); assertions+=1
       max_bound_ratio=max(max_bound_ratio,abs(residual)/bound)
    rows=[]
    for m in (8,16,32,64):
      mp.mp.dps=10*m+100
      am=A(3*m,m); alead=mp.sqrt(3/(10*mp.pi*m))*mp.mpf(432)**m
      row={'m':m,'m_times_A_relative_correction':mp.nstr(m*(am/alead-1),22),'T_scaled_second_order_residuals':{}}
      for s in (F(1,4),F(2,3),F(3,2)):
        ss=fm(s); c=mp.sqrt(5)*mp.pi/(mp.mpf(12)**ss*mp.gamma(1-ss));scale=c*mp.mpf(m)**(-ss)*mp.mpf(4096)**(-m)
        ell=mp.log(m)+mp.log(12)-mp.digamma(1-ss)
        a=(13*ss**2-17*ss+3)/24;ap=(26*ss-17)/24
        actual=Tnum(3*m,m,s)/am/scale
        error=actual-(ell+(a*ell-ap)/m)
        row['T_scaled_second_order_residuals'][str(s)]=mp.nstr(error*m*m/mp.log(m),22)
      row['delta_leading_ratios']={}
      for M in (4,6,8,10,12):
        h=M//2;r=phi(M)//2;k_cert=next(k for k in range(r+1,r+h+1) if k%h);s0=mp.mpf(k_cert)/h
        dc=M*mp.sqrt(5)*mp.pi/(2*h*h*mp.mpf(12)**s0*abs(mp.gamma(1-s0)))
        lead=dc*mp.mpf(m)**(-s0)*mp.mpf(4096)**(-m)*mp.log(m)
        row['delta_leading_ratios'][str(M)]=mp.nstr(fm(delta(M,m))/lead,22)
      rows.append(row)
    result={'python':platform.python_version(),'mpmath':mp.__version__,'exact_rational_assertions':exact_assertions,'high_precision_assertions':assertions-exact_assertions,'exact_and_high_precision_assertions':assertions,'max_observed_shifted_bound_ratio':mp.nstr(max_bound_ratio,22),'A_first_correction_expected':'-5/144','rows':rows,'interpretation':'Finite diagnostics only. All-order proofs are in REPORT_ZH.md.'}
    print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=='__main__': main()
