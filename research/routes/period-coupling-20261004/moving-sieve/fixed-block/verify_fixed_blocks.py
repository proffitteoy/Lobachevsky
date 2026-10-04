"""Small exact finite-field checks. No floating point, no original-period claim."""
import json
import sympy as sp
from kernel_formula import kern

X=[tuple(int(i==j) for j in range(7)) for i in range(7)]
for t in range(7,48): X.append(tuple(-X[t-3][j]-X[t-4][j]-X[t-7][j] for j in range(7)))
assert all(X[t+24]==X[t] for t in range(24))
def x(t): return X[t%24]
def g(d,n): return 0 if n%d else -((-1)**((n//d)%2))
def f(d,n): return 0 if n<d or n%d else (-1)**((n//d-1)%2)
def eye(n): return [[int(i==j) for j in range(n)] for i in range(n)]
def trans(A):return list(map(list,zip(*A)))
def mul(A,B,q):
 C=trans(B)
 return [[sum(a*b for a,b in zip(row,col))%q for col in C] for row in A]
def det(A,q):
 A=[[v%q for v in row] for row in A]; ans=1;n=len(A)
 for i in range(n):
  j=next((j for j in range(i,n) if A[j][i]),None)
  if j is None:return 0
  if j!=i:A[i],A[j]=A[j],A[i];ans=-ans
  pivot=A[i][i];ans=ans*pivot%q;iv=pow(pivot,-1,q)
  for j in range(i+1,n):
   z=A[j][i]*iv%q
   if z:
    for k in range(i+1,n): A[j][k]=(A[j][k]-z*A[i][k])%q
  # Entries left of current pivot no longer used.
 return ans%q
def inv(A,q):
 n=len(A);A=[[v%q for v in row]+e for row,e in zip(A,eye(n))]
 for i in range(n):
  j=next((j for j in range(i,n) if A[j][i]),None)
  if j is None:raise ValueError('singular')
  A[i],A[j]=A[j],A[i];v=pow(A[i][i],-1,q)
  A[i]=[(v*z)%q for z in A[i]]
  for j in range(n):
   if j!=i:
    v=A[j][i]
    A[j]=[(a-v*b)%q for a,b in zip(A[j],A[i])]
 return [row[n:] for row in A]
def ainv_z(Z,p,k,q):
 n=len(Z)
 return [[sum(k**b*Z[t+b*p][j] for b in range(3) if t+b*p<n)%q for j in range(len(Z[0]))] for t in range(n)]

def verify(p,k,q,full_det=True):
 c=1 if p%4==1 else -1;d=1 if p%3==1 else -1
 a=3*p*p;L=3*p;s=a+1
 h=lambda n:c*g(3,n)-k*d*g(4,n)
 h0=lambda n:g(3,n)-k*g(4,n)
 w=lambda n:[h0(3-j+n) for j in range(7)]
 K=[[(int(t==u)-k*int(u-t==p)+p*p*h(3*p-t+u))%q for u in range(L)] for t in range(L)]
 W=[[h(3*p-j+u)%q for u in range(L)] for j in range(7)]
 XX=[list(x(t)) for t in range(L)]
 G=mul(W,ainv_z(XX,p,k,q),q)
 H=[[(int(i==j)+p*p*G[i][j])%q for j in range(7)] for i in range(7)]
 delta=det(K,q)
 assert det(H,q)==delta
 # Verify fixed-residue polynomial kernel without evaluating any large determinant.
 symbolic=kern(p%24,k).subs({sp.Symbol('p'):p})
 assert all(int(symbolic[i,j])%q==H[i][j] for i in range(7) for j in range(7))
 b=[[p*p*h(6*p-t)-k*int(t==2*p)-int(t==0)] for t in range(L)]
 v=[[p*p*h(t)+(p*p*(c-k*d)+p**4*(1-k))*int(t==0) for t in range(L)]]
 z=1+c*p*p;xs=list(x(3));ws=w(3)
 order=[r+p*t for r in range(p) for t in range(L)]+[a]
 # Entry-wise check covers J direction and every boundary, not just determinant.
 for ii,i in enumerate(order):
  for jj,j in enumerate(order):
   n=a-i+j
   true=f(3*p*p,n)-k*f(4*p*p,n)+p*p*(c*f(3*p,n)-k*d*f(4*p,n))+p**4*(f(3,n)-k*f(4,n))
   low=p**4*sum(xx*ww for xx,ww in zip(x(i),w(j)))
   if ii==p*L and jj==p*L:base=z
   elif ii==p*L:base=v[0][jj%L] if jj//L==0 else 0
   elif jj==p*L:base=b[ii%L][0] if ii//L==0 else 0
   else:base=K[ii%L][jj%L] if ii//L==jj//L else 0
   assert (true-base-low)%q==0,(p,k,ii,jj)
 if not delta:return {'p':p,'kappa':k,'field':q,'entry_check':True,'delta':0}
 ki=inv(K,q);hi=inv(H,q)
 def contraction(V,Z):
  # Check adjugate/Woodbury form (7) against direct small K inverse.
  lhs=mul(V,mul(ki,Z,q),q)
  t1=mul(V,ainv_z(Z,p,k,q),q)
  t2=mul(mul(V,ainv_z(XX,p,k,q),q),mul(hi,mul(W,ainv_z(Z,p,k,q),q),q),q)
  ans=[[(delta*(a-p*p*b))%q for a,b in zip(ra,rb)] for ra,rb in zip(t1,t2)]
  assert ans==[[(delta*a)%q for a in row] for row in lhs]
  return ans
 XR=[[[*x(r+p*t)] for t in range(L)] for r in range(p)]
 WR=[trans([w(r+p*t) for t in range(L)]) for r in range(p)]
 vb=contraction(v,b)[0][0];vx=contraction(v,XR[0])[0];wb=contraction(WR[0],b)
 total=[[0]*7 for _ in range(7)]
 for r in range(p):
  cr=contraction(WR[r],XR[r])
  total=[[(a+b)%q for a,b in zip(ra,rb)] for ra,rb in zip(total,cr)]
 Q=[[(delta*z-vb)%q]+[(p**4*(delta*xs[j]-vx[j]))%q for j in range(7)]]
 for i in range(7): Q.append([(-delta*ws[i]+wb[i][0])%q]+[(delta*int(i==j)+p**4*total[i][j])%q for j in range(7)])
 predicted=pow(delta,p-8,q)*det(Q,q)%q # Python handles negative power in finite fields.
 if full_det:
  R=[]
  for i in range(s):
   row=[]
   for j in range(s):
    n=a-i+j
    row.append(f(3*p*p,n)-k*f(4*p*p,n)+p*p*(c*f(3*p,n)-k*d*f(4*p,n))+p**4*(f(3,n)-k*f(4,n)))
   R.append(row)
  actual=det(R,q)
  assert actual==predicted,(p,k,q,actual,predicted)
 return {'p':p,'kappa':k,'field':q,'entry_check':True,'kernel_check':True,'adjugate_check':True,'full_det_check':full_det,'alpha_mod_field':predicted,'delta_mod_field':delta}
if __name__=='__main__':
 results=[]
 for p,k,q,full in [(5,0,101,True),(5,1,101,True),(5,2,101,True),(7,1,103,True),(7,2,103,True),(11,2,107,False),(5,2,5,True),(7,3,7,True)]:
  ans=verify(p,k,q,full);results.append(ans);print(json.dumps(ans),flush=True)
 with open(__file__.replace('.py','_results.json'),'w') as f_:json.dump(results,f_,indent=2)
