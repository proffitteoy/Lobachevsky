from fractions import Fraction as F
from math import factorial
import json
from pathlib import Path
from math import gcd, isqrt

def invmat(a,M,p):
 n=len(a);a=[[x%M for x in row]+[int(i==j) for j in range(n)] for i,row in enumerate(a)]
 for i in range(n):
  j=next(j for j in range(i,n) if a[j][i]%p);a[i],a[j]=a[j],a[i]
  iv=pow(a[i][i],-1,M);a[i]=[x*iv%M for x in a[i]]
  for j in range(n):
   if j!=i and a[j][i]:
    t=a[j][i];a[j]=[(x-t*y)%M for x,y in zip(a[j],a[i])]
 return [row[n:] for row in a]
def mm(a,b,M):
 bt=list(zip(*b));return [[sum(x*y for x,y in zip(row,col))%M for col in bt] for row in a]
def tr(a):return [list(x) for x in zip(*a)]
def sub(a,b,M):return [[(x-y)%M for x,y in zip(r,s)] for r,s in zip(a,b)]
def ratmod(f,M):return f.numerator*pow(f.denominator,-1,M)%M
def hensel(z,p,n):
 M=p
 for _ in range(1,n):
  z+=((-((z*z-3)//M))*pow(2*z,-1,p)%p)*M;M*=p
 assert (z*z-3)%M==0
 return z

def run(k,p,z):
 L=12*k;M=p**3;z=hensel(z,p,3)
 V=[(j,r) for j in range(-k,k+1) for r in range(L-12*abs(j)+1)]
 pos=lambda jr:(12*max(jr[0],0)+jr[1],12*max(-jr[0],0)+jr[1])
 xy=[pos(jr) for jr in V];B=[pos((j,0)) for j in range(-k,k+1)]
 def entry(a,b):
  den=a*b;v=0
  while den%p==0:den//=p;v+=1
  return p**(2-v)*pow(den,-1,M)%M
 A=[[sum(q*entry(a+c+7+u,b+d+7+u) for u,q in enumerate((1,-z,1)))%M for c,d in xy] for a,b in xy]
 Y=[[entry(a+c+7,b+d+7) for c,d in B] for a,b in xy]
 U=[i for i,(j,r) in enumerate(V) if j==0 or (abs(j)<k and r<=L-12*abs(j)-6)]
 R=[i for i in range(len(V)) if i not in U]
 gu=[i for i in R if abs(V[i][0])<k]
 co=[F((-1)**(k-j)*factorial(j+k-1)*factorial(k)*factorial(k-1),factorial(j)*factorial(j-1)*factorial(k-j)*factorial(2*k-1)) for j in range(1,k+1)]
 c=[ratmod(x,M) for x in co]
 vec=[]
 for sign in (1,-1):vec.append([c[abs(j)-1] if j*sign>0 and r==L-12*abs(j) else 0 for j,r in V])
 au=[[A[i][j] for j in U]for i in U];ai=invmat(au,M,p)
 auv=[[A[i][j]for j in range(len(V))]for i in U]
 # Block basis GU followed by terminal vectors.
 Rbas=[[int(i==j)for j in range(len(V))]for i in gu]+vec
 C=mm(Rbas,tr(auv),M);RU=mm(C,ai,M)
 AR=mm(mm(Rbas,A,M),tr(Rbas),M);YR=mm(Rbas,Y,M)
 A1=sub(AR,mm(RU,tr(C),M),M);Y1=sub(YR,mm(RU,[Y[i]for i in U],M),M)
 g=len(gu)
 if g:
  G=[[A1[i][j]//p% (p*p) for j in range(g)]for i in range(g)];gi=invmat(G,p*p,p)
  X=[[A1[i][j]//p%(p*p) for j in range(g)]for i in range(g,g+2)]
  rawZ=[[Y1[i][j]//(p*p)%p for j in range(len(B))]for i in range(g,g+2)]
  B1=[[Y1[i][j]//p%(p*p)for j in range(len(B))]for i in range(g)]
  AZ=sub([[A1[i][j] for j in range(g,g+2)]for i in range(g,g+2)], [[p*x%M for x in row]for row in mm(mm(X,gi,p*p),tr(X),p*p)],M)
  YZ=sub([Y1[i]for i in range(g,g+2)],[[p*x%M for x in row]for row in mm(mm(X,gi,p*p),B1,p*p)],M)
 else:AZ=A1;YZ=Y1;rawZ=[[x//(p*p)%p for x in row]for row in YZ]
 H=[[x//(p*p)%p for x in row]for row in AZ];Z=[[x//(p*p)%p for x in row]for row in YZ]
 rawE=[[sum(v[i]*ratmod(F(1,(xy[i][0]+a+7)*(xy[i][1]+b+7)),p) for i in range(len(V))if v[i])%p for a,b in B]for v in vec]
 assert all(x%(p*p)==0 for row in AZ+YZ for x in row)
 Rmom=lambda b:sum((cj%p)*pow((b-12*j)%p,-1,p) for j,cj in enumerate(c,1))%p
 for ell in range(1,k+1):
  plus=(z*Rmom(6-12*ell)*pow(6,-1,p)-Rmom(7-12*ell)*pow(7,-1,p)+(H[0][0] if ell==k else 0))%p
  minus=(z*Rmom(6)*pow((6-12*ell)%p,-1,p)-Rmom(7)*pow((7-12*ell)%p,-1,p)+(H[1][0] if ell==k else 0))%p
  assert Z[0][k+ell]==plus and Z[1][k+ell]==minus
  assert Z[1][k-ell]==plus and Z[0][k-ell]==minus
  for beta in (6,7):
   T=F(1)
   for a in range(ell):T*=F((12*a-beta)*(12*a+12-beta),(12*a+13-beta)*(12*a+11-beta))
   assert Rmom(beta-12*ell)==Rmom(beta)*ratmod(T,p)%p
 return dict(k=k,p=p,z=z%p,H=H,Z=Z,rawE=rawE,firstSchurZ=rawZ,all_noncentral_columns_verified=True,true_hensel_lift=True)


def constants():
 def T(beta,ell):
  out=F(1)
  for a in range(ell):out*=F((12*a-beta)*(12*a+12-beta),(12*a+13-beta)*(12*a+11-beta))
  return out
 def ab(sign,ell):return T(6,ell)/6+sign*F(1,6-12*ell),T(7,ell)/7+sign*F(1,7-12*ell)
 def det(sign,ell):
  a,b=ab(sign,1);c,d=ab(sign,ell);return a*d-c*b
 dp,dm,dm3=det(1,2),det(-1,2),det(-1,3)
 assert dp==F(-29*83*5273,2344204800)
 assert dm==F(-4729,2344204800)
 assert dm3==F(-531008419,354049939353600)
 assert gcd(4729,dm3.numerator*dm3.denominator)==1
 for n in (29,83,5273):assert all(n%d for d in range(2,isqrt(n)+1)) and n%12!=1
 # The same existing p=13 at its other embedding, using the proved 2x2 formula.
 p,z=13,9
 d=sum(q*pow((beta*(beta-24))%p,-1,p) for beta,q in zip((5,6,7),(1,-z,1)))%p
 e=sum(q*pow((beta-12)%p,-2,p) for beta,q in zip((5,6,7),(1,-z,1)))%p
 assert (d,e,(d*d-e*e)%p)==(8,6,2)
 return dict(symmetric_l1_l2=str(dp),antisymmetric_l1_l2=str(dm),antisymmetric_l1_l3=str(dm3),exception4729_removed=True,p13_conjugate_H=[[d,e],[e,d]],p13_conjugate_det=2)

if __name__=='__main__':
 out=dict(scope='Two existing fixed regressions only, actual modulo p^3 Schur, no new-prime scan',cases=[run(1,13,4),run(3,37,15)],constant_certificate=constants(),all_assertions_passed=True)
 Path(__file__).with_name('THIRD_BOUNDARY_EXACT_CHECKS.json').write_text(json.dumps(out,indent=2))
 print(json.dumps(out,indent=2))
