"""Independent exact checks of formulas proved in ../CYCLOTOMIC_GEOMETRIC_FORMS_ZH.md.
No downloaded code is imported or executed. Finite tests are regression only.
"""
from fractions import Fraction
from math import comb, factorial, gcd, lcm
import json
import sympy as S
X,Z,v,x,y,z,w=S.symbols('X Z v x y z w')
def L(n):
    r=1
    for j in range(1,n+1):r=lcm(r,j)
    return r

def moment(j):
    ans=0
    for a in range(j+1):
      for b in range(j-a+1):
        c=j-a-b
        ans+=S.Rational(factorial(j)*factorial(2*a+b)*factorial(2*c+b),factorial(a)*factorial(b)*factorial(c)*factorial(2*j+2))*X**b
    return S.expand(ans)

def radial_D(k): return S.expand(sum((moment(j) for j in range(k)),S.Integer(0)))

def integrate_poly(P):
    return S.expand(sum(co/(int(p[0])+1) for p,co in S.Poly(S.expand(P),v).terms()))

def H(k,l):
    f=(1+(Z-1)*v)**k*(1+(1/Z-1)*v)**l
    return S.cancel((f-1-v*(Z**(k-l)-1))/(v*(1-v)))

def symmetric_laurent_to_X(P):
    P=S.expand(P)
    powers={}
    for term in S.Add.make_args(P):
      power=int(term.as_powers_dict().get(Z,0))
      coeff=S.expand(term/Z**power)
      powers[power]=powers.get(power,0)+coeff
    ans=powers.get(0,0)
    for k in range(1,max([abs(k) for k in powers]+[0])+1):
      assert S.simplify(powers.get(k,0)-powers.get(-k,0))==0
      ans+=powers.get(k,0)*2*S.chebyshevt(k,X/2)
    return S.expand(ans)

def pair_correction(k,l):
    assert k>l
    A=H(k,l)
    Q=S.cancel((A-A.subs(Z,1/Z))/(Z-1/Z))
    return symmetric_laurent_to_X(integrate_poly(S.expand(Q*(1-2*v))))/(k-l)

def form(F,M):
    F=S.Poly(S.expand(F),x,y)
    d=F.total_degree()
    P=S.Poly(S.expand(F.as_expr().subs({x:(z+w)/2,y:(z-w)/(2*S.I)},simultaneous=True)),z,w)
    b=0; a=0
    coeff=dict(P.terms())
    for (k,l),co in coeff.items():
      assert (k-l)%M==0
      assert co.is_Rational and coeff.get((l,k),0)==co
      if k==l:
        b+=co; a-=co*radial_D(k)
      if k>l:a+=co*pair_correction(k,l)
    return d,S.simplify(b),S.expand(a)

checks=[]
for n in range(61):
    actual=L(n+1)//(n+1)
    brute=1
    for k in range(n+1):brute=lcm(brute,comb(n,k))
    assert actual==brute
checks.append('binomial-row lcm identity n=0..60 (regression)')
for j in range(16):
    den=(2*j+2)*L(2*j+1)
    assert all((co*den).is_Integer for co in S.Poly(moment(j),X).all_coeffs())
checks.append('radial simplex moment integrality j=0..15 (regression)')
examples={}
for M,F,name in [(4,x*x*y*y,'emn_x2y2'),(3,(3*x*x*y-y**3)**2,'harmonic3_squared'),(4,(4*x**3*y-4*x*y**3)**2,'harmonic4_squared'),(5,(5*x**4*y-10*x*x*y**3+y**5)**2,'harmonic5_squared')]:
    d,b,a=form(F,M)
    D=2**d*L(d+2)**2
    assert (b*D).is_Integer
    assert all((co*D).is_Integer for co in S.Poly(a,X).all_coeffs())
    examples[name]={'M':M,'degree':d,'b':str(b),'A_X':str(a),'D':D}
assert examples['emn_x2y2']['b']=='1/8'
assert S.simplify(S.sympify(examples['emn_x2y2']['A_X']).subs(X,0)+S.Rational(5,48))==0
print(json.dumps({'checks':checks,'examples':examples},indent=2,ensure_ascii=False))
# One-dimensional independent quadrature of homogeneous nonradial examples.
import mpmath as mp
mp.mp.dps=60
numeric=[]
for M in (3,4,5,7):
    F=S.expand(((z**M-w**M)/(2*S.I))**2).subs({z:x+S.I*y,w:x-S.I*y},simultaneous=True).expand()
    d,b,A=form(F,M)
    for a in range(1,(M+1)//2):
      if gcd(a,M)!=1:continue
      theta=2*mp.pi*a/M; alpha=theta/2; sine=mp.sin(theta)
      def fun(phi):
        if phi==0 or phi==theta:return mp.mpf(0)
        T=(mp.cos(alpha)/mp.cos(phi-alpha))**2
        if T>=1:return mp.mpf(0)
        return mp.sin(M*phi)**2*(-mp.log1p(-T)-sum(T**k/k for k in range(1,M+1)))/2
      I=mp.quad(fun,[0,theta/2,theta])
      predicted=mp.mpf(str(b))*mp.im(mp.polylog(2,mp.e**(1j*theta)))+sine*S.lambdify(X,A,'mpmath')(2*mp.cos(theta))
      error=abs(I-predicted)
      assert error<mp.mpf('1e-45'),(M,a,I,predicted,error)
      numeric.append({'M':M,'a':a,'error':str(error)})
from pathlib import Path
Path(__file__).with_name('quadrature_checks.json').write_text(json.dumps(numeric,indent=2))
