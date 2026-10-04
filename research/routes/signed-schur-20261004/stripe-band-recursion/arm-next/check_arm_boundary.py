from pathlib import Path
import json
from math import comb
p=61;m=5;r=1;k=m+r;L=12*k;z=8
records=[]
assert z*z%p==3
Q=[1,-z,1]
def inv(x):return pow(x%p,-1,p)
def leadD(f,g,A):
 return sum(qu*inv((aa//p)*(bb//p)) for u,qu in enumerate(Q) if (aa:=f[0]+g[0]+A+u)%p==0 and (bb:=f[1]+g[1]+A+u)%p==0)%p

def poleD(f,g,A):
 ans=0
 for u,qu in enumerate(Q):
  aa=f[0]+g[0]+A+u;bb=f[1]+g[1]+A+u
  if (aa%p==0) != (bb%p==0):ans+=qu*inv((aa//p if aa%p==0 else aa)*(bb//p if bb%p==0 else bb))
 return ans%p

def poleE(f,g,A):
 aa=f[0]+g[0]+A;bb=f[1]+g[1]+A
 assert not (aa%p==0 and bb%p==0)
 return inv((aa//p if aa%p==0 else aa)*(bb//p if bb%p==0 else bb)) if (aa%p==0)!=(bb%p==0) else 0

def solve(H,h):
 n=len(H);R=[row[:]+[h[i]]for i,row in enumerate(H)]
 for j in range(n):
  ss=next(i for i in range(j,n)if R[i][j]);R[j],R[ss]=R[ss],R[j];v=inv(R[j][j]);R[j]=[x*v%p for x in R[j]]
  for i in range(n):
   if i!=j:
    v=R[i][j];R[i]=[(x-v*y)%p for x,y in zip(R[i],R[j])]
 return [row[-1]for row in R]

def mono(j,b):return (b+12*max(j,0),b+12*max(-j,0))
for a in [0,6]:
 A=a+1;Y={}
 for ell in range(-k,k+1):
  d=12*abs(ell);n=L-d+1
  U=list(range(p))if abs(ell)<=r else [b for b in range(n)if b<=p-d-A or b>=p-12*r-A-1]
  H=[[leadD(mono(ell,b),mono(-ell,c),A)for c in U]for b in U]
  h=[int(b==p-d-A)for b in U]
  y=solve(H,h)if U else[]
  Y[ell]=[(mono(ell,b),coef)for b,coef in zip(U,y)if coef]
 print('a',a)
 for j in range(2*r+1,m):
  print('chain',j)
  for b in range(12*r+a):
   f=mono(j,p-12*j-a+b)
   eff=[(ell,(poleE(f,mono(ell,0),A)-sum(c*poleD(f,g,A)for g,c in Y[ell]))%p)for ell in range(-k,k+1)]
   eff=[x for x in eff if x[1]]
   if eff:print(' b',b,eff)
 R=[]
 for j in range(-k,k+1):
  if abs(j)<=r:continue
  d=12*abs(j);n=L-d+1
  for b in range(n):
   if not (b<=p-d-A or b>=p-12*r-A-1):R.append((j,b,mono(j,b)))
 G=[[poleD(f,g,A)for _,__,g in R]for _,__,f in R]
 B=[[(poleE(f,mono(ell,0),A)-sum(c*poleD(f,g,A)for g,c in Y[ell]))%p for ell in range(-k,k+1)]for _,__,f in R]
 N=len(R);Mat=[G[i]+B[i]for i in range(N)]; piv=[];ii=0
 for col in range(N):
  ss=next((i for i in range(ii,N)if Mat[i][col]),None)
  if ss is None:continue
  Mat[ii],Mat[ss]=Mat[ss],Mat[ii];v=inv(Mat[ii][col]);Mat[ii]=[x*v%p for x in Mat[ii]]
  for i in range(N):
   if i!=ii:
    v=Mat[i][col]
    if v:Mat[i]=[(x-v*y)%p for x,y in zip(Mat[i],Mat[ii])]
  piv.append(col);ii+=1
 bad=[i for i in range(ii,N)if any(Mat[i][N:])]
 print('ARM TOTAL',N,'rank',ii,'null',N-ii,'boundary image',not bad)
 records.append({'a':a,'arm_dimension':N,'rank':ii,'nullity':N-ii,'all_boundary_in_image':not bad})
 if bad:print('bad columns',[(c-k,sum(bool(Mat[i][N+c])for i in bad))for c in range(2*k+1)if any(Mat[i][N+c]for i in bad)])
 assert not bad
 # Independent check of the A7 filtered low-six sector, same single case.
 if a==6:
  beta=[]
  for q in range(r+1):
   v=(-1)**q*comb(r,q)
   for hh in range(1,r+1):v=v*(12*(q+hh)-1)*inv(12*hh-1)%p
   beta.append(v%p)
  sigma=sum(beta[q]*inv(12*q-1)for q in range(r+1))%p
  assert all(sum(beta[q]*inv(12*(q+hh)-1)for q in range(r+1))%p==0 for hh in range(1,r+1))
  vv=lambda j,b:mono(j,p-12*j-a+b)
  filtered=[(j,b)for j in range(2*r+1,m-r)for b in range(6)]
  high=[(j,b)for j in range(2*r+1,m)for b in range(6,12*r+6)]
  checks=0
  for j,b in filtered:
   for ell,c in high:
    assert sum(beta[q]*poleD(vv(j+q,b+12*q),vv(ell,c),A)for q in range(r+1))%p==0
    checks+=1
   for ell,c in filtered:
    val=sum(beta[q]*beta[qq]*poleD(vv(j+q,b+12*q),vv(ell+qq,c+12*qq),A)for q in range(r+1)for qq in range(r+1))%p
    ka=sum(qu for u,qu in enumerate(Q)if b+c+u==5)
    kp=sum(qu for u,qu in enumerate(Q)if b+c+u==4)
    expected=(-inv(24*(j+ell))*ka+sigma*int(j+ell==m)*kp)%p
    assert val==expected
    checks+=1
  records[-1]['beta_lift_assertions']=checks
  records[-1]['beta_mod_p']=beta
  records[-1]['sigma_mod_p']=sigma
Path(__file__).with_name('ARM_SINGLE_CASE_CHECK.json').write_text(json.dumps({'pass':True,'parameters':{'p':p,'m':m,'r':r,'k':k,'z':z},'cases':records,'scope':'One r1 case only; all actual arm and boundary coordinates; no prime scan; no higher Smith or height assertion'},indent=2))
