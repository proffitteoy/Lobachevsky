from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import json,os
os.environ['OMP_NUM_THREADS']='1';os.environ['OPENBLAS_NUM_THREADS']='1';os.environ['MKL_NUM_THREADS']='1'
import numpy as np
from scipy.optimize import linprog
M=31;m=4*M+1
rows=[[6*h for h in range(1,j+1)] for j in range(M)]+[[3,3]]
weights=[Q(4,m)]*M+[Q(1,m)]
thresholds=sorted({s for row in rows for s in row});cuts=sorted({Q(0)}|{Q(1,s)for s in thresholds})
def envelope(lines,a,b):
 ps={a,b}
 for (c,d),(e,f)in combinations(lines,2):
  if d!=f:
   z=(e-c)/(d-f)
   if a<z<b:ps.add(z)
 ps=sorted(ps);total=Q(0);segs=[]
 for l,r in zip(ps,ps[1:]):
  c,d=min(lines,key=lambda line:line[0]+line[1]*(l+r)/2)
  total+=2*c*(r-l)+d*(r*r-l*l)
  if segs and segs[-1][2:]==[str(c),str(d)] and segs[-1][1]==str(l):segs[-1][1]=str(r)
  else:segs.append([str(l),str(r),str(c),str(d)])
 return total,segs
cert=[];total=Q(0)
for a,b in zip(cuts,cuts[1:]):
 active=[s for s in thresholds if s*(a+b)/2<1];cc=len(active)+1;rr=len(rows)
 reward=np.array([[sum(s<=active[j-1]for s in row)if j else 0 for j in range(cc)]for row in rows],dtype=int)
 A=np.zeros((rr+cc,rr*cc))
 for i in range(rr):A[i,i*cc:(i+1)*cc]=1
 for j in range(cc):A[rr+j,j::cc]=1
 c0=[Q(0)]*len(active)+[Q(1)];c1=[Q(active[0])]+[Q(active[j]-active[j-1])for j in range(1,len(active))]+[Q(-active[-1])]
 lines=set();duals=[]
 for k in [1,2,3]:
  t=a+(b-a)*Q(k,4);rhs=list(map(float,weights))+[float(x+y*t)for x,y in zip(c0,c1)]
  sol=linprog(-reward.reshape(-1),A_eq=A,b_eq=rhs,bounds=(0,None),method='highs');assert sol.success
  vv=[int(round(-z))for z in sol.eqlin.marginals[rr:]]
  uu=[max(int(reward[i,j])-vv[j]for j in range(cc))for i in range(rr)]
  assert all(uu[i]+vv[j]>=reward[i,j]for i in range(rr)for j in range(cc))
  c=sum(w*z for w,z in zip(weights,uu))+sum(x*z for x,z in zip(c0,vv));d=sum(y*z for y,z in zip(c1,vv))
  lines.add((c,d));duals.append({'row':uu,'col':vv,'intercept':str(c),'slope':str(d)})
 value,env=envelope(sorted(lines),a,b);total+=value
 cert.append({'interval':[str(a),str(b)],'active':active,'duals':duals,'envelope':env,'twice_integral':str(value)})
aux=sum((Q(1,6*h)*(1-Q(4*h,m)**2)for h in range(1,M+1)),Q(0))
out={'status':'EXACT_DUAL_UPPER','M':M,'m':m,'group_rows':rows,'group_weights':list(map(str,weights)),'tau_upper':str(total),'tau_upper_float':float(total),'same_rank_pure_aux_tau_exact':str(aux),'same_rank_pure_aux_tau_float':float(aux),'certified_aux_minus_period_tau':str(aux-total),'certified_total_budget_gain':str(m*(aux-total)),'certificates':cert}
Path(__file__).with_name('M31_SPARSE_FEE_CERTIFICATE.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items()if k not in ['certificates','group_rows','group_weights']},indent=2))
