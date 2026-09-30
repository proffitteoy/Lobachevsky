"""Exact rational certificates for fixed constants; no parameter scan."""
from fractions import Fraction as F
from math import factorial
import json
from pathlib import Path

def log_interval(x, N=400):
    t=(x-1)/(x+1)
    value=sum((2*t**(2*k+1)/F(2*k+1) for k in range(N)),F(0))
    remainder=2*abs(t)**(2*N+1)/(F(2*N+1)*(1-t*t))
    return value-remainder,value+remainder
L=F(1414213562373,10**12)
assert L*L<2
checks={
'log_4_3':log_interval(F(4,3))[1]<F(287683,10**6),
'log_39':log_interval(F(39))[1]<F(3663562,10**6),
'entropy_1_20':log_interval(F(20))[1]/20+F(19,20)*log_interval(F(20,19))[1]<F(198516,10**6),
'log_d':log_interval(3-2*L)[1]<-F(1762747,10**6),
'log_20_lt_3':log_interval(F(20))[1]<3,
'exp_16_gt_8000000':sum((F(16**k,factorial(k)) for k in range(61)),F(0))>8000000,
}
upper=F(287683,10**6)+F(3663562,20*10**6)+2*F(198516,10**6)-F(19*1762747,20*10**6)
checks['eta_lt_minus_4_5']=upper<-F(4,5)
assert all(checks.values())
result={'method':'rational atanh series with explicit remainder, 400 terms; positive exponential series, 61 terms','checks':checks,'eta_upper':str(upper),'scope':'fixed constants only, not a finite parameter scan or evidence for irrationality'}
Path(__file__).with_name('fixed_constants.json').write_text(json.dumps(result,indent=2))
print(json.dumps(result,indent=2))
