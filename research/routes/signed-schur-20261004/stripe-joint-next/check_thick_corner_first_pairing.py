"""One r=1 band regression, verifying an explicit solution, no matrix inverse or scan."""
from fractions import Fraction as F
from pathlib import Path
import json,sys
M,m,r,p,z=12,3,1,37,15
k=m+r;L=M*k;A=int(sys.argv[1]) if len(sys.argv)>1 else 7
assert A in (1,7)
V=[(j,s)for j in range(-k,k+1)for s in range(L-M*abs(j)+1)]
def xy(v):j,s=v;return(M*max(j,0)+s,M*max(-j,0)+s)
def is_unit(v):
 j,a=v;d=M*abs(j);ell=L-d
 if abs(j)<=1:return a<p
 return a<=p-d-A or a>=2*p-d-A-2-ell
U=[v for v in V if is_unit(v)]
B=[(M*max(j,0),M*max(-j,0))for j in range(-k,k+1)]
def ratmod(a):return a.numerator*pow(a.denominator,-1,p)%p
def D(v,w):
 a,b=v;c,d=w
 return sum((F(q,(a+c+A+u)*(b+d+A+u))for u,q in enumerate((1,-z,1))),F(0))
def E(v,w):a,b=v;c,d=w;return F(1,(a+c+A)*(b+d+A))
A0=[[ratmod(p*p*D(xy(v),xy(w)))for w in U]for v in U]
Fcross=[[ratmod(p*(4*D((p+a,p+a),xy(w))-D((a,a),xy(w))))for w in U]for a in range(12)]
X=[]
for a in range(12):
 row=[]
 for j,s in U:
  d=M*abs(j)
  row.append(0 if not j else ((-int(s==a)+4*int(s==p-d+a))*pow(d,-1,p))%p)
 X.append(row)
for a in range(12):
 assert [sum(A0[i][j]*X[a][j]for j in range(len(U)))%p for i in range(len(U))]==Fcross[a]
Y0=[[ratmod(p*p*E(xy(v),b))for b in B]for v in U]
EY=[[ratmod(p*(4*E((p+a,p+a),b)-E((a,a),b)))for b in B]for a in range(12)]
assert [[sum(X[a][j]*Y0[j][b]for j in range(len(U)))%p for b in range(len(B))]for a in range(12)]==EY
corr=[[sum(Fcross[a][j]*X[b][j]for j in range(len(U)))%p for b in range(12)]for a in range(12)]
expect=[]
for a in range(12):
 row=[]
 for b in range(12):
  v=0
  for u,q in enumerate((1,-z,1)):
   N=a+b+A+u
   v+=q*(8*int(N%12==0)+2*int(N%12==1))*pow(N*N,-1,p)
  row.append(v%p)
 expect.append(row)
assert corr==expect
# Actual first radical complement, after removing the low representatives of the G corner.
rem=[v for v in V if v not in U and v[0]!=0]
assert all(ratmod(p*(4*D((p+a,p+a),xy(v))-D((a,a),xy(v))))==0 for a in range(12)for v in rem)
rec={'M':M,'k':k,'m':m,'r':r,'p':p,'z':z,'A':A,'full_dimension':len(V),'first_unit_dimension':len(U),'corner_dimension':12,'explicit_unit_response_verified':True,'corner_radical_cross_zero':True,'effective_boundary_p_cross_zero':True,'fixed_corner_correction_verified':True,'all_assertions_passed':True}
Path(__file__).with_name(f'THICK_CORNER_A{A}_FIRST_PAIRING_CHECK.json').write_text(json.dumps(rec,indent=2));print(json.dumps(rec,indent=2))
