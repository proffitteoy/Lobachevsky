"""Independent original-chord, non-centered coefficient audit; no Cauchy input."""
from math import comb, factorial
from functools import lru_cache
p=41; L=4; a=2; D=3; J=6
assert 2*a*(J+D)<p<=2*a*J+2*(a+1)*D and 2*J>=(L-1)*D
assert 4*(J+D)<p and (D+1)%a==0
inds=[(i,j) for j in range(D+1) for i in range(D+1)]
Zinds=[(i,j) for i,j in inds if i+a*j<=7]
def mul(A,B):
 C=[0]*(len(A)+len(B)-1)
 for i,x in enumerate(A):
  for j,y in enumerate(B): C[i+j]=(C[i+j]+x*y)%p
 return C
def power(A,n):
 B=[1]
 while n:
  if n&1:B=mul(B,A)
  A=mul(A,A);n//=2
 return B
@lru_cache(None)
def boundary(h,n):
 ans=0
 for root in [17,24]:
  assert root*root%p==2
  alpha=(2-root)%p;rho=(3+2*root)%p
  R=[1,-alpha%p,alpha]
  S=R[:];S[0]=(S[0]-rho)%p
  P=[4*x%p for x in mul(S,S)]
  H=mul(power(R,h),power(P,n))
  assert len(H)-1<=2*p-2
  ans+=(H[p-1] if len(H)>p-1 else 0)
 return ans%p
@lru_cache(None)
def U(h,n):
 hs=p-a*n;t=2*n;r=hs-h
 assert 1<=r<=hs<=t<p
 # Closed rational Pearson solution, using complete boundary and edge residue.
 ar=(-1)**(r-1)*factorial(r-1)*factorial(t-r)*pow(factorial(t),-1,p)%p
 val=-comb(t,n)*ar
 for ss in range(1,r+1):
  coeff=(-1)**(r-ss)*factorial(r-1)*factorial(t-r)*pow(2*factorial(ss-1)*factorial(t-ss+1),-1,p)
  val+=coeff*boundary(hs-ss,n)
 return val%p

def rref(A):
 A=[r[:] for r in A]; piv=[]; row=0
 for col in range(len(A[0])):
  rr=next((rr for rr in range(row,len(A)) if A[rr][col]%p),None)
  if rr is None:continue
  A[row],A[rr]=A[rr],A[row]
  iv=pow(A[row][col],-1,p);A[row]=[x*iv%p for x in A[row]]
  for rr in range(len(A)):
   if rr!=row:
    c=A[rr][col];A[rr]=[(x-c*y)%p for x,y in zip(A[rr],A[row])]
  piv.append(col);row+=1
  if row==len(A):break
 return A,piv

def determinant(A):
 A=[r[:] for r in A];d=1
 for col in range(len(A)):
  rr=next((r for r in range(col,len(A)) if A[r][col]%p),None)
  if rr is None:return 0
  if rr!=col:A[col],A[rr]=A[rr],A[col];d=-d
  v=A[col][col];d=d*v%p;iv=pow(v,-1,p)
  for r in range(col+1,len(A)):
   c=A[r][col]*iv%p
   A[r]=[(x-c*y)%p for x,y in zip(A[r],A[col])]
 return d%p
B=[[comb(2*(2*J+j+l),2*J+j+l)*comb(L*(2*J+j+l)+i+k,2*(2*J+j+l))%p for k,l in inds]for i,j in inds]
assert len(rref(B)[1])==2
assert len(Zinds)==14
for ij in Zinds:assert all(v==0 for v in B[inds.index(ij)])
C=[[U(i+k,2*J+j+l)for k,l in Zinds]for i,j in Zinds]
RR,piv=rref(C);assert len(piv)==13
free=next(c for c in range(14)if c not in piv)
z=[0]*14;z[free]=1
for r,c in enumerate(piv):z[c]=-RR[r][free]%p
assert all(sum(x*y for x,y in zip(row,z))%p==0 for row in C)
minor=next((k,determinant([[C[i][j]for j in range(14)if j!=k]for i in range(14)if i!=k]))for k in range(14)if determinant([[C[i][j]for j in range(14)if j!=k]for i in range(14)if i!=k]))
print('Z order:',Zinds)
print('A1:');print('\n'.join(str(row)for row in C))
print('kernel:',z,'deleted principal index / det:',minor)
print('PASS: rank B=2; complete original A1 rank=13 of 14; both original primitive chords included')
