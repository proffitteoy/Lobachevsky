"""One existing inert endpoint, actual p^2 D and p^2 E modulo p^2.
Tests the second image condition only; this finite check is not its general proof.
"""
from pathlib import Path
import json
p,k,L=29,3,36; mod=p*p; zero=(0,0)
V=[(12*max(j,0)+a,12*max(-j,0)+a) for j in range(-k,k+1) for a in range(L-12*abs(j)+1)]
B=[(12*max(j,0),12*max(-j,0)) for j in range(-k,k+1)]
def add(a,b,M): return ((a[0]+b[0])%M,(a[1]+b[1])%M)
def sub(a,b,M): return ((a[0]-b[0])%M,(a[1]-b[1])%M)
def mul(a,b,M): return ((a[0]*b[0]+3*a[1]*b[1])%M,(a[0]*b[1]+a[1]*b[0])%M)
def inv(a,M):
 t=pow((a[0]*a[0]-3*a[1]*a[1])%M,-1,M)
 return(a[0]*t%M,-a[1]*t%M)
def valentry(a,b):
 den=a*b;v=0
 while den%p==0:den//=p;v+=1
 assert v<=2
 return pow(p,2-v)*pow(den,-1,mod)%mod

def eliminate(A,Y,M):
 n=len(A);r=0
 while r<n:
  ij=next(((i,j)for i in range(r,n)for j in range(r,n) if A[i][j][0]%p or A[i][j][1]%p),None)
  if ij is None:break
  i,j=ij;A[r],A[i]=A[i],A[r];Y[r],Y[i]=Y[i],Y[r]
  for row in A:row[r],row[j]=row[j],row[r]
  iv=inv(A[r][r],M)
  A[r]=[mul(x,iv,M)for x in A[r]];Y[r]=[mul(x,iv,M)for x in Y[r]]
  for i in range(r+1,n):
   c=A[i][r]
   if c==zero:continue
   for j in range(r,n):A[i][j]=sub(A[i][j],mul(c,A[r][j],M),M)
   Y[i]=[sub(a,mul(c,b,M),M)for a,b in zip(Y[i],Y[r])]
  r+=1
 return r,[row[r:]for row in A[r:]],Y[r:]
def run(offset,zsign):
 A=[];Y=[]
 for u,v in V:
  row=[]
  for a,b in V:
   ds=[valentry(u+a+offset+i,v+b+offset+i)for i in range(3)]
   row.append(((ds[0]+ds[2])%mod,-zsign*ds[1]%mod))
  A.append(row);Y.append([(valentry(u+a+offset,v+b+offset),0)for a,b in B])
 r0,G,Z=eliminate(A,Y,mod)
 assert all(x%p==0 for row in G+Z for pair in row for x in pair)
 G=[[(x//p%p,y//p%p)for x,y in row]for row in G]
 Z=[[(x//p%p,y//p%p)for x,y in row]for row in Z]
 r1,H,W=eliminate(G,Z,p)
 nonzero=[(i,j,w)for i,row in enumerate(W)for j,w in enumerate(row)if w!=zero]
 return{'offset':offset,'z_sign':zsign,'first_unit_rank':r0,'second_unit_rank':r1,'second_radical_dimension':len(H),'second_boundary_nonzero_entries':nonzero,'second_image_holds':not nonzero}
out={'parameters':{'p':p,'k':k,'L':L,'residue_degree':2},'actual_dimension':len(V),'actual_Gram_built_modulo_p_squared':True,'prime_scan':False,'cases':[run(A,z)for A in(1,7)for z in(1,-1)],'scope':'One endpoint consistency check, no general second-image theorem'}
Path(__file__).with_name('SECOND_IMAGE_INERT_ENDPOINT_CHECKS.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
