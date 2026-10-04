from fractions import Fraction as F
from pathlib import Path
import json
# Exact integrals of affine functions over the three/two specified intervals.
def integral(a,b,l,u): return a*(u-l)+b*(u*u-l*l)/2
I1=integral(F(1,2),F(-1,3),F(1),F(3,2))+integral(F(-1,2),F(1,3),F(3,2),F(12,7))+integral(F(1,2),F(-1,4),F(12,7),F(2))
I5=integral(F(-1,2),F(2,3),F(1),F(12,11))+integral(F(1,2),F(-1,4),F(12,11),F(2))
assert I1==F(5,84) and I5==F(4,33)
single=(I1+I5)/2; two=8*single; norm=4*two
assert single==F(167,1848) and two==F(167,231) and norm==F(668,231)
out={'status':'PASS','I1':str(I1),'I5':str(I5),'single_N2':str(single),'two_k2':str(two),'norm_gain':str(norm),'norm_gain_decimal':float(norm),'scope':'Exact rational integration only; no prime/rank scan. Branch identities are proved in the manuscript.'}
Path(__file__).with_name('TWO_BRANCH_WEDGE_MASS_CHECKS.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
