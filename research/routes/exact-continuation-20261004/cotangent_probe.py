from math import gcd
from fractions import Fraction as F
from functools import lru_cache
import sympy as sp
import argparse,json,time

def apply_inverse(rows,p,N):
 """Solve g(a)-g(pa)/p=f(a) exactly by each finite multiplication orbit."""
 width=len(rows[0]);out=[]
 for a in range(N):
  orbit=[];seen={};u=a
  while u not in seen:
   seen[u]=len(orbit);orbit.append(u);u=p*u%N
  start=seen[u];period=len(orbit)-start
  value=[F(0)]*width
  for j,u in enumerate(orbit):
   coeff=F(1,p**j)
   if j>=start:coeff/=1-F(1,p**period)
   for i,x in enumerate(rows[u]):
    if x:value[i]+=coeff*x
  out.append(value)
 return out

def odd_matrix(M):
 if M<3 or M%2==0:raise ValueError("M must be odd and at least 3")
 units=[a for a in range(1,(M+1)//2) if gcd(a,M)==1]
 H=[[F(0)]*len(units) for _ in range(M)]
 for col,a in enumerate(units):
  for j,v in ((1,2),(-1,2),(3,-3),(-3,-3),(5,1),(-5,1)):
   H[(a+j)%M][col]+=v;H[(-a+j)%M][col]-=v
 for p in sp.factorint(M):H=apply_inverse(H,int(p),M)
 return sp.Matrix([H[a] for a in units])
if __name__=='__main__':
 ap=argparse.ArgumentParser()
 ap.add_argument('--moduli',default='3,5,7,9,15,21,25,33,35,45,55,63,75,77,105,165')
 ap.add_argument('--out',default='cotangent_probe.json')
 args=ap.parse_args();rows=[]
 for M in map(int,args.moduli.split(',')):
  started=time.perf_counter();K=odd_matrix(M);d=K.det(method='domain-ge')
  result={'M':M,'rank':K.rows if d else K.rank(),'dim':K.rows,'det':str(d),'seconds':time.perf_counter()-started}
  rows.append(result);print(result,flush=True)
 with open(args.out,'w',encoding='utf-8')as f:json.dump(rows,f,indent=2)
