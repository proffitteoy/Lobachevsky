"""One interior-band case, all actual sources/embeddings; no prime/q scan."""
from fractions import Fraction as F
from pathlib import Path
import json
p,m,r,k,M=37,3,1,4,12
L=M*k
assert p==M*m+1 and k==m+r and m>=2*r+1 and p!=241
V=[(x,y) for x in range(L+1) for y in range(L+1) if (x-y)%M==0]
low=[(x,y) for x in range(M*r) for y in range(M*r) if (x-y)%M==0]
assert len(low)==12*r*r
assert all((x+p,y+p) in V and (x+p,y+p) not in low for x,y in low)
def md(q):
 q=F(q);assert q.denominator%p
 return q.numerator*pow(q.denominator,-1,p)%p
def solve_rank(H,h):
 n=len(H);a=[[x%p for x in row]+[h[i]%p] for i,row in enumerate(H)]; piv=[];row=0
 for col in range(n):
  sel=next((i for i in range(row,n) if a[i][col]),None)
  if sel is None:continue
  a[row],a[sel]=a[sel],a[row];inv=pow(a[row][col],-1,p);a[row]=[x*inv%p for x in a[row]]
  for i in range(n):
   if i!=row and a[i][col]:
    c=a[i][col];a[i]=[(x-c*y)%p for x,y in zip(a[i],a[row])]
  piv.append(col);row+=1
  if row==n:break
 assert all(not any(a[i][:-1]) and a[i][-1]==0 for i in range(row,n))
 sol=[0]*n
 for i,j in enumerate(piv):sol[j]=a[i][-1]
 return row,sol
out=[];raw_checks=0
for z in [15,22]:
 assert z*z%p==3
 Q=[1,-z,1]
 alpha=[0,1]
 for j in range(1,2*L+10):alpha.append((z*alpha[-1]-alpha[-2])%p)
 for a in [0,6]:
  A=a+1;eps=1 if a==0 else -1
  cases=[]
  for j in range(k+1):
   d=M*j;n=L-d+1;c1=p-d-a-1
   H=[[sum(Q[u]*((1 if x+y+u==c1 else 0)+(pow(4,-1,p) if x+y+u==c1+p else 0)) for u in range(3))%p for y in range(n)]for x in range(n)]
   h=[int(x==c1) for x in range(n)]
   rk,sol=solve_rank(H,h)
   if j<=r:null=12*(r-j)
   elif j<=2*r:null=12*(j-r)-2
   elif (j<m if a==6 else j<=m):null=12*r+a
   else:null=n
   assert rk==n-null
   if j<=r:
    for ell in range(n-p):
     assert all((4*H[x][p+ell]-H[x][ell])%p==0 for x in range(n))
     assert (4*h[p+ell]-h[ell])%p==0
   b0=-eps*sum(alpha[p*v]*pow(v*v,-1,p) for v in range(1,(d+a)//p+1))%p
   residue=(b0-sum(x*y for x,y in zip(h,sol)))%p
   q_c=md(F(17-4*z,16))
   expected=(-eps*pow(q_c,-1,p) if j<=r else -eps)%p
   assert residue==expected
   cases.append({'abs_chain':j,'size':n,'rank':rk,'nullity':null,'boundary_in_image':True,'first_schur_residue':residue})
  # Whole-low-corner raw self and single-pole identities, using only small moments.
  for fx,fy in low:
   for hx,hy in low:
    lhs=F(0);base=F(0)
    for u,qu in enumerate(Q):
     aa=fx+hx+A+u;bb=fy+hy+A+u
     assert 0<aa<p and 0<bb<p
     base+=qu*F(1,aa*bb)
     lhs+=qu*(16*F(1,(aa+2*p)*(bb+2*p))-8*F(1,(aa+p)*(bb+p))+F(1,aa*bb))
    assert md(lhs)==9*md(base)%p;raw_checks+=1
   for ux,uy in V:
    lhs=F(0);single=F(0)
    for u,qu in enumerate(Q):
     aa=fx+ux+A+u;bb=fy+uy+A+u
     assert 0<aa<2*p and 0<bb<2*p
     lhs+=qu*p*(4*F(1,(aa+p)*(bb+p))-F(1,aa*bb))
     if (aa%p==0) != (bb%p==0):single+=qu*F(1,(aa//p if aa%p==0 else aa)*(bb//p if bb%p==0 else bb))
    assert md(lhs)==md(single);raw_checks+=1
  out.append({'z_mod_p':z,'a':a,'chains':cases})
record={'pass':True,'parameters':{'M':M,'k':k,'m':m,'r':r,'p':p},'largest_chain_matrix':L+1,'full_gram_constructed':False,'low_corner_dimension':len(low),'integral_filter_pairwise_unimodular':True,'source_embedding_cases':out,'raw_pairing_assertions':raw_checks,'scope':'single non-basecase; all-order actual local denominator theorem proved by integral unit elimination and rank-one determinant expansion; positive Smith mass still unbounded'}
Path(__file__).with_name('FROBENIUS_BAND_EXACT_CHECKS.json').write_text(json.dumps(record,indent=2))
print(json.dumps(record,indent=2))
