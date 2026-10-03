#!/usr/bin/env python3
"""Bounded exact ideal-content diagnostics for the unchanged full Rodrigues sum.
No asymptotic inference. Both HNF ideals retain every splitting/ramified branch.
"""
import json,sys,time,math,hashlib,argparse
from pathlib import Path
from itertools import product
import sympy as s
from sympy.matrices.normalforms import hermite_normal_form
ROOT=Path(__file__).resolve().parent; CORE=ROOT/'inputs/core.py'
sys.path.insert(0,str(CORE.parent))
from core import Field

def setup(M):
 C=Field(M); mult=[C.mulmat(t)for t in C.pows]
 # q basis -> U(k) exact integral coefficient tensor
 U=[[[int(v)for v in C.cs(C.u(a*k))]for k in range(M)]for a in C.I]
 return C,mult,U

def basis_numerators(C,U,m):
 T=4*C.h*m+C.r;weights=[math.comb(3*m,j)*math.comb(4*m+j,3*m)for j in range(3*m+1)];A=sum(weights);W=[0]*(3*m+2)
 for j in range(3*m,-1,-1):W[j]=W[j+1]+weights[j]
 L=math.lcm(*range(1,T+1));D=L*L;S=[0]*C.M
 for k in range(1,T+1):
  J=max(0,(k-C.r+C.h-1)//C.h-m);S[k%C.M]+=W[J]*(D//(k*k))
 V=[[sum(S[k]*U[a][k][j]for k in range(C.M))for j in range(C.r)]for a in range(C.r)]
 return A,D,V

def content(C,mult,A,D,base,q):
 v=[sum(q[a]*base[a][j]for a in range(C.r))for j in range(C.r)]
 if not any(v):return None
 V=sum((v[j]*mult[j]for j in range(C.r)),s.zeros(C.r))
 g0=abs(int(hermite_normal_form((D*s.eye(C.r)).row_join(V)).det()));g1=abs(int(hermite_normal_form((A*D*s.eye(C.r)).row_join(V)).det()))
 assert g1%g0==0;Cm=g1//g0;assert A**C.r%Cm==0
 dB=D**C.r//g0;db=dB*A**C.r//Cm
 return Cm,dB,db,v

def directions(r):
 Q=[[1]+[0]*(r-1),[1 if j%2==0 else -1 for j in range(r)],[1 if j%2==0 else -2 for j in range(r)]]
 if r<=3:
  Q+= [list(q)for q in product(range(-2,3),repeat=r)if q[0]>0 and math.gcd(*q)==1]
 return sorted({tuple(q)for q in Q if any(q)})
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--max-m',type=int,default=20);ap.add_argument('--conductors',default='8,10,12,14,16,18,20,24');args=ap.parse_args();rows=[];start=time.time();assertions=0
 for M in map(int,args.conductors.split(',')):
  C,mult,U=setup(M);qs=directions(C.r)
  for m in range(1,args.max_m+1):
   A,D,base=basis_numerators(C,U,m)
   for q in qs:
    ans=content(C,mult,A,D,base,q)
    if ans is None:continue
    cm,dB,db,v=ans;assertions+=2;rem=cm
    for p in s.factorint(M):
     while rem%p==0:rem//=p
    row={'M':M,'q':q,'m':m,'A':str(A),'C_m':str(cm),'C_m_away_from_conductor':str(rem),'dB':str(dB),'db':str(db),'logC_over_m':math.log(cm)/m,'net_cancellation_over_m':(math.log(cm)-math.log(dB))/m}
    rows.append(row)
    if rem>1:print('outside conductor',M,q,m,'C',cm,'residual',rem,flush=True)
   if m%5==0:print('progress',M,m,'cases',len(rows),'seconds',round(time.time()-start,2),flush=True)
 out={'status':'bounded_exact_diagnostic','max_m':args.max_m,'conductors':args.conductors,'configurations':len(rows),'ideal_divisibility_assertions':assertions,'scope':'No asymptotic bound or nonvanishing is inferred from this finite scan. Original A, full cutoff, actual integral basis and both HNF ideals are retained.','field_source_sha256':hashlib.sha256(CORE.read_bytes()).hexdigest(),'rows':rows}
 (ROOT/'exact-content-scan.json').write_text(json.dumps(out,indent=2));print('DONE',len(rows),'seconds',time.time()-start)
if __name__=='__main__':main()
