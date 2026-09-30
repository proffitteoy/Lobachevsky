"""Exact verification that truncated-log interpolation reduces to the original P_n."""
import sympy as S,json
from math import lcm
from pathlib import Path
X,z=S.symbols('X z')
ns={};exec(Path(__file__).with_name('check_coefficients.py').read_text().split('rows=[]')[0],ns)
rows=[]
for M in (3,4,5,8,12,16,24):
  T=lcm(M,2)
  Psi=S.Poly(S.minpoly(2*S.cos(2*S.pi/M),X),X)
  f=S.lcm(Psi,Psi.as_expr().subs(X,-X)).monic().as_expr()
  for n in (1,2,3):
    y=z**T-1
    Rz=S.Poly(S.cancel(-z/S.Integer(T)*sum((-1)**(j+1)*y**j/S.Integer(j) for j in range(1,2*n+1))/(z*z-1)),z)
    C=[S.Integer(2),X]
    for j in range(2,Rz.degree()+1):C.append(S.expand(X*C[-1]-C[-2]))
    Pt=sum(co*(C[j]/2 if j else 1) for (j,),co in Rz.terms())
    target=f**(2*n+1)*(X*X-4)**n
    got=S.Poly(S.rem(Pt,target,X),X)
    original,Q=ns['construct'](f,n)
    assert got==original,(M,n)
    D=2*T*ns['L'](2*n)
    assert all((co*D).is_Integer for co in got.all_coeffs())
    rows.append({'M':M,'n':n,'T':T,'temporary_z_degree':Rz.degree(),'final_P_degree':got.degree(),'matches_original_Hermite':True,'denominator_bound':D})
Path(__file__).with_name('truncated_log_checks.json').write_text(json.dumps(rows,indent=2))
print('passed',len(rows),'exact identities: truncated log = original Hermite interpolant')
