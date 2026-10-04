"""Use LP only to propose support; exact rational primal and dual certify equality."""
from fractions import Fraction as Q
from pathlib import Path
import json,numpy as np,sympy as sp
from scipy.optimize import linprog
D=Path(__file__).parent
Z=next(z for z in json.loads((D/'C4_LOG_POWERS_REFINED.json').read_text()) if z['log_power_bound']==2)
rows=Z['rows'];m=len(rows);cert=[];total=Q(0)
for reg in Z['certificate']:
 active=reg['thresholds'];c=len(active)+1
 reward=np.array([[sum(s<=active[j-1] for s in row) if j else 0 for j in range(c)] for row in rows],dtype=int)
 aa=[0]*len(active)+[1];bb=([active[0]] if active else [])+[active[j]-active[j-1] for j in range(1,len(active))]+([-active[-1]] if active else [0])
 A=np.zeros((m+c,m*c),dtype=int)
 for i in range(m):A[i,i*c:(i+1)*c]=1
 for j in range(c):A[m+j,j::c]=1
 r0=[Q(1,m)]*m+list(map(Q,aa));r1=[Q(0)]*m+list(map(Q,bb))
 for l,r,ca,cb in reg['envelope']:
  l,r,ca,cb=map(Q,(l,r,ca,cb));mid=(l+r)/2
  endpointflows=[]
  for t in [l,r]:
   rhs=[a+b*t for a,b in zip(r0,r1)]
   sol=linprog(-reward.reshape(-1),A_eq=A,b_eq=list(map(float,rhs)),bounds=(0,None),method='highs');assert sol.success
   sup=[i for i,v in enumerate(sol.x) if v>1e-10]
   M=sp.Matrix(A[:,sup]);rr=sp.Matrix([sp.Rational(a.numerator,a.denominator) for a in rhs]);xx,par=M.gauss_jordan_solve(rr);assert not par
   xx=list(map(Q,xx));assert all(a>=0 for a in xx)
   flow=dict(zip(sup,xx));val=sum(int(reward.reshape(-1)[i])*a for i,a in flow.items());assert val==ca+cb*t,(t,val,ca+cb*t)
   endpointflows.append(flow)
  support=sorted(set(endpointflows[0])|set(endpointflows[1]));x0=[];x1=[]
  for i in support:
   fl=endpointflows[0].get(i,Q(0));fr=endpointflows[1].get(i,Q(0));slope=(fr-fl)/(r-l);x1.append(slope);x0.append(fl-slope*l)
  q0=sum(a*int(reward.reshape(-1)[i]) for i,a in zip(support,x0));q1=sum(b*int(reward.reshape(-1)[i]) for i,b in zip(support,x1));assert(q0,q1)==(ca,cb)
  cert.append({'interval':[str(l),str(r)],'active_thresholds':active,'support':support,'flow_constant':list(map(str,x0)),'flow_slope':list(map(str,x1)),'reward_constant':str(q0),'reward_slope':str(q1)})
  total+=2*q0*(r-l)+q1*(r*r-l*l)
assert total==Q(391,900)
(D/'EXACT_PRIMAL_OPTIMALITY.json').write_text(json.dumps({'status':'PASS','m':m,'tau_exact':str(total),'primal_certificates':cert},indent=2)+'\n')
print('PASS',len(cert),'exact primal affine pieces; tau=',total)
