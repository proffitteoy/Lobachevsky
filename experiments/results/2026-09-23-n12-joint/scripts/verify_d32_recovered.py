#!/usr/bin/env python3
import json, math
from pathlib import Path
import mpmath as mp
from attack_a import constants
mp.mp.dps=100
S1,S2=constants(100)
pairs=[(3164,-3359),(-503,534)]
forms=[a*S1+b*S2 for a,b in pairs]
det=pairs[0][0]*pairs[1][1]-pairs[0][1]*pairs[1][0]
ratio=S1/S2
# continued-fraction convergents
x=ratio; cf=[]; conv=[]; p0,p1=0,1; q0,q1=1,0
for i in range(30):
    ai=int(mp.floor(x));cf.append(ai)
    p2=ai*p1+p0; q2=ai*q1+q0; conv.append((i+1,p2,q2))
    p0,p1=p1,p2; q0,q1=q1,q2
    rem=x-ai
    if rem==0: break
    x=1/rem
wanted=[]
for idx,p,q in conv:
    if (p,q) in [(534,503),(3359,3164)]: wanted.append(dict(index=idx,p=p,q=q,value=str(mp.mpf(p)/q)))
out={
  'S1':str(S1),'S2':str(S2),'ratio':str(ratio),
  'pairs':[{'a':a,'b':b,'form':str(v),'abs_form':str(abs(v))} for (a,b),v in zip(pairs,forms)],
  'determinant':det,
  'continued_fraction_prefix':cf[:20],
  'matching_convergents':wanted,
  'ratio_errors':[
    str(mp.mpf(3359)/3164-ratio),
    str(mp.mpf(534)/503-ratio)
  ]
}
Path('/mnt/data/N12_joint_attack_2026-09-23/results/d32_independent_checks.json').write_text(json.dumps(out,indent=2))
print(json.dumps(out,indent=2))
