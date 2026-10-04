import sympy as S,json,pathlib
z,Y,wp,wm,k=S.symbols('z Y wp wm k')
checks=[]
for r in [0,1,2,3]:
 n=4*k-r
 t=r//2
 for d in range(t+1):
  for e in range(t+1):
   L=r-2*d-2*e
   val=0 if L<0 else S.cancel((wm/(-n) if L==0 else (wp-wm)*(-1)**(L-1)/(-L-n))/12)
   expected=0 if d+e>t else S.cancel(((-wm if r%2==0 and d+e==t else (-1)**r*(wp-wm)))/(24*(2*k-d-e)))
   assert S.cancel(val-expected)==0
 checks.append('formal boundary identity for r='+str(r))
# General r0 Schur algebra, with characteristic-p identity epsilon=-24k.
a,b=S.symbols('a b')
raw=-wm/(6*(a+b))-2*(wm/(12*(k+a)))*(-24*k/wm)*(wm/(12*(k+b)))
target=-wm*(k-a)*(k-b)/(6*(a+b)*(k+a)*(k+b))
assert S.cancel(raw-target)==0
checks.append('r0 updated Cauchy factor identity')
# One fixed actual polynomial checks the exact boundary deletion and operator recurrence.
X=S.symbols('X')
v=X-Y; txy=X*Y
N=4; lam=N*(N+1)
P=S.expand(S.cancel((1-txy)**2*S.chebyshevt(2,v/(1-txy))*S.jacobi(2,4,0,2*txy-1)))
B=0
for (aa,bb),co in S.Poly(P,X,Y).terms():
 B+=co*((-1)**bb*X**(aa-bb) if aa>=bb else (-1)**aa*Y**(bb-aa))
f=S.Poly(S.cancel((B-P)/(1+X*Y)),X,Y).as_expr()
def LY(h):
 return S.expand(Y*(1-Y**2)*S.diff(h,Y,2)+(1-2*Y**2)*S.diff(h,Y)+lam*Y*h)
Gs=[S.Poly(P,X).coeff_monomial(X**(N-aa)) for aa in range(4)]
for aa in range(1,4):
 assert S.expand(aa*(2*N-aa+1)*Gs[aa]+LY(Gs[aa-1])+(N-aa+2)**2*(Gs[aa-2] if aa>=2 else 0))==0
for aa in range(3):
 qa=S.Poly(f,X).coeff_monomial(X**(N-1-aa))
 prev=S.Poly(f,X).coeff_monomial(X**(N-aa)) if aa else 0
 ba=S.Poly(B,X).coeff_monomial(X**(N-aa))
 assert S.expand(Y*qa+prev-ba+Gs[aa])==0
checks.append('fixed k=2 actual polynomial: bare-P recurrence and exact boundary deletion')
out={'status':'PASS','checks':checks,'scope':'Fixed symbolic regression; general-r proof is in the companion manuscript.'}
p=pathlib.Path(__file__).with_name('FORMAL_CAUCHY_TOP_CHECKS.json');p.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
