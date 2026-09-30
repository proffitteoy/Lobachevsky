#!/usr/bin/env python3
"""Exact rational logarithm certificate for the infinite-parameter budget bound.
No prime or minor scan. The asymptotic argument is in BUDGET_ZH.md.
"""
from fractions import Fraction as F
from pathlib import Path
import json

def log_bounds(x, n=400):
    if x < 1:
        lo,hi=log_bounds(1/x,n); return -hi,-lo
    z=(x-1)/(x+1)
    lo=sum((2*z**(2*k+1)/F(2*k+1) for k in range(n)),F(0))
    return lo,lo+2*z**(2*n+1)/F(2*n+1)/(1-z*z)
class I:
    def __init__(self,a,b=None):self.a=F(a);self.b=self.a if b is None else F(b)
    def __add__(self,x):
        if not isinstance(x,I):x=I(x)
        return I(self.a+x.a,self.b+x.b)
    __radd__=__add__
    def __neg__(self):return I(-self.b,-self.a)
    def __sub__(self,x):return self+-x if isinstance(x,I) else self+I(-x)
    def __rsub__(self,x):return I(x)+-self
    def __mul__(self,x):
        x=F(x)
        return I(self.a*x,self.b*x) if x>=0 else I(self.b*x,self.a*x)
    __rmul__=__mul__

def log(x):return I(*log_bounds(F(x)))
def Phi(x):return log(x)*(x*x/2)-x*x/4

def J(x):return log(x)*(x*x/2)-3*x*x/4
r=F(1,20)
Fmain=2*r*log(2)-2*r+4*Phi(r)+2*Phi(F(1))-2*Phi(1-r)+2*Phi(2+r)-Phi(F(2))-Phi(2+2*r)
IP=J(3+r)-J(F(3))-J(2+r)+J(F(2))
IC=J(2+2*r)-2*J(2+r)+J(F(2))
L=Fmain-r*r*log(r)+F(7,2)*r*r-2*r*log(2)+8*r-2*IP+IC
lo=F(20184182725,10**11);hi=F(20184182726,10**11)
assert lo<L.a and L.b<hi
assert L.a>F(1,5)
out={'rho':'1/20','strict_lower_bound':str(lo),'strict_upper_bound':str(hi),
     'decimal_interval':['0.20184182725','0.20184182726'],
     'greater_than_one_fifth':True,'method':'400-term atanh log series with exact rational tail bounds',
     'scope':'L(rho) is a rigorous LOWER bound on the corrected displayed budget coefficient, not its full value and not a lower bound on the true minimum denominator.'}
Path(__file__).with_name('budget_constant_certificate.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
