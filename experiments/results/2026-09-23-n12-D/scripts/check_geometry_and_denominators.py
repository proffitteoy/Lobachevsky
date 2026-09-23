import math, json, platform
from pathlib import Path
import mpmath as mp
mp.mp.dps=80
s=mp.sqrt(3)
x1=288-168*s; x2=14310-8262*s
x1p=288+168*s; x2p=14310+8262*s
ap=108/x1; bp=108/x2
am=108/x2p; bm=108/x1p
rp=-ap; rm=am

def cover(a,b):
    r=mp.sqrt(a/b)
    rho=2*r
    assert rho<1-r
    d=abs(2*r*(a-b)/(1-r*r)**2)*rho
    # t=1 preimages; these must be outside, except principal removable real lift.
    q=mp.sqrt((a-1)/(b-1))
    return {'a':str(a),'b':str(b),'center_r':str(r),'disk_radius_sup':str(rho), 'pole_distance':str(1-r), 'derivative_sup':str(d), 'artificial_one_distances':[str(abs(q-r)),str(abs(-q-r))]}
cp,cm=cover(ap,bp),cover(am,bm)
common=4*rp*rm/(rp+rm)
rows={'x':[str(v) for v in (x1,x2,x1p,x2p)],'singular_points':[str(v) for v in (ap,bp,108/x1p,108/x2p)],'round_product':str(rp*rm),'slit_derivatives':[str(4*rp),str(4*rm)],'slit_product':str(16*rp*rm),'slit_mean_log':str(mp.log(16*rp*rm)/2),'common_slit_radius':str(common),'common_slit_log':str(mp.log(common)),'quadratic_cover_plus':cp,'quadratic_cover_minus':cm,'quadratic_mean_log':str(mp.log(mp.mpf(cp['derivative_sup'])*mp.mpf(cm['derivative_sup']))/2),'tau_K_candidate':'849/128 (geometry only; no number-field theorem application asserted)','tau_Q_15':'168/25'}
print(json.dumps(rows,indent=2))
# Exact verification is secondary to the all-k prime valuation proof in the report.
N=2000
L=[1]*(3*N+1)
for n in range(2,len(L)):L[n]=math.lcm(L[n-1],n)
for k in range(1,N+1):
    hk=k**3*math.comb(2*k,k)**2*math.comb(3*k,k)
    d=L[3*k]*L[2*k]*L[3*k//2]
    assert d%hk==0, k
rows['integer_denominator_checks']={'k_min':1,'k_max':N,'all_passed':True,'claim':'h_k divides lcm(1..3k)*lcm(1..2k)*lcm(1..floor(3k/2))'}
rows['python']=platform.python_version();rows['mpmath']=mp.__version__;rows['dps']=mp.mp.dps
Path(__file__).resolve().parent.parent.joinpath('results/geometry_denominators.json').write_text(json.dumps(rows,indent=2))
