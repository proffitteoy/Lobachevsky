#!/usr/bin/env python3
"""Bounded second-layer diagnostic, not an all-order assertion."""
import json
from pathlib import Path
from check_upper_band import Field,make_mellin
from algorithms import regular_mod,smith_profile
p=Path(__file__).resolve().parent
old=json.loads((p/'upper-band-first-layer-results.json').read_text());out=[]
for x in old['rows']:
 C=Field(x['M']);o=make_mellin(C,x['q'],x['n'],0)
 for z in x['cases']:
  prime=z['p'];f=smith_profile(regular_mod(C,o['H'],prime,2,scale=2),prime,2);d=smith_profile(regular_mod(C,o['interior'],prime,2,scale=2),prime,2)
  assert f.count(0)==d.count(0)==z['predicted_regular_rank']
  L=int((z['predicted_regular_rank']//C.r)**.5)
  out.append({'M':x['M'],'q':x['q'],'n':x['n'],'p':prime,'top_rank':f.count(0),'minus_one_full':f.count(1),'minus_one_internal':d.count(1),'minus_one_difference':f.count(1)-d.count(1),'candidate_2rL':2*C.r*L,'candidate_matches':f.count(1)-d.count(1)==2*C.r*L})
  print(x['M'],x['q'],x['n'],prime,'−1 F/D',f.count(1),d.count(1),'candidate',2*C.r*L,flush=True)
(p/'upper-band-second-layer-diagnostic.json').write_text(json.dumps({'scope':'Exactly the same34 primes as the first-layer checker, preserving full cross-block elimination; matching a candidate here proves no all-order or scalar determinant claim','rows':out},indent=2)+'\n')
print('matches',sum(x['candidate_matches']for x in out),'of',len(out))
