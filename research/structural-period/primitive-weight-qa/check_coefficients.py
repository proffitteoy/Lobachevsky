"""Independent finite regression for the proved global primitive-weight denominator.
The proof and all-parameter scope are in REPORT_ZH.md, not these tests.
"""
import sympy as S,json
from math import lcm
from pathlib import Path
X=S.symbols('X')
def L(n):
  d=1
  for i in range(1,n+1):d=lcm(d,i)
  return d

def construct(f,n):
  R=S.degree(f,X);N=R*(2*n+1)+2*n
  inds=list(range(1,N,2));cs=S.symbols('c:'+str(len(inds)))
  P=sum(c*X**i for c,i in zip(cs,inds));Q=1+X*P-(4-X*X)*S.diff(P,X)
  equations=[]
  for poly,mod in ((P,f),(Q,f**(2*n)),(Q,(X*X-4)**n)):
    equations+=S.Poly(S.rem(poly,mod,X),X).all_coeffs()
  sol=S.solve(equations,cs,dict=True)
  assert len(sol)==1
  P=S.Poly(S.expand(P.subs(sol[0])),X);Q=S.Poly(S.expand(Q.subs(sol[0])),X)
  return P,Q
rows=[]
for M in (3,4,5,8,12,16,24):
  Psi=S.Poly(S.minpoly(2*S.cos(2*S.pi/M),X),X)
  f=S.lcm(Psi,Psi.as_expr().subs(X,-X)).monic().as_expr()
  R=S.degree(f,X);Delta=abs(int(S.discriminant(f,X)));V=abs(int(f.subs(X,2)*f.subs(X,-2)))
  for n in (1,2,3):
    P,Q=construct(f,n)
    actual=S.ilcm(*[S.denom(c) for c in P.all_coeffs()+Q.all_coeffs()])
    D=2*4**(2*n-1)*L(2*n)*V**(3*n)*Delta**(4*n)
    assert D%actual==0,(M,n,actual,D)
    W=(4-X*X)*f*f
    SS,rem=S.div(Q.as_expr(),W**n,X)
    assert rem==0 and S.degree(SS,X)<=R
    rows.append({'M':M,'n':n,'f':str(f),'R':int(R),'Delta':Delta,'V':V,'degree_Q':Q.degree(),'actual_coefficient_denominator':int(actual),'actual_factorization':{str(k):int(v) for k,v in S.factorint(actual).items()},'proved_denominator_divisibility':True,'S_degree':int(S.degree(SS,X))})
Path(__file__).with_name('coefficient_checks.json').write_text(json.dumps(rows,indent=2))
print('passed',len(rows),'coefficient denominator and fixed-degree residual factor regressions')
