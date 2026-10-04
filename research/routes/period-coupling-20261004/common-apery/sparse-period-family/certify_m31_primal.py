from fractions import Fraction as Q
from math import lcm
from pathlib import Path
import json,os
os.environ['OMP_NUM_THREADS']='1';os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
from scipy.optimize import linprog
p=Path(__file__).parent;z=json.loads((p/'M31_SPARSE_FEE_CERTIFICATE.json').read_text());rows=z['group_rows'];weights=list(map(Q,z['group_weights']));rr=len(rows);total=Q(0);cert=[]
for reg in z['certificates']:
 active=reg['active'];cc=len(active)+1
 reward=np.array([[sum(s<=active[j-1]for s in row)if j else 0 for j in range(cc)]for row in rows],dtype=int)
 A=np.zeros((rr+cc,rr*cc))
 for i in range(rr):A[i,i*cc:(i+1)*cc]=1
 for j in range(cc):A[rr+j,j::cc]=1
 c0=[Q(0)]*len(active)+[Q(1)];c1=[Q(active[0])]+[Q(active[j]-active[j-1])for j in range(1,len(active))]+[Q(-active[-1])]
 for l,r,aa,bb in reg['envelope']:
  l,r,aa,bb=map(Q,(l,r,aa,bb));values=[];flows=[]
  for t in [l,r]:
   rhs=weights+[a+b*t for a,b in zip(c0,c1)];den=lcm(*(v.denominator for v in rhs))
   sol=linprog(-reward.reshape(-1),A_eq=A,b_eq=list(map(float,rhs)),bounds=(0,None),method='highs');assert sol.success
   xx=[Q(round(v*den),den)for v in sol.x]
   assert all(x>=0 for x in xx)
   assert all(sum(xx[i*cc:(i+1)*cc])==weights[i]for i in range(rr))
   assert all(sum(xx[j::cc])==rhs[rr+j]for j in range(cc))
   val=sum(int(w)*x for w,x in zip(reward.reshape(-1),xx));assert val<=aa+bb*t
   values.append(val);flows.append({str(i):str(x)for i,x in enumerate(xx)if x})
  total+=(r-l)*sum(values)
  cert.append({'interval':[str(l),str(r)],'active':active,'left_flow':flows[0],'right_flow':flows[1],'left_reward':str(values[0]),'right_reward':str(values[1])})
aux=Q(z['same_rank_pure_aux_tau_exact']);upper=Q(z['tau_upper'])
out={'status':'EXACT_PRIMAL_LOWER','m':z['m'],'tau_lower':str(total),'tau_lower_float':float(total),'tau_upper':str(upper),'exact_match':total==upper,'pure_aux_tau':str(aux),'lower_minus_pure_aux':str(total-aux),'total_budget_penalty_lower':str(z['m']*(total-aux)),'primal_certificates':cert}
(p/'M31_SPARSE_PRIMAL.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items()if k!='primal_certificates'},indent=2))
