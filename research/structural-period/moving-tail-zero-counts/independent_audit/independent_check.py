"""Independent arithmetic replay; all-order counting is proved in AUDIT.md."""
from pathlib import Path
from fractions import Fraction
from math import comb, factorial
import json,hashlib,sympy as s
out=Path(__file__).resolve().parent
src=out.parent
m,k,a=s.symbols('m k a')
counts=dict(symbolic_certificate_identities=0,cancelled_support_point_checks=0,exact_boundary_ratio_checks=0,symbolic_generic_boundary_leading_coefficients=0,limiting_eigenvectors=0)
provenance={}
for filename in ['AVERAGED_UPPER_HALF_THEOREM.md','check_telescoper.py','telescoper_e0.json','telescoper_e1.json']:
 b=(src/filename).read_bytes();provenance[filename]=hashlib.sha256(b).hexdigest()
C=s.Rational(125605249142400,4**8*515980800)
leading_data=[]
for e in (0,1):
 data=json.loads((src/f'telescoper_e{e}.json').read_text())
 P=[s.sympify(t) for t in data['P']]
 Q=sum(s.sympify(t)*k**i for i,t in enumerate(data['Q']))
 def rising(x,n): return s.prod(x+j for j in range(n))
 def falling(x,n): return s.prod(x-j for j in range(n))
 lhs=(3*m+k+1-e)*(4*m-k+8)*Q.subs(k,k+1)-(k-m)*(k-e)*Q
 rhs=sum(P[i]*rising(3*m+k+1-e,3*i)*falling(k-m,i)*rising(4*m-k+4*i+1,8-4*i) for i in range(3))
 assert s.Poly(lhs-rhs,m,k).is_zero
 counts['symbolic_certificate_identities']+=1
 assert [(s.degree(p,m),s.LC(s.Poly(p,m))) for p in P]==[(11+e,-515980800),(11+e,-222902511200),(11+e,515980800)]
 assert s.Poly(Q,m).degree()==17+e
 assert s.Poly(Q,m).LC()==125605249142400
 bn=-(a-m)*(a-e)*Q.subs(k,a);bd=s.prod(4*m-a+v for v in range(1,9))*P[2]
 assert s.degree(bd,m)-s.degree(bn,m)==1
 assert s.factor(s.LC(s.Poly(bn,m))/s.LC(s.Poly(bd,m))-C*(a-e))==0
 counts['symbolic_generic_boundary_leading_coefficients']+=1
 leading_data.append({'e':e,'mB_limit':str(C*(a-e))})
 def t(mm,kk):
  if not mm<=kk<=4*mm:return 0
  return comb(3*mm,kk-mm)*comb(3*mm+kk-e,3*mm)
 def G(mm,kk):
  if kk<mm+1 or kk>4*mm+8:return Fraction(0)
  return Fraction(int(Q.subs({m:mm,k:kk}))*factorial(3*mm+kk-e),factorial(kk-mm-1)*factorial(4*mm-kk+8)*factorial(kk-e-1))
 for mm in range(1,13):
  pi=[int(p.subs(m,mm)) for p in P]
  for kk in range(0,4*mm+11):
   assert sum(pi[i]*t(mm+i,kk) for i in range(3))==G(mm,kk+1)-G(mm,kk),(e,mm,kk)
   counts['cancelled_support_point_checks']+=1
  for aa in range(mm+1,4*mm+1):
   gg=Fraction((aa-mm)*(3*mm+aa+1-e)*(3*mm+aa+2-e)*(3*mm+aa+3-e),(4*mm-aa+1)*(4*mm-aa+2)*(4*mm-aa+3)*(4*mm-aa+4))
   assert Fraction(t(mm+1,aa),t(mm,aa))==gg
   counts['exact_boundary_ratio_checks']+=1
A=s.Matrix([[0,1,0],[1,s.Rational(186623,432),1],[0,0,-s.Rational(27,256)]])
lambdas=[s.Integer(432),-s.Rational(1,432),-s.Rational(27,256)]
vectors=[s.Matrix([1,lambdas[i],0]) for i in (0,1)]+[s.Matrix([1,lambdas[2],lambdas[2]**2-s.Rational(186623,432)*lambdas[2]-1])]
for ll,v in zip(lambdas,vectors):assert A*v==ll*v;counts['limiting_eigenvectors']+=1
V=s.Matrix.hstack(*vectors);assert V.det()!=0
result={'status':'passed','counts':counts,'generic_boundary_leading_coefficients':leading_data,'eigenbasis_determinant':str(V.det()),'source_hashes':provenance,'proof_scope':'Exact identities and finite support/ratio replay only. The all-order root counting is independently justified in AUDIT.md.'}
(out/'independent-checks.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
