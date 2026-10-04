"""Exact short left-kernel certificates for the existing p29 endpoint only."""
from pathlib import Path
import importlib.util,json
path=Path(__file__).with_name('check_second_image_inert_endpoint.py')
spec=importlib.util.spec_from_file_location('second',path);x=importlib.util.module_from_spec(spec);spec.loader.exec_module(x)
p,M=x.p,x.mod;V,B=x.V,x.B;N=len(V);zero=x.zero

def elim(A,Y,mod):
 R=[[(int(i==j),0)for j in range(len(A))]for i in range(len(A))];n=len(A);r=0
 while r<n:
  ij=next(((i,j)for i in range(r,n)for j in range(r,n)if A[i][j][0]%p or A[i][j][1]%p),None)
  if ij is None:break
  i,j=ij
  for T in (A,Y,R):T[r],T[i]=T[i],T[r]
  for row in A:row[r],row[j]=row[j],row[r]
  iv=x.inv(A[r][r],mod)
  for T in(A,Y,R):T[r]=[x.mul(t,iv,mod)for t in T[r]]
  for i in range(r+1,n):
   c=A[i][r]
   if c==zero:continue
   for T in(A,Y,R):T[i]=[x.sub(a,x.mul(c,b,mod),mod)for a,b in zip(T[i],T[r])]
  r+=1
 return r,[row[r:]for row in A[r:]],Y[r:],R[r:]
def dot(a,b,mod):
 s=zero
 for aa,bb in zip(a,b):s=x.add(s,x.mul(aa,bb,mod),mod)
 return s
A0=[];Y0=[]
for u,v in V:
 row=[]
 for a,b in V:
  ds=[x.valentry(u+a+1+i,v+b+1+i)for i in range(3)]
  row.append(((ds[0]+ds[2])%M,-ds[1]%M))
 A0.append(row);Y0.append([(x.valentry(u+a+1,v+b+1),0)for a,b in B])
r0,G,Z,R1=elim([row[:]for row in A0],[row[:]for row in Y0],M)
G=[[(a//p%p,b//p%p)for a,b in row]for row in G];Z=[[(a//p%p,b//p%p)for a,b in row]for row in Z]
r1,H,W,R2=elim(G,Z,p)
cert=[]
for i,row in enumerate(W):
 if not any(c!=zero for c in row):continue
 v=[dot(R2[i],[rr[j]for rr in R1],M)for j in range(N)]
 assert all(dot(v,[rr[j]for rr in A0],M)==zero for j in range(N))
 cross=[dot(v,[rr[j]for rr in Y0],M)for j in range(len(B))]
 assert all(a%p==0 and b%p==0 for a,b in cross)
 reduced=[(a//p%p,b//p%p)for a,b in cross];assert reduced==row
 cert.append({'v_support':[{'monomial':V[j],'coefficient':v[j]}for j in range(N)if v[j]!=zero],
              'vA_mod_p_squared_is_zero':True,'vY_div_p_mod_p':reduced})
out={'p':p,'offset':1,'z_sign':1,'witness_count':len(cert),'rank_second_boundary':2,'certificates':cert}
Path(__file__).with_name('SECOND_IMAGE_INERT_WITNESS_CERTIFICATES.json').write_text(json.dumps(out,indent=2))
print(json.dumps({'witness_count':len(cert),'support_sizes':[len(c['v_support'])for c in cert],'all_original_moment_identities_verified':True}))
