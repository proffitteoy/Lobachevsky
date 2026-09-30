#!/usr/bin/env python3
from fractions import Fraction as F
from pathlib import Path
import json
lo=F(20184182725,10**11);hi=F(20184182726,10**11)
z=F(1,3);n=100
l2lo=sum((2*z**(2*k+1)/F(2*k+1) for k in range(n)),F(0))
l2hi=l2lo+2*z**(2*n+1)/F(2*n+1)/(1-z*z)
a=lo-l2hi/10;b=hi-l2lo/10
assert F(13252710919,10**11)<a and b<F(13252710921,10**11)
assert a>F(1325,10000)
out={'expression':'L(1/20)-log(2)/10','strict_interval':['0.13252710919','0.13252710921'],'greater_than_0_1325':True,
'method':'reviewed rational L interval plus 100-term rational atanh log(2) enclosure','scope':'real main term minus complete determinant 2-adic valuation and all odd true termwise gcd; odd post-sum cancellation remains uncontrolled'}
Path(__file__).with_name('matrix_dyadic_constant_certificate.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
