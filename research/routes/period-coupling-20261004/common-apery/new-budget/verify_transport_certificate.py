"""No numerical solver. Check all dual inequalities and integrate the envelope exactly."""
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import json
p=Path(__file__).with_name('C4_LOG_POWERS_REFINED.json')
z=next(z for z in json.loads(p.read_text()) if z['log_power_bound']==2)
rows=z['rows'];m=len(rows);assert m==15
expected=[[]]*4+[[6]]*4+[[6,12]]*4+[[3,3],[3,3,9],[3,3,9,15]]
assert rows==expected
thresholds=sorted({s for row in rows for s in row})
cuts=sorted({Q(0)}|{Q(1,s) for s in thresholds})
assert len(z['certificate'])==len(cuts)-1
alltotal=Q(0);dualchecks=0
for reg,(a,b) in zip(z['certificate'],zip(cuts,cuts[1:])):
 assert reg['interval']==[str(a),str(b)]
 active=[s for s in thresholds if s*(a+b)/2<1]
 assert reg['thresholds']==active
 cols=len(active)+1
 rewards=[[sum(s<=active[j-1] for s in row) if j else 0 for j in range(cols)] for row in rows]
 slopes=([active[0]] if active else [])+[active[j]-active[j-1] for j in range(1,len(active))]+([-active[-1]] if active else [0])
 consts=[0]*len(active)+[1]
 lines=set()
 for dual in reg['duals']:
  u=dual['row_dual'];v=dual['column_dual']
  assert len(u)==m and len(v)==cols
  for i in range(m):
   for j in range(cols):assert u[i]+v[j]>=rewards[i][j]
  ca=Q(sum(u),m)+sum(Q(vi*ci) for vi,ci in zip(v,consts))
  cb=sum(Q(vi*si) for vi,si in zip(v,slopes))
  assert (str(ca),str(cb))==(dual['a'],dual['b'])
  lines.add((ca,cb));dualchecks+=1
 # Independently rebuild every possible affine crossing before integration.
 pts={a,b}
 for (c,d),(e,f) in combinations(lines,2):
  if d!=f:
   x=(e-c)/(d-f)
   if a<x<b:pts.add(x)
 pts=sorted(pts);total=Q(0)
 for l,r in zip(pts,pts[1:]):
  c,d=min(lines,key=lambda pair:pair[0]+pair[1]*(l+r)/2)
  total += 2*c*(r-l)+d*(r*r-l*l)
 assert str(total)==reg['twice_integral']
 alltotal+=total
assert alltotal==Q(391,900)==Q(z['tau_upper'])
out={'status':'PASS','function_count':m,'dual_certificates_verified':dualchecks,'tau_upper_exact':str(alltotal),'full_budget_rhs':str(m*alltotal),'scope':'Verifies a feasible dual upper bound, not independence or existence of holomorphic maps'}
Path(__file__).with_name('FEE_VERIFICATION.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
