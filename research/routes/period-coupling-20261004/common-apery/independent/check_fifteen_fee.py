#!/usr/bin/env python3
"""Standalone rational checking of the proposed 15-row upper-bound certificate."""
from fractions import Fraction as F
from pathlib import Path
from itertools import combinations
import json,hashlib
ROOT=Path(__file__).resolve().parent
source=ROOT.parent/'new-budget/C4_LOG_POWERS_REFINED.json'
obj=next(z for z in json.loads(source.read_text())if z.get('m')==15)
rows=[[] for _ in range(4)]+[[6]for _ in range(4)]+[[6,12]for _ in range(4)]+[[3,3],[3,3,9],[3,3,9,15]]
assert rows==obj['rows'];m=15
steps=sorted({s for row in rows for s in row});cuts=sorted({F(0),*(F(1,s)for s in steps)})
assert len(obj['certificate'])==len(cuts)-1
total=F(0);checks=0;dualcount=0;parts=[]
for k,reg in enumerate(obj['certificate']):
 a,b=cuts[k:k+2];assert list(map(F,reg['interval']))==[a,b]
 active=[s for s in steps if F(s)*(a+b)/2<1]
 assert reg['thresholds']==active
 edges=[(F(0),F(0))]+[(F(0),F(s))for s in active]+[(F(1),F(0))]
 caps=[(v0-u0,v1-u1)for (u0,u1),(v0,v1)in zip(edges,edges[1:])]
 rewards=[[0]+[sum(t<=s for t in row)for s in active]for row in rows]
 lines=set()
 for dd in reg['duals']:
  u=list(map(F,dd['row_dual']));v=list(map(F,dd['column_dual']));assert len(u)==m and len(v)==len(caps)
  for i in range(m):
   for j in range(len(v)):assert u[i]+v[j]>=rewards[i][j];checks+=1
  aa=sum(u)/m+sum(v[j]*caps[j][0]for j in range(len(v)))
  bb=sum(v[j]*caps[j][1]for j in range(len(v)))
  assert (aa,bb)==(F(dd['a']),F(dd['b']));lines.add((aa,bb));dualcount+=1
 bounds={a,b}
 for (u,v),(w,z)in combinations(lines,2):
  if v!=z:
   q=(w-u)/(v-z)
   if a<q<b:bounds.add(q)
 bounds=sorted(bounds);integral=F(0)
 for l,r in zip(bounds,bounds[1:]):
  c,d=min(lines,key=lambda cd:cd[0]+cd[1]*(l+r)/2)
  integral+=2*c*(r-l)+d*(r*r-l*l)
 assert integral==F(reg['twice_integral']);total+=integral
 parts.append({'interval':[str(a),str(b)],'twice_integral':str(integral)})
assert total==F(391,900)==F(obj['tau_upper'])
out={'status':'PASS','rows':15,'dual_count':dualcount,'rational_inequalities_checked':checks,'tau_bb_upper':str(total),'m_times_upper':str(m*total),'certificate_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'parts':parts,'scope':'A rigorous feasible-dual upper bound for CDT (8.0.2), not an optimality claim or analytic-map certificate'}
(ROOT/'fifteen-fee-results.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
