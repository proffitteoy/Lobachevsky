from fractions import Fraction as F
from pathlib import Path
import json
p=Path(__file__).parent;u=json.loads((p/'M31_SPARSE_FEE_CERTIFICATE.json').read_text());l=json.loads((p/'M31_SPARSE_PRIMAL.json').read_text())
M=31;m=125;rows=[[6*h for h in range(1,j+1)]for j in range(M)]+[[3,3]];weights=[F(4,m)]*M+[F(1,m)];rr=len(rows);TH=sorted({s for row in rows for s in row})
assert rows==u['group_rows'] and weights==list(map(F,u['group_weights']))
upper=F(0);last=F(0);dualchecks=0
for reg in u['certificates']:
 a,b=map(F,reg['interval']);assert a==last and a<b;last=b
 active=[s for s in TH if s*(a+b)/2<1];assert active==reg['active'];cc=len(active)+1
 c0=[F(0)]*len(active)+[F(1)];c1=[F(active[0])]+[F(active[j]-active[j-1])for j in range(1,len(active))]+[F(-active[-1])]
 lines=set()
 for dual in reg['duals']:
  R,C=dual['row'],dual['col'];assert len(R)==rr and len(C)==cc
  for i in range(rr):
   for j in range(cc):
    score=sum(s<=active[j-1]for s in rows[i])if j else 0
    assert R[i]+C[j]>=score;dualchecks+=1
  intercept=sum(w*z for w,z in zip(weights,R))+sum(x*z for x,z in zip(c0,C));slope=sum(x*z for x,z in zip(c1,C))
  assert intercept==F(dual['intercept'])and slope==F(dual['slope']);lines.add((intercept,slope))
 loc=a;val=F(0)
 for aa,bb,c,d in reg['envelope']:
  aa,bb,c,d=map(F,(aa,bb,c,d));assert aa==loc and aa<bb<=b and(c,d)in lines;loc=bb
  val+=2*c*(bb-aa)+d*(bb*bb-aa*aa)
 assert loc==b and val==F(reg['twice_integral']);upper+=val
assert last==F(1,3) and upper==F(u['tau_upper'])
lower=F(0);last=F(0);flowchecks=0
for piece in l['primal_certificates']:
 a,b=map(F,piece['interval']);assert a==last and a<b;last=b
 active=[s for s in TH if s*(a+b)/2<1];assert active==piece['active'];cc=len(active)+1
 c0=[F(0)]*len(active)+[F(1)];c1=[F(active[0])]+[F(active[j]-active[j-1])for j in range(1,len(active))]+[F(-active[-1])]
 values=[]
 for t,key in [(a,'left_flow'),(b,'right_flow')]:
  rsum=[F(0)]*rr;csum=[F(0)]*cc;val=F(0)
  for pos,amount in piece[key].items():
   i,j=divmod(int(pos),cc);x=F(amount);assert 0<=i<rr and 0<=j<cc and x>=0;flowchecks+=1
   rsum[i]+=x;csum[j]+=x;score=sum(s<=active[j-1]for s in rows[i])if j else 0;val+=x*score
  assert rsum==weights and csum==[x+y*t for x,y in zip(c0,c1)];values.append(val)
 assert values==[F(piece['left_reward']),F(piece['right_reward'])]
 lower+=(b-a)*sum(values)
assert last==F(1,3) and lower==F(l['tau_lower']) and lower<=upper
aux=sum((F(1,6*h)*(1-F(4*h,m)**2)for h in range(1,M+1)),F(0))
assert aux==F(u['same_rank_pure_aux_tau_exact']) and lower>aux
out={'status':'PASS','method':'Fractions only, no optimization imports','m':m,'dual_inequalities':dualchecks,'endpoint_flow_cells':flowchecks,'tau_lower':str(lower),'tau_upper':str(upper),'pure_aux_tau_exact':str(aux),'total_budget_penalty_lower':str(m*(lower-aux))}
(p/'M31_INDEPENDENT_VERIFICATION.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
