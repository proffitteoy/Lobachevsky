#!/usr/bin/env python3
"""One fixed k=2,p=37 regression for the full-order formulas; no scans."""
import json
from pathlib import Path
M,k,p,z=12,2,37,15
L=M*k
assert z*z%p==3

def inv(x):return pow(x%p,-1,p)
def rank(a):
 a=[[v%p for v in row]for row in a];r=0
 for c in range(len(a[0]) if a else 0):
  piv=next((j for j in range(r,len(a)) if a[j][c]),None)
  if piv is None:continue
  a[r],a[piv]=a[piv],a[r];q=inv(a[r][c]);a[r]=[x*q%p for x in a[r]]
  for j in range(len(a)):
   if j!=r:
    q=a[j][c];a[j]=[(x-q*y)%p for x,y in zip(a[j],a[r])]
  r+=1
 return r

def matmul(a,b):return [[sum(x*y for x,y in zip(ar,bc))%p for bc in zip(*b)]for ar in a]
def transp(a):return list(map(list,zip(*a)))
def sub(a,b):return [[(x-y)%p for x,y in zip(ar,br)]for ar,br in zip(a,b)]
def run(A,z):
 Q=[1,-z,1]
 alpha=[0,1]
 for j in range(2*L+10):alpha.append((z*alpha[-1]-alpha[-2])%p)
 n=p-L-A-2
 V=[(M*max(j,0)+r,M*max(-j,0)+r,j,r) for j in range(-k,k+1) for r in range(L-M*abs(j)+1)]
 U=[v for v in V if min(v[:2])>=n]
 R=[v for v in V if min(v[:2])<n]
 B=[(0,0,0,0)]+[(M*j,0,j,0)for j in range(1,k+1)]+[(0,M*j,-j,0)for j in range(1,k+1)]
 R0=[v for v in R if v[0]==v[1] or (A==7 and min(v[:2])==0)]
 R1=[v for v in R if v not in R0]
 def layer(v,w,e,qs=None):
  if qs is None:qs=Q
  ans=0
  for s,q in enumerate(qs):
   f=A+v[0]+w[0]+s;g=A+v[1]+w[1]+s
   vp=(f%p==0)+(g%p==0)
   if vp==e:ans=(ans+q*inv(f//p if f%p==0 else f)*inv(g//p if g%p==0 else g))%p
  return ans
 # These matrices are literal successive pole coefficients, with no p-adic inference.
 K=[[layer(v,w,2)for w in U]for v in U]
 Ki=[]
 for v in U:
  row=[]
  for w in U:
   if v[2]!=-w[2]:row.append(0);continue
   m=L-M*abs(v[2]);t=m+n+1-v[3]-w[3]
   row.append(alpha[t] if t>=1 else 0)
  Ki.append(row)
 assert matmul(K,Ki)==[[int(i==j)for j in range(len(U))]for i in range(len(U))]
 G=[[layer(v,w,1)for w in R]for v in R]
 assert rank(G)==len(R1)
 for v in R0:
  assert all(layer(v,w,1)==0 for w in R)
 S=[[layer(v,w,1)for w in U]for v in R0]
 D00=[[layer(v,w,0)for w in R0]for v in R0]
 H=sub(D00,matmul(matmul(S,Ki),transp(S)))
 Y=[[layer(v,b,1,[1])for b in B]for v in U]
 E00=[[layer(v,b,0,[1])for b in B]for v in R0]
 Veff=sub(E00,matmul(matmul(S,Ki),Y))
 assert H==D00 and Veff==E00
 G1=[[layer(v,w,1)for w in R1]for v in R1]
 h=[[layer(v,b,1,[1])for b in B]for v in R1]
 Z1=[[int(A==1 and v[:2]==b[:2])for b in B]for v in R1]
 assert matmul(G1,Z1)==h
 D01=[[layer(v,w,0)for w in R1]for v in R0]
 Vfinal=sub(Veff,matmul(D01,Z1))
 pT=[[-x%p for x in row]for row in matmul(transp(h),Z1)]
 eps=1 if A==1 else -1
 for i,b in enumerate(B):
  for j,bb in enumerate(B):
   u=b[0]+bb[0];v=b[1]+bb[1]
   if u!=v:
    pT[i][j]=(pT[i][j]+eps*(int(v+A-1>=p)-int(u+A-1>=p))*inv(v-u))%p
 expected=[[0]*len(B)for b in B]
 for signstart in (1,k+1):
  for i in range(1,k+1):
   for j in range(1,k+1):
    r=(-int(i+j==k+1)+(inv(M*(i+j)) if i+j>=k+2 else 0))%p
    expected[signstart+i-1][signstart+j-1]=r if A==1 else -r%p
 assert pT==expected
 assert rank(H)==len(R0)
 assert rank(pT)==2*k
 return dict(A=A,z_mod_p=z,n=n,dimension=len(V),first_unit_dimension=len(U),first_radical_dimension=len(R),second_unit_dimension=len(R1),second_radical_dimension=len(R0),second_effective_rank=rank(H),second_effective_H=H,boundary_cross_after_first_elimination=Veff,final_radical_boundary_cross=Vfinal,actual_pT_residue=pT,response_integral=True,Etranspose_DinvE_integral=(A==7),D_local_Smith_exponents=[-2]*len(U)+[-1]*len(R1)+[0]*len(R0),second_radical_monomials=[[v[0],v[1]]for v in R0])
out={'scope':'One fixed M12,k2,p37 source pair; formulas proven separately for all k with p=12k+13 prime. No prime/k/source scan.', 'M':M,'k':k,'p':p,'z_mod_p':z,'sources':[run(A,zz)for zz in [15,22]for A in [1,7]]}
Path(__file__).with_name('UPPER_HALF_RADICAL_FIXED_CHECK.json').write_text(json.dumps(out,indent=2))
print(json.dumps([{'A':s['A'],'z':s['z_mod_p'],'unit_dimensions':[s['first_unit_dimension'],s['second_unit_dimension'],s['second_radical_dimension']],'H_rank':s['second_effective_rank'],'response_integral':s['response_integral'],'Etranspose_DinvE_integral':s['Etranspose_DinvE_integral']}for s in out['sources']],indent=2))
