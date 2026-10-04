"""Small exact identity checks; no prime loop and no determinant computations."""
import sympy as s
import json, pathlib, time
start=time.time()
X,Y,t,v,a=s.symbols('X Y t v a'); z=s.sqrt(3)

def op(F):
 return s.expand((1-t-v*v)*s.diff(F,v,2)+t*(1-t)*s.diff(F,t,2)-2*v*t*s.diff(F,v,t)-2*v*s.diff(F,v)+(1-2*t)*s.diff(F,t))

def jac(m,b): return s.expand(s.jacobi(m,b,0,2*t-1))
def cpoly(j): return s.cancel((1-t)**(2*j)*s.chebyshevt(2*j,v/(1-t)))
def delta(F):return s.cancel((F-F.subs(t,-1))/(1+t))
def beta(A,n):return s.factorial(n-1)/s.rf(A,n)
def fall(x,n):return s.prod(x-i for i in range(n))
def M(F,A):return sum(c/(A+n) for (n,),c in s.Poly(F,t).terms())
def R(m,b,c,A):
 return sum(s.binomial(m,l)*(-1)**l*fall(c-b,l)*fall(A-1,m-l)*beta(A+l,c+m-l+1) for l in range(m+1))/s.factorial(m)

eigen=[]
for k in [1,2,3]:
 for j in range(k+1):
  P=s.Poly(s.expand(cpoly(j)*jac(2*(k-j),4*j)),v,t).as_expr()
  assert s.expand(op(P)+2*k*(2*k+1)*P)==0
  eigen.append([k,j])

for m,b,c in [(0,0,0),(2,4,0),(2,4,2),(2,4,4),(4,0,0)]:
 exact=M(s.expand((1-t)**c*jac(m,b)),a)
 assert s.cancel(exact-R(m,b,c,a))==0

# Actual original k1 plus g/R, and all five density residues.
p=[12-6*t,1+t]
Ar=[1+2*t,z*(1-2*t),2*(1+2*t),z*(1-2*t),1+2*t]
def phi(r,h,F):
 A=s.Rational(r+1,6)
 if h==0:
  return sum(c/s.Integer(6*n+r+1)**2 for (n,),c in s.Poly(F,t).terms())
 return (M(F,A)-M(F,A+2*abs(h)))/(72*abs(h))
def direct(r,h,F):
 return sum(c/s.Integer(6*(n+2*abs(h))+r+1)/s.Integer(6*n+r+1) for (n,),c in s.Poly(F,t).terms())
checks=0
for i in range(2):
 for h in [0,1,-1]:
  for r in range(5):
   F=s.expand(p[i]*Ar[r]);assert s.simplify(phi(r,h,F)-direct(r,h,F))==0;checks+=1
 for j in range(2):
  for r in range(5):
   F=s.expand(p[i]*p[j]*(1+t)*Ar[r]);assert s.simplify(phi(r,0,F)-direct(r,0,F))==0;checks+=1

# The sparse-boundary correction is a genuine polynomial term, checked at j2.
S2=X**4+Y**4;A1=X**2-Y**2;A3=X**6-Y**6
assert s.expand((X**2-Y**2)*S2-(A3-(X*Y)**2*A1))==0
out={'all_assertions_passed':True,'eigenfunction_identity_cases':eigen,'general_rodrigues_beta_cases':5,'actual_k1_E_D_residue_identity_checks':checks,'sparse_minus_correction_checked':True,'no_prime_sweeps':True,'no_determinants_computed':True,'cpu_affinity_required':'core3','seconds':time.time()-start}
path=pathlib.Path(__file__).with_name('MELLIN_HIGH_JETS_EXACT_CHECKS.json');path.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
