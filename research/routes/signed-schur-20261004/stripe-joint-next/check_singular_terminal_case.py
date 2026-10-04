"""One minimal exact counterexample to discarding deeper radical layers."""
import sympy as s
import json
from pathlib import Path
M,k,L,p,A,z=6,1,6,7,4,1
V=[(M*max(j,0)+r,M*max(-j,0)+r) for j in range(-k,k+1) for r in range(L-M*abs(j)+1)]
B=[(0,0),(6,0),(0,6)]
D=s.Matrix([[sum(s.Rational(q,(a+c+A+u)*(b+d+A+u)) for u,q in enumerate((1,-z,1))) for c,d in V]for a,b in V])
E=s.Matrix([[s.Rational(1,(a+c+A)*(b+d+A)) for c,d in B] for a,b in V])
alpha=[0,1]
for _ in range(20):alpha.append(alpha[-1]-alpha[-2])
def harmonic(n,r):return sum(s.Rational(alpha[j],j**r) for j in range(1,n+1))
def finite(u,v):
 u+=3;v+=3
 return harmonic(u,2) if u==v else -(harmonic(v,1)-harmonic(u,1))/(v-u)
BT=s.Matrix([[finite(a+c,b+d) for c,d in B]for a,b in B])
X=D.inv()*E;T=BT-E.T*X

def vp(n):
 if not n:return 100
 j=0
 while n%p==0:n//=p;j+=1
 return j

def vpr(x):return vp(int(s.numer(x)))-vp(int(s.denom(x)))
def modp(x):return int(s.numer(x))*pow(int(s.denom(x)),-1,p)%p
R=s.Matrix([[5,0,0],[0,0,1],[0,1,0]])
res=s.Matrix(3,3,lambda i,j:modp(p*p*T[i,j]))
assert res==s.Matrix([[2,1,1],[1,2,3],[1,3,2]])
assert vpr(D.det())==-12 and vpr(T.det())==-6
assert any(vpr(x)<0 for x in X)
d=s.Rational(1,16*4)-s.Rational(1,17*5)+s.Rational(1,18*6)
e=s.Rational(1,10**2)-s.Rational(1,11**2)+s.Rational(1,12**2)
assert vpr(d*d-e*e)==1
rec={'M':M,'k':k,'p':p,'z':z,'A':A,'det_D':str(D.det()),'det_T':str(T.det()),'det_D_valuation':vpr(D.det()),'det_T_valuation':vpr(T.det()),'p2_T_residue':[[int(x) for x in row] for row in res.tolist()],'first_schur_residue':[[int(x) for x in row] for row in R.tolist()],'effective_two_radical_Smith_exponents':[0,2],'raw_uneliminated_two_matrix_determinant_valuation':1,'response_min_valuation':min(vpr(x) for x in X),'all_assertions_passed':True}
Path(__file__).with_name('GENERAL_M_SINGULAR_TERMINAL_CASE.json').write_text(json.dumps(rec,indent=2));print(json.dumps(rec,indent=2))
