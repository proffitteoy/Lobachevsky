from fractions import Fraction as F
from pathlib import Path
import sys,math,json
BASE=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(BASE/'input_scripts'))
from independent_coefficients import h_coefficients,target_intervals,scaled_interval
hs=h_coefficients(42);cs=[]
for h in hs:
 c=[]
 for i,a in enumerate(h):c.append(a+(4*c[-1] if i else 0)-(c[-2] if i>=2 else 0))
 cs.append(c)
Ss=target_intervals();out=[]
for n in [2,3,4,6,8,12,16,20,24,32,40]:
 u,v=cs[0][n],cs[1][n];D=math.lcm(u.denominator,v.denominator)
 a,b=int(v*D),-int(u*D);g=math.gcd(a,b);a//=g;b//=g
 l0,h0=scaled_interval(a,Ss[0]);l1,h1=scaled_interval(b,Ss[1]);lo,hi=l0+l1,h0+h1
 assert lo>0 or hi<0
 r={'n':n,'target':[a,b],'log_height_over_n':math.log(abs(a)+abs(b))/n,'log_abs_form_over_n':math.log(abs((lo+hi)/2))/n,
 'form_interval':[str(lo),str(hi)],'form_abs_gt_1':lo>1 or hi< -1}
 out.append(r);print(n,r['log_height_over_n'],r['log_abs_form_over_n'],r['form_abs_gt_1'])
(BASE/'results'/'pole_coefficients.json').write_text(json.dumps(out,indent=2))
