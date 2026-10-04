from fractions import Fraction as F
from pathlib import Path
import json,hashlib
p=Path(__file__).resolve().parent.parent
certpath=p/'new-budget/EXACT_PRIMAL_OPTIMALITY.json'
z=json.loads(certpath.read_text());rows=[[]]*4+[[6]]*4+[[6,12]]*4+[[3,3],[3,3,9],[3,3,9,15]]
m=15;total=F(0);end=F(0);checks=0
for block in z['primal_certificates']:
 l,r=map(F,block['interval']);assert l==end and r>l;end=r
 active=sorted({s for row in rows for s in row if s*(l+r)/2<1})
 assert active==block['active_thresholds'];c=len(active)+1
 support=block['support'];assert len(support)==len(set(support))
 a=list(map(F,block['flow_constant']));b=list(map(F,block['flow_slope']))
 assert len(a)==len(b)==len(support)
 cap0=[F(0)]*len(active)+[F(1)]
 cap1=[F(active[0])]+[F(active[j]-active[j-1]) for j in range(1,len(active))]+[F(-active[-1])]
 row0=[F(0)]*m;row1=[F(0)]*m;col0=[F(0)]*c;col1=[F(0)]*c;reward0=F(0);reward1=F(0)
 for pos,x,y in zip(support,a,b):
  i,j=divmod(pos,c);assert 0<=i<m and 0<=j<c
  assert x+y*l>=0 and x+y*r>=0;checks+=2
  row0[i]+=x;row1[i]+=y;col0[j]+=x;col1[j]+=y
  score=sum(s<=active[j-1] for s in rows[i]) if j else 0
  reward0+=score*x;reward1+=score*y
 assert row0==[F(1,m)]*m and row1==[F(0)]*m
 assert col0==cap0 and col1==cap1
 assert reward0==F(block['reward_constant']) and reward1==F(block['reward_slope'])
 total+=2*reward0*(r-l)+reward1*(r*r-l*l)
assert end==F(1,3);assert total==F(391,900)
# The separate independently verified dual upper bound is the same rational number.
prior=json.loads((p/'independent/fifteen-fee-results.json').read_text())
assert '391/900' in json.dumps(prior)
out={'status':'PASS','pieces':len(z['primal_certificates']),'endpoint_nonnegative_checks':checks,'tau_lower':str(total),'previous_independent_dual_upper':'391/900','tau_exact':'391/900','source_sha256':hashlib.sha256(certpath.read_bytes()).hexdigest(),'method':'Fractions only; no LP, no author validator imports'}
Path(__file__).with_name('fifteen-primal-results.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
