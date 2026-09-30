#!/usr/bin/env python3
from fractions import Fraction as F
from pathlib import Path
import json
# Reviewed rigorous L interval from budget_constant_certificate.json.
lo=F(20184182725,10**11); hi=F(20184182726,10**11)
z=F(1,3); n=100
l2lo=sum((2*z**(2*k+1)/F(2*k+1) for k in range(n)),F(0))
l2hi=l2lo+2*z**(2*n+1)/F(2*n+1)/(1-z*z)
outlo=lo-l2hi/400; outhi=hi-l2lo/400
lower=F(20010895929,10**11);upper=F(20010895932,10**11)
assert lower<outlo and outhi<upper and outlo>F(2001,10000)
out={'strict_interval':['0.20010895929','0.20010895932'],'greater_than_0_2001':True,
     'expression':'L(1/20)-log(2)/400','method':'reviewed rational L enclosure plus 100-term rational atanh log(2) enclosure'}
Path(__file__).with_name('true_gcd_constant_certificate.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
