import sympy as s, json, pathlib, time
from sympy.matrices.normalforms import smith_normal_form
v,t,X,Y=s.symbols('v t X Y');start=time.time()
def L(P):
 return s.expand((1-t-v*v)*s.diff(P,v,2)-2*v*t*s.diff(P,v,t)+t*(1-t)*s.diff(P,t,2)-2*v*s.diff(P,v)+(1-2*t)*s.diff(P,t))
def nu2(n):
 n=int(n);a=0
 while n%2==0 and n:a+=1;n//=2
 return a
cases=[]
for K in [1,2]:
 N=2*K;lam=N*(N+1);P=[]
 for j in range(K+1):
  C=s.expand((1-t)**(2*j)*s.chebyshevt(2*j,v/(1-t)))
  C=s.cancel(C);C=s.Poly(C,v,t).as_expr()
  pol=s.expand(C*s.jacobi(2*K-2*j,4*j,0,2*t-1));P.append(pol)
  assert L(pol)+lam*pol==0
  assert s.expand(pol.subs({v:X,t:0})-s.chebyshevt(2*j,X))==0
  assert s.expand(pol.subs(v,0)-(-1)**j*(1-t)**(2*j)*s.jacobi(2*K-2*j,4*j,0,2*t-1))==0
 mon=sorted(set().union(*(set(s.Poly(p,v,t).monoms()) for p in P)))
 M=s.Matrix([[s.Poly(p,v,t).coeff_monomial(m) for p in P] for m in mon]);SN=smith_normal_form(M,domain=s.ZZ);index=abs(s.prod(SN[i,i] for i in range(K+1)))
 jet=s.prod(s.binomial(2*K+2*j,2*K-2*j) for j in range(K+1));pow2=2**nu2(jet);assert pow2%index==0
 hh=[s.Integer(1),v*v+2*t]
 for j in range(2,K+1):hh.append(s.expand((v*v+2*t)*hh[-1]-t*t*hh[-2]))
 rows=[v**(N-2)*t]+[v**(2*j) for j in range(K-1,-1,-1)]
 CC=s.Matrix([[s.Poly(L(h)+lam*h,v,t).coeff_monomial(mon) for h in hh[:K+1]] for mon in rows]);expected=lam*s.prod(lam-2*j*(2*j+1) for j in range(K));assert abs(CC.det())==expected
 def AX(P):return s.expand(X*(1-X*X)*s.diff(P,X,2)+(1-2*X*X)*s.diff(P,X)+Y*(1-Y*Y)*s.diff(P,Y,2)+(1-2*Y*Y)*s.diff(P,Y)+lam*(X+Y)*P)
 B=[s.Integer(1)]+[X**(2*j)+Y**(2*j) for j in range(1,K+1)]
 plusrows=[X]+[X*Y**(2*j) for j in range(1,K+1)]
 CP=s.Matrix([[s.Poly(AX(p),X,Y).coeff_monomial(m) for p in B] for m in plusrows]);assert CP.det()==lam**(K+1)
 cases.append({'K':K,'eigen_lattice_index':int(index),'dyadic_bound':int(pow2),'plus_recovery_det':int(CP.det()),'minus_recovery_absdet':int(abs(CC.det())),'all_exact_identities_pass':True})
res={'scope':'only existing K1/K2 degrees; no prime scan','cases':cases,'seconds':time.time()-start,'all_assertions_passed':True}
pathlib.Path(__file__).with_name('PRIMITIVE_INDEX_SUBQUADRATIC_CHECKS.json').write_text(json.dumps(res,indent=2)+'\n');print(json.dumps(res,indent=2))
