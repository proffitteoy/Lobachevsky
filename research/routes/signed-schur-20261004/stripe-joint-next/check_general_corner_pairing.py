"""One r=2 support regression, six cross-chain corner monomials, no full Gram/inverse."""
from fractions import Fraction as F
from pathlib import Path
import json
M,m,r,p,z=12,5,2,61,8
k=m+r;L=M*k
assert z*z%p==3
V=[(j,a)for j in range(-k,k+1)for a in range(L-M*abs(j)+1)]
def xy(v):j,a=v;return(M*max(j,0)+a,M*max(-j,0)+a)
B=[xy((j,0))for j in range(-k,k+1)]
low=[(0,0),(1,1),(12,0),(0,12),(23,11),(11,23)]
def ratmod(a):return a.numerator*pow(a.denominator,-1,p)%p

def run(A):
 def D(v,w):
  a,b=v;c,d=w
  return sum((F(q,(a+c+A+u)*(b+d+A+u))for u,q in enumerate((1,-z,1))),F(0))
 def E(v,w):a,b=v;c,d=w;return F(1,(a+c+A)*(b+d+A))
 def a0(v,w):return ratmod(p*p*D(xy(v),xy(w)))
 def isunit(j,a):
  d=M*abs(j);n=L-d+1
  if not 0<=a<n:return False
  if abs(j)<=r:return a<p
  return a<=p-d-A or a>=p-M*r-A-1
 def response(f):
  U,Vv=f;ans={}
  for ell in range(-k,k+1):
   C=M*max(ell,0);Dd=M*max(-ell,0);delta=U-Vv+C-Dd
   if not delta:continue
   iv=pow(delta,-1,p)
   for a,coef in ((Vv-C,1),(U-Dd,-1)):
    if a<0:a+=p;coef*=4
    if isunit(-ell,a):ans[(-ell,a)]=(ans.get((-ell,a),0)+coef*iv)%p
  return {v:c for v,c in ans.items()if c}
 X=[response(f)for f in low]
 count=0
 for f,x in zip(low,X):
  for v in V:
   ff=ratmod(p*(4*D((f[0]+p,f[1]+p),xy(v))-D(f,xy(v))))
   assert ff==sum(c*a0(v,w)for w,c in x.items())%p
   count+=1
  for b in B:
   ee=ratmod(p*(4*E((f[0]+p,f[1]+p),b)-E(f,b)))
   assert ee==sum(c*ratmod(p*p*E(xy(w),b))for w,c in x.items())%p
   count+=1
 for i,f in enumerate(low):
  for j,h in enumerate(low):
   corr=sum(ci*cj*a0(v,w)for v,ci in X[i].items()for w,cj in X[j].items())%p
   raw=ratmod(9*D(f,h))
   expected=0
   for u,q in enumerate((1,-z,1)):
    aa=f[0]+h[0]+A+u;bb=f[1]+h[1]+A+u
    rho=9-8*int(aa%M==0)-2*int(aa%M==1)
    expected+=q*rho*pow(aa*bb,-1,p)
   assert (raw-corr-expected)%p==0
   count+=1
 return {'A':A,'assertions':count,'largest_sparse_response_support':max(map(len,X)),'all_passed':True}
out={'parameters':{'M':M,'m':m,'r':r,'k':k,'p':p,'z':z},'corner_monomials':low,'original_dimension':len(V),'full_Gram_or_inverse_constructed':False,'cases':[run(1),run(7)]}
Path(__file__).with_name('GENERAL_CORNER_PAIRING_EXACT_CHECKS.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
