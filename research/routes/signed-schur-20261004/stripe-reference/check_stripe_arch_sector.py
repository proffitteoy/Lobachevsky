from fractions import Fraction as F
from pathlib import Path
import sympy as s
import json

def atan_interval(x,N):
 v=sum(((-1)**j*x**(2*j+1)/F(2*j+1) for j in range(N)),F(0))
 w=v+(-1)**N*x**(2*N+1)/F(2*N+1)
 return min(v,w),max(v,w)
a,b=atan_interval(F(1,5),10); c,d=atan_interval(F(1,239),4)
pi_lo,pi_hi=16*a-4*d,16*b-4*c
assert F(223,71)<pi_lo<pi_hi<F(22,7)
vals=[]
for ss in [F(1,6),F(1,3)]:
 R=F(1)
 for j in range(32):R*=(ss+1+j)/(ss+F(1,2)+j)
 x=32+ss+F(1,2)
 vals.append((R*R/(F(22,7)*x),R*R*(x+F(1,2))/(F(223,71)*x*x)))
L=vals[0][0]-vals[1][1]
assert L>F(4,25)
# Exact rational fractional compressions: alpha=1/12, a=A/12.
cases=[]
for A,n in [(1,2),(1,3),(7,2)]:
 aa=s.Rational(A,12); alpha=s.Rational(1,12)
 H=lambda z:s.Matrix(n,n,lambda i,j:1/(i+j+aa+z))
 C=H(0).inv()*H(alpha); E=H(0).inv()*H(2*alpha)
 defect=s.trace(E-C*C)
 assert defect>0
 m=1;eps=1-alpha
 assert defect<=2*m+2*n*eps*eps
 tensor_def=s.trace(E)**2-s.trace(C*C)**2
 assert 0<tensor_def<=2*n*defect
 cases.append({'A':A,'n':n,'one_variable_defect':str(defect),'tensor_defect':str(tensor_def)})
# One actual stripe verifies the projection-nesting direction exactly.
M,k,A=4,1,1; Lbox=M*k
V=[(i,j) for i in range(Lbox+1) for j in range(Lbox+1) if (i-j)%M==0]
U=[(i,j) for i,j in V if i%M==j%M==0]
D=len(V);B=s.zeros(D,len(U))
for j,v in enumerate(U):B[V.index(v),j]=1
H=lambda z:s.Matrix(D,D,lambda i,j:s.Rational(1,(V[i][0]+V[j][0]+A+z)*(V[i][1]+V[j][1]+A+z)))
H0=H(0);T=H0.inv()*H(1);S2=H0.inv()*H(2)
HU=B.T*H0*B; TU=HU.inv()*B.T*H(1)*B
DU=s.trace(HU.inv()*B.T*H(2)*B-TU*TU)
cross=s.trace(HU.inv()*B.T*H0*T*T*B-TU*TU)
assert 0<=cross<=DU
assert (S2-T*T).rank()==2*k+1
result={'pass':True,'strict_rational_c12_lower':str(L),'lower_exceeds_4_over_25':True,'decimal_for_readability':float(L),'pi_bound_certified_by_Machin':True,'fractional_cases':cases,'stripe_projection_case':{'M':M,'k':k,'A':A,'trace_full_U_defect':str(DU),'trace_U_to_V_complement':str(cross),'stripe_defect_rank':3},'scope':'exact finite checks for rational lower constant and projection identities; no limiting distribution inferred from numerical samples'}
Path(__file__).with_name('STRIPE_ARCH_SECTOR_EXACT_CHECKS.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
