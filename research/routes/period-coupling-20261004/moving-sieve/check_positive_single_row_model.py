#!/usr/bin/env python3
from fractions import Fraction as Q
from math import factorial
import json
from pathlib import Path
import mpmath as mp
mp.mp.dps=90

def exp_bounds(x,K=100):
    x=Q(x)
    assert x>=0
    s=sum((x**k/Q(factorial(k)) for k in range(K+1)),Q(0))
    nxt=x**(K+1)/Q(factorial(K+1))
    rat=x/Q(K+2)
    assert rat<1
    return s,s+nxt/(1-rat)

def sinh_over_x_bounds(x,K=70):
    x=Q(x)
    s=sum((x**(2*k)/Q(factorial(2*k+1)) for k in range(K+1)),Q(0))
    nxt=x**(2*K+2)/Q(factorial(2*K+3))
    rat=x*x/Q((2*K+4)*(2*K+5))
    assert rat<1
    return s,s+nxt/(1-rat)

ylo_s='1.4608377915650231317027569233603'
yhi_s='1.4608377915650231317027569233604'
ylo=Q(ylo_s); yhi=Q(yhi_s)
el,eu=exp_bounds(Q(1,3))
sll,slu=sinh_over_x_bounds(ylo)
shl,shu=sinh_over_x_bounds(yhi)
assert slu<el and shl>eu

blo_s='0.0538433925930442919676777703814'
bhi_s='0.0538433925930442919676777703815'
blo=Q(blo_s); bhi=Q(bhi_s)
# blo < exp(-2*yhi) < b* < exp(-2*ylo) < bhi.
elhi,euhi=exp_bounds(2*yhi)
ello,eulo=exp_bounds(2*ylo)
assert blo*euhi<1 and bhi*ello>1

y=mp.findroot(lambda t:mp.log(mp.sinh(t)/t)-mp.mpf(1)/3,mp.mpf('1.46'))
L=mp.log(3); c2=mp.sqrt(3)/2; ci=3*L/4
loss=mp.log(c2/ci); margin=mp.mpf(1)/3-loss
assert abs(loss-mp.log(mp.sinh(L/2)/(L/2)))<mp.mpf('1e-85')
# One explicit finite-P regression for the same b=1/3 example.
P=11
c2P=4*P*(mp.mpf(1)/3)*mp.sinh(L/(2*P))/(1-mp.mpf(1)/9)
finite_loss=mp.log(c2/c2P)
formula=mp.log(mp.sinh(L/2)/(P*mp.sinh(L/(2*P))))
assert abs(finite_loss-formula)<mp.mpf('1e-85')
assert 0<finite_loss<loss<mp.mpf(1)/3

out={
 'exact_rational_certificates':{
  'y_star_open_interval':[ylo_s,yhi_s],
  'b_star_open_interval':[blo_s,bhi_s],
  'sinh_over_y_lo_upper_lt_exp_one_third_lower':True,
  'sinh_over_y_hi_lower_gt_exp_one_third_upper':True,
  'b_lo_times_exp_2y_hi_upper_lt_one':True,
  'b_hi_times_exp_2y_lo_lower_gt_one':True,
  'exp_series_terms_0_through':100,
  'sinh_over_y_series_terms_0_through':70
 },
 'illustrative_high_precision_values':{k:mp.nstr(v,65) for k,v in {
  'y_star':y,'L_star':2*y,'b_star':mp.exp(-2*y),
  'b_one_third_C2':c2,'b_one_third_C_infty':ci,
  'b_one_third_loss_infty':loss,
  'b_one_third_per_jet_margin_infty':margin,
  'b_one_third_P11_loss':finite_loss
 }.items()},
 'scope':'single-row normalized model comparison; not CDT or a uniform auxiliary theorem'
}
p=Path(__file__).with_name('POSITIVE_SINGLE_ROW_MODEL_CHECKS.json')
p.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'passed':True,'rational_threshold_brackets':out['exact_rational_certificates'],'output':str(p)},indent=2))
