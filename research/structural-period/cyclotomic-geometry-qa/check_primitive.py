"""Independent symbolic checks for the supplemental primitive-boundary theorem."""
import sympy as S,json
X,x,y,z,w=S.symbols('X x y z w')
def homogeneous(Q):
  d=S.Poly(Q,X).degree(); assert d%2==0
  return S.expand(sum(co*2**k*x**k*(x*x+y*y)**((d-k)//2) for (k,),co in S.Poly(Q,X).terms()))
def B_L(F):
  P=S.Poly(S.expand(F.subs({x:(z+w)/2,y:(z-w)/(2*S.I)},simultaneous=True)),z,w)
  b=0;L=0
  for (k,l),co in P.terms():
    if k==l:b+=co
    if k>l:L+=co*S.chebyshevu(k-l-1,X/2)/(k-l)
  return S.expand(b),S.expand(L)
f=X*X-2
Q=(4-X*X)*f*f
F=homogeneous(Q)
b,L=B_L(F)
print(json.dumps({'M8_naive':{'F':str(F),'b':str(b),'L':str(L),'remainder':str(S.rem(L,f,X))}},indent=2))
# Hermite construction: solve the exact polynomial conditions over Q.
def construct(f,n):
  R=S.degree(f,X); N=R*(2*n+1)+2*n
  degP=N-1
  inds=list(range(1,degP+1,2));cs=S.symbols('c:'+str(len(inds)))
  P=sum(c*X**i for c,i in zip(cs,inds))
  Q=1+X*P-(4-X*X)*S.diff(P,X)
  conditions=[]
  for poly,mod in [(P,f),(Q,f**(2*n)),(Q,(X*X-4)**n)]:
    rem=S.Poly(S.rem(poly,mod,X),X)
    conditions+=rem.all_coeffs()
  sol=S.solve(conditions,cs,dict=True)
  assert len(sol)==1
  P=S.expand(P.subs(sol[0]));Q=S.expand(Q.subs(sol[0]))
  assert S.rem(P,f,X)==0
  assert S.rem(Q,f**(2*n),X)==0
  assert S.rem(Q,(X*X-4)**n,X)==0
  F=homogeneous(Q)
  b,L=B_L(F)
  assert b==1 and S.expand(L-P)==0
  return {'P':str(P),'Q':str(S.factor(Q)),'F':str(S.factor(F)),'b':str(b),'degree':S.degree(Q,X)}
for label,f in [('M4',X),('M8',X*X-2),('M12',X*X-3)]:
  print(label,json.dumps(construct(f,1),indent=2,default=str))
# Verify the non-invariant logarithmic decomposition independently by quadrature.
ns={};exec(open(__file__.replace('check_primitive.py','check_structure.py')).read().split('checks=[]')[0],ns)
import mpmath as mp
mp.mp.dps=60
F=16*y*y*(x*x-y*y)**2
d=6;m=3
P=S.Poly(S.expand(F.subs({x:(z+w)/2,y:(z-w)/(2*S.I)},simultaneous=True)),z,w)
b,L=B_L(F);A=0
for (k,l),co in P.terms():
  if k==l:A-=co*ns['radial_D'](k)
  if k>l:A+=co*ns['pair_correction'](k,l)
B=S.expand(A+(2-S.harmonic(m))*L)
theta=mp.pi/4;alpha=theta/2;sine=mp.sin(theta)
fcirc=S.lambdify((x,y),F,'mpmath')
def integrand(phi):
  if phi==0 or phi==theta:return mp.mpf(0)
  T=(mp.cos(alpha)/mp.cos(phi-alpha))**2
  if T>=1:return mp.mpf(0)
  return fcirc(mp.cos(phi),mp.sin(phi))*(-mp.log1p(-T)-sum(T**k/k for k in range(1,m+1)))/2
I=mp.quad(integrand,[0,theta/2,theta])/sine
Xval=2*mp.cos(theta)
rhs=mp.mpf(str(b))*mp.im(mp.polylog(2,mp.exp(1j*theta)))/sine+S.lambdify(X,B,'mpmath')(Xval)-S.lambdify(X,L,'mpmath')(Xval)*mp.log(2-Xval)
assert abs(I-rhs)<mp.mpf('1e-45')
print('logarithmic_decomposition_error=',abs(I-rhs))
