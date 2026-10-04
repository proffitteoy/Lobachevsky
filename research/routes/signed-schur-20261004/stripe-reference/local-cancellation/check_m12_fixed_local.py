#!/usr/bin/env python3
"""Two predetermined small local certificates; no prime, k, or q scan."""
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
import json

P,N=7,60
MOD=P**N
# Unramified inert completion of Q(sqrt(3)) at 7, represented exactly mod 7^N.
def add(x,y):return ((x[0]+y[0])%MOD,(x[1]+y[1])%MOD)
def neg(x):return ((-x[0])%MOD,(-x[1])%MOD)
def sub(x,y):return add(x,neg(y))
def mul(x,y):return ((x[0]*y[0]+3*x[1]*y[1])%MOD,(x[0]*y[1]+x[1]*y[0])%MOD)
def scalar(x,n):return (x[0]*n%MOD,x[1]*n%MOD)
def inv(x):
 t=pow((x[0]*x[0]-3*x[1]*x[1])%MOD,-1,MOD)
 return (x[0]*t%MOD,-x[1]*t%MOD)
def rat(x):
 x=F(x);assert x.denominator%P
 return (x.numerator*pow(x.denominator,-1,MOD)%MOD,0)
def vpi(n):
 if not n:return N
 e=0
 while n%P==0:n//=P;e+=1
 return e
def vp(x):return min(vpi(x[0]),vpi(x[1]))
def detval(M):
 a=[row[:] for row in M];n=len(a);out=[]
 for i in range(n):
  v,r,c=min((vp(a[r][c]),r,c) for r in range(i,n) for c in range(i,n))
  assert v<N
  out.append(v);a[i],a[r]=a[r],a[i]
  for row in a:row[i],row[c]=row[c],row[i]
  pe=P**v;iv=inv((a[i][i][0]//pe,a[i][i][1]//pe))
  for r in range(i+1,n):
   assert a[r][i][0]%pe==a[r][i][1]%pe==0
   q=mul((a[r][i][0]//pe,a[r][i][1]//pe),iv)
   for c in range(i+1,n):a[r][c]=sub(a[r][c],mul(q,a[i][c]))
   a[r][i]=(0,0)
 return out

def solve_integral(M,B):
 global MOD
 original_mod=MOD
 a=[row[:] for row in M];b=[row[:] for row in B];n=len(a);cols=len(b[0]);perm=list(range(n));exps=[]
 for i in range(n):
  v,r,c=min((vp(a[r][c]),r,c) for r in range(i,n) for c in range(i,n))
  assert v<N
  exps.append(v);a[i],a[r]=a[r],a[i];b[i],b[r]=b[r],b[i]
  for row in a:row[i],row[c]=row[c],row[i]
  perm[i],perm[c]=perm[c],perm[i]
  pe=P**v;iv=inv((a[i][i][0]//pe,a[i][i][1]//pe))
  for r in range(i+1,n):
   q=mul((a[r][i][0]//pe,a[r][i][1]//pe),iv)
   for c in range(i+1,n):a[r][c]=sub(a[r][c],mul(q,a[i][c]))
   for c in range(cols):b[r][c]=sub(b[r][c],mul(q,b[i][c]))
   a[r][i]=(0,0)
 sol=[[(0,0)]*cols for _ in range(n)]
 for i in range(n-1,-1,-1):
  pe=P**exps[i]
  rr=[]
  for c in range(cols):
   y=b[i][c]
   for j in range(i+1,n):y=sub(y,mul(a[i][j],sol[j][c]))
   assert y[0]%pe==y[1]%pe==0, 'The internal response is not integral'
   rr.append((y[0]//pe,y[1]//pe))
  MOD//=pe
  iv=inv((a[i][i][0]//pe,a[i][i][1]//pe))
  sol[i]=[mul(y,iv) for y in rr]
 out=[None]*n
 for i,j in enumerate(perm):out[j]=sol[i]
 remaining_precision=MOD
 MOD=original_mod
 return out,remaining_precision

def pairadd(x,y):return(x[0]+y[0],x[1]+y[1])
def pairscale(x,t):return(x[0]*t,x[1]*t)
def scale_exact(x):
 x=pairscale(x,P*P)
 return add(rat(x[0]),mul((0,1),rat(x[1])))

def certificate(a):
 M,k,h=12,1,6;L=M*k;A=a+1;eps=1 if a==0 else -1
 V=[(M*max(j,0)+r,M*max(-j,0)+r) for j in range(-k,k+1) for r in range(L-M*abs(j)+1)]
 B=[(0,0),(M,0),(0,M)]
 alpha=[(0,0),(1,0)]
 for j in range(1,2*L+h+2):
  old,cur=alpha[-2:];alpha.append((3*cur[1]-old[0],cur[0]-old[1]))
 @lru_cache(None)
 def harmonic(n,r):
  ans=(F(0),F(0))
  for v in range(1,n+1):ans=pairadd(ans,pairscale(alpha[v],F(1,v**r)))
  return ans
 def finite(u,v):
  u+=a;v+=a
  if u==v:return pairscale(harmonic(u,2),-eps)
  return pairscale(pairadd(harmonic(v,1),pairscale(harmonic(u,1),-1)),F(eps,v-u))
 def d(u,v):return(F(1,(A+u)*(A+v))+F(1,(A+u+2)*(A+v+2)),-F(1,(A+u+1)*(A+v+1)))
 def e(u,v):return(F(1,(A+u)*(A+v)),F(0))
 D=[[scale_exact(d(u+x,v+y)) for x,y in V] for u,v in V]
 E=[[scale_exact(e(u+x,v+y)) for x,y in V] for u,v in B]
 C=[[scale_exact(finite(u+x,v+y)) for x,y in B] for u,v in B]
 FF=[cr+er for cr,er in zip(C,E)]+[[E[j][i] for j in range(3)]+dr for i,dr in enumerate(D)]
 dp,fp=detval(D),detval(FF)
 solution,remaining_precision=solve_integral(D,[[E[j][i] for j in range(3)] for i in range(len(V))])
 residue=[]
 for i in range(3):
  row=[]
  for j in range(3):
   y=C[i][j]
   for v in range(len(V)):y=sub(y,mul(E[i][v],solution[v][j]))
   row.append([y[0]%P,y[1]%P])
  residue.append(row)
 assert remaining_precision%P==0
 return dict(residue_p2T_mod_p=residue,response_integral=True,remaining_precision_exponent=vpi(remaining_precision),M=M,k=k,a=a,p=P,precision=N,dimension=len(V),D_pivots=dp,F_pivots=fp,b_valuation=sum(fp)-sum(dp)-6,D_residue_rank=dp.count(0),F_residue_rank=fp.count(0))

# A single independently fixed one-kick block from the all-order proposition.
def one_kick_check():
 p,d,L=23,12,24
 ans=[]
 for a in (0,6):
  A=a+1;c=p-d-A;m=L-d
  assert d+a<p<=L+A and 2*L-d+A+2<2*p
  # Work at sqrt(3)=7 modulo 23; 7^2=3 modulo 23.
  z=7;alpha=[0,1]
  for r in range(c+1):alpha.append((z*alpha[-1]-alpha[-2])%p)
  vec=alpha[1:c+2]
  K=[[((1 if r+s==c else 0)-z*(1 if r+s==c-1 else 0)+(1 if r+s==c-2 else 0))%p for s in range(c+1)] for r in range(c+1)]
  prod=[sum(x*y for x,y in zip(row,vec))%p for row in K]
  assert prod==[0]*c+[1]
  eps=1 if a==0 else -1
  ap=[0,1]
  for r in range(p):ap.append((z*ap[-1]-ap[-2])%p)
  assert vec[-1]==eps*ap[p]%p
  ans.append(dict(a=a,c=c,m=m,unit_block_size=c+1,remaining_chain_radical=m-c,schur_residue=(-vec[-1])%p))
 return dict(M=12,k=2,p=p,z_mod_p=z,d=d,blocks=ans)

out={'scope':'Fixed M12 k1 p7 actual stripe source checks and one fixed p23 one-kick identity. No asymptotic inference.', 'source_checks':[certificate(0),certificate(6)],'one_kick_check':one_kick_check()}
expected_residues=[[[[2,2],[0,0],[0,0]],[[0,0],[0,0],[1,0]],[[0,0],[1,0],[0,0]]],[[[5,5],[0,0],[0,0]],[[0,0],[0,0],[6,2]],[[0,0],[6,2],[0,0]]]]
for cert,expected in zip(out['source_checks'],expected_residues):
 assert cert['residue_p2T_mod_p']==expected
 assert cert['b_valuation']==-6
# For every residue vector (q1,q5), the coefficient maps for c and the two
# mixed-sign expressions e are invertible. This proves the claim uniformly,
# without enumerating q or constructing another full matrix.
coefficient_matrices=[[[2,2],[2,-2]],[[1,1],[0,2]],[[1,1],[-2,0]]]
coefficient_determinants=[(a[0][0]*a[1][1]-a[0][1]*a[1][0])%P for a in coefficient_matrices]
assert all(coefficient_determinants)
out['joint_mixed_sign_result']={'hypothesis':'q1*q5<0 and gcd(q1,q5)=1','b_valuation':-6,'coefficient_map_determinants_mod7':coefficient_determinants,'q_scan_performed':False}
Path(__file__).with_name('m12_fixed_local_certificates.json').write_text(json.dumps(out,indent=2))
print(json.dumps(out,indent=2))
