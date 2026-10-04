"""One exact check of the derived A1 boundary-support formula, e7 p67 r2.
No prime sweep. Arithmetic in F_p[z]/(z²-3), using actual pole forms.
"""
import numpy as np,json
from pathlib import Path
p=67;r=2;m=5;k=m+r;L=12*k;R=L-p
assert p>2*R+9 and p%12==7
zero=(0,0)
def add(a,b):return((a[0]+b[0])%p,(a[1]+b[1])%p)
def neg(a):return(-a[0]%p,-a[1]%p)
def mul(a,b):return((a[0]*b[0]+3*a[1]*b[1])%p,(a[0]*b[1]+a[1]*b[0])%p)
def inv(a):
 v=pow(int((a[0]*a[0]-3*a[1]*a[1])%p),-1,p);return(a[0]*v%p,-a[1]*v%p)
def div(a,b):return mul(a,inv(b))
def scale(a,b):return(a[0]*b%p,a[1]*b%p)
Q=[(1,0),(0,-1),(1,0)]
def mono(j,b):return(b+12*max(j,0),b+12*max(-j,0))
def pole(f,g,A,weighted=True):
 out=zero
 for u,qu in enumerate(Q if weighted else[(1,0)]):
  aa=f[0]+g[0]+A+u;bb=f[1]+g[1]+A+u
  if (aa%p==0)!=(bb%p==0):
   vv=pow(((aa//p if aa%p==0 else aa)*(bb//p if bb%p==0 else bb))%p,-1,p)
   out=add(out,scale(qu,vv))
 return out
alpha=[(1,0),(0,1)]
for n in range(2,p+1):alpha.append(add(mul((0,1),alpha[-1]),neg(alpha[-2])))
c=pow(4,-1,p)
a11=add((1,0),neg(scale(alpha[p],c)));a12=neg(scale(alpha[p-1],c));a21=scale(alpha[p-1],c);a22=add((1,0),scale(alpha[p-2],c))
det=add(mul(a11,a22),neg(mul(a12,a21)));aa=div(a22,det);bb=div(neg(a21),det)
central=[add(mul(alpha[n],aa),mul(alpha[n-1],bb)if n else zero)for n in range(p)]
def eliminate(Mat,limit):
 Mat=np.array(Mat,dtype=np.int64); n=len(Mat);i=0
 for col in range(limit):
  valid=np.nonzero(np.any(Mat[i:,col,:]!=0,axis=1))[0]
  if len(valid)==0:continue
  j=i+valid[0];Mat[[i,j]]=Mat[[j,i]];iv=inv(Mat[i,col]);u=Mat[i,:,0].copy();v=Mat[i,:,1].copy();Mat[i,:,0]=(u*iv[0]+3*v*iv[1])%p;Mat[i,:,1]=(u*iv[1]+v*iv[0])%p
  cs=Mat[i+1:,col,0].copy()[:,None];ds=Mat[i+1:,col,1].copy()[:,None]
  Mat[i+1:,:,0]=(Mat[i+1:,:,0]-cs*Mat[i,:,0]-3*ds*Mat[i,:,1])%p
  Mat[i+1:,:,1]=(Mat[i+1:,:,1]-cs*Mat[i,:,1]-ds*Mat[i,:,0])%p
  i+=1
  if i==n:break
 return i,Mat[i:]
cases=[]
for A in(1,7):
 arms=[];resp={};boundary=[mono(j,0)for j in range(-k,k+1)]
 for j in range(-k,k+1):
  d=12*abs(j);n=L-d+1
  if d<=R+1:resp[j]=[(mono(j,n),v)for n,v in enumerate(central)if v!=zero]
  else:
   cc=p-d-A;resp[j]=[(mono(j,n),alpha[n])for n in range(max(0,cc+1))if alpha[n]!=zero]
   for n in range(L-d+1):
    if cc<n<p-R-A-2:arms.append((j,n,mono(j,n)))
 G=[[pole(f,g,A)for _,__,g in arms]for _,__,f in arms]
 B=[]
 for _,__,f in arms:
  row=[]
  for ell,b in zip(range(-k,k+1),boundary):
   v=pole(f,b,A,False)
   for g,c0 in resp[ell]:v=add(v,neg(mul(c0,pole(f,g,A))))
   row.append(v)
  B.append(row)
 N=len(arms);rank,rem=eliminate([G[i]+B[i]for i in range(N)],N)
 boundary_res=rem[:,N:,:];brank,_=eliminate(boundary_res,2*k+1)
 columns=[j-k for j in range(2*k+1)if np.any(boundary_res[:,j,:]!=0)]
 cases.append(dict(A=A,arms=N,rank=rank,nullity=N-rank,boundary_rank=brank,nonzero_boundary_columns=columns))
 print(cases[-1],flush=True)
out=dict(p=p,k=k,r=r,L=L,prime_scan=False,proposed_formula='A1 residual boundary supported only on chains plus or minus r',cases=cases)
Path(__file__).with_name('INERT_E7_FORMULA_CHECK.json').write_text(json.dumps(out,indent=2))
