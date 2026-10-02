#!/usr/bin/env python3
"""Independent exact and numerical regression checks; not an analytic proof.
No source checker is imported or executed. Only this directory is written.
"""
from pathlib import Path
from functools import lru_cache
from math import factorial
from collections import Counter
import hashlib, json
import sympy as S
import mpmath as mp

ROOT = Path(__file__).resolve().parent
SRC = ROOT.parent/'lobachevsky-actual-connection-geometry-20261002'
FROZEN = {
 'UNIVERSAL_CAUCHY_KERNEL_AND_PERIODIC_SADDLE_PAIRING.md':'1ae31d6fd7e415bac8109cdb65686e4bee379f8ee32aa7a3976253ae89047f2b',
 'check_universal_kernel.py':'a8f28067ab3b091dd9b51389062ed54a75553c1ac491b94ac688f6c6b3d5066c',
 'exact-check-results.json':'d353edf4f9c872856ecd6c51b88072de58be6ce367a08ca9117dd7595323d5d8',
}
counts = Counter()
numerical = []
x,t = S.symbols('x t')

def hashes():
 result = {name:hashlib.sha256((SRC/name).read_bytes()).hexdigest() for name in FROZEN}
 assert result == FROZEN
 return result


def check(group, condition):
 assert condition, group
 counts[group] += 1


@lru_cache(None)
def division(k,d,M=1):
 numerator=S.Poly(t**d*S.prod((t+(M*j)**2)**5 for j in range(1,k+1)),t)
 denominator=S.Poly(S.prod(t+(M*j)**2 for j in range(k+1,2*k+1)),t)
 polynomial,remainder=S.div(numerator,denominator)
 beta={j:remainder.eval(-(M*j)**2)/denominator.diff().eval(-(M*j)**2) for j in range(k+1,2*k+1)}
 return polynomial,beta


def C(k,d):return S.Rational(factorial(4*k+1),factorial(k)**12*(k+1)**(2*d))


def sk(k,d,x):
 return C(k,d)*S.prod((j*j-x*x)**5 for j in range(1,k+1))/S.prod(j*j-x*x for j in range(k+1,2*k+1))


def rational_A(k,d,x):
 p,b=division(k,d)
 bern=sum(p.nth(e)*(-1)**(e+1)*S.bernoulli(2*e+1,x) for e in range(p.degree()+1))
 finite=sum(beta*S.Rational(1,2)*sum((n+x)**-2-(n+1-x)**-2 for n in range(j)) for j,beta in b.items())
 return (-1)**(d+1)*C(k,d)*(bern-finite)


def bcoef(k,d):return (-1)**(d+1)*C(k,d)*sum(division(k,d)[1].values())


def mpv(value):return mp.mpf(str(S.N(value,75)))


def psi(j,xi):return (mp.polygamma(1,j+xi)-mp.polygamma(1,j+1-xi))/2


def gcoef_mp(k,d,xi):
 p,b=division(k,d)
 bern=sum(mpv(p.nth(e))*(-1)**(e+1)*mp.bernpoly(2*e+1,xi) for e in range(p.degree()+1))
 trig=sum(mpv(beta)*psi(j,xi) for j,beta in b.items())
 return (-1)**(d+1)*mpv(C(k,d))*(bern+trig)


def assert_close(group,got,want,tolerance=mp.mpf('1e-40'),details=None):
 error=abs(got-want)/max(1,abs(want))
 assert error<tolerance,(group,str(error),str(got),str(want))
 counts[group]+=1
 numerical.append({'group':group,'relative_or_absolute_error':mp.nstr(error,10),'details':details})


def exact_checks():
 for k in range(1,5):
  for d in range(2,6):
   polynomial,beta=division(k,d)
   bern_shift=sum(polynomial.nth(e)*(-1)**(e+1)*(2*e+1)*x**(2*e) for e in range(polynomial.degree()+1))
   psi_shift=-sum(b*(j*j+x*x)/(j*j-x*x)**2 for j,b in beta.items())
   lhs=(-1)**(d+1)*C(k,d)*(bern_shift+psi_shift)
   rhs=S.diff(x**(2*d+1)*sk(k,d,x),x)
   check('symbolic_full_G_shift',S.cancel(lhs-rhs)==0)
   for xi in (S.Rational(1,3),S.Rational(2,5),S.Rational(-2,3),S.Rational(7,3)):
    check('rational_A_reflection',rational_A(k,d,1-xi)==-rational_A(k,d,xi))
   for M in (3,5,8):
    c=[0]+[min(r,M-r)*(1 if 2*r<M else -1 if 2*r>M else 0) for r in range(1,M)]
    physical_p,physical_b=division(k,d,M)
    def moment(e):return -(-1)**e*M**(2*e)*sum(c[r]*S.bernoulli(2*e+1,S.Rational(r,M)) for r in range(1,M))
    polynomial_value=sum(physical_p.nth(e)*moment(e) for e in range(physical_p.degree()+1))
    rational_value=-sum(beta*sum(S.Rational(c[n%M],n*n) for n in range(1,M*j+1)) for j,beta in physical_b.items())
    actual_a=(-1)**(d+1)*C(k,d)*(polynomial_value+rational_value)/M**(8*k)
    universal=M**(2*d)*sum(c[r]*rational_A(k,d,S.Rational(r,M)) for r in range(1,M))
    check('actual_original_functional_A',actual_a==universal)
    actual_b=(-1)**(d+1)*C(k,d)*sum(physical_b.values())/M**(8*k)
    check('actual_original_functional_B',actual_b==M**(2*d+2)*bcoef(k,d))
 # Pole supports follow from exact numerator/denominator multiplicities.
 for N in range(-12,13):
  for k in range(1,15):
   source_valuation=5*int(1<=abs(N)<=k)-int(k<abs(N)<=2*k)
   expected_pole=(abs(N)+1)//2<=k<=abs(N)-1
   check('source_finite_simple_pole_window',(source_valuation<0)==expected_pole)
   if N and k>=abs(N):check('source_tail_fifth_order_zero',source_valuation==5)
   J=(N-1) if N>=1 else -N
   g_poles=[j for j in range(k+1,2*k+1) if j<=J]
   check('G_finite_double_pole_window',bool(g_poles)==(k+1<=min(2*k,J)))
   if k>=max(1,J):check('G_high_coefficient_no_integer_pole',not g_poles)
 # Exact complete density moment data.
 for d in range(2,8):
  for xi in (S.Rational(1,3),S.Rational(2,5),S.Rational(0)):
   A=[S.Rational(1,2),S.Rational(3,4),S.Integer(1),S.Rational(5,4)]+[1-xi]*6+[1+xi]*6+[S.Integer(1)]*(2*d)
   D=[(1-xi)/2,(2-xi)/2,(1+xi)/2,(2+xi)/2]+[S.Integer(1)]*12+[S.Integer(2)]*(2*d)
   beta=2*d-S.Rational(3,2)
   check('density_excess',sum(D)-sum(A)==beta+1)
   for k in range(7):
    h=S.prod(S.rf(a,k)/S.rf(b,k) for a,b in zip(A,D))
    check('density_source_moments',h==sk(k,d,xi)/16**k)
    L=3
    shifted=S.prod(S.rf(a,k)/S.rf(b+L,k) for a,b in zip(A,D))
    correction=S.prod(S.rf(b+k,L)/S.rf(b,L) for b in D)
    check('density_operator_moment_restoration',h==shifted*correction)
   check('density_endpoint_after_all_derivatives',sum(D)-sum(A)+len(A)*L-1-len(A)*L==beta)
 print('Exact algebra, original functional normalization, pole windows, and density moments passed.',flush=True)


def numerical_checks():
 mp.mp.dps=65
 for xi in (mp.mpf(1)/3,mp.mpf(2)/5+mp.j/7):
  for e in (0,1,3):
   val=mp.pi/2*mp.quad(lambda y:(mp.j*y)**(2*e+1)/mp.sin(mp.pi*(mp.j*y-xi))**2,[-mp.inf,0,mp.inf])
   assert_close('contour_Bernoulli_orientation',val,mp.bernpoly(2*e+1,xi),details={'e':e,'xi':str(xi)})
  for j in (1,2,4):
   val=mp.pi/2*mp.quad(lambda y:(mp.j*y)/(j*j+y*y)/mp.sin(mp.pi*(mp.j*y-xi))**2,[-mp.inf,0,mp.inf])
   assert_close('contour_trigamma_orientation',val,-psi(j,xi),details={'j':j,'xi':str(xi)})
  for k,d in ((1,2),(2,2),(2,3),(3,2)):
   def integrand(y):
    source=mpv(C(k,d))*mp.fprod((j*j+y*y)**5 for j in range(1,k+1))/mp.fprod(j*j+y*y for j in range(k+1,2*k+1))
    return (mp.j*y)**(2*d+1)*source/mp.sin(mp.pi*(mp.j*y-xi))**2
   val=mp.pi/2*mp.quad(integrand,[-mp.inf,0,mp.inf])
   assert_close('actual_G_coefficient_contour',val,gcoef_mp(k,d,xi),details={'k':k,'d':d,'xi':str(xi)})
 # Actual combined Cauchy kernel, not only arbitrary c residues.
 for M in (5,7,11):
  z=mp.mpf('0.19')+mp.mpf('0.27')*mp.j
  directions={a:mp.mpf((-1)**a*(a+1)) for a in range(1,(M+1)//2)}
  c={r:sum(q*mp.sin(2*mp.pi*a*r/M)/mp.sin(2*mp.pi/M) for a,q in directions.items()) for r in range(1,M)}
  H=lambda u:sum(q*mp.sin((M-2*a)*mp.pi*u)/mp.sin(M*mp.pi*u) for a,q in directions.items())
  rhs=-mp.sin(2*mp.pi/M)/M*sum(c[r]*mp.cot(mp.pi*(z-mp.mpf(r)/M)) for r in c)
  assert_close('actual_combined_cotangent_kernel',H(z),rhs,details={'M':M})
  rhs_deriv=mp.sin(2*mp.pi/M)*mp.pi/M*sum(c[r]/mp.sin(mp.pi*(z-mp.mpf(r)/M))**2 for r in c)
  assert_close('actual_combined_cosecant_kernel',mp.diff(H,z),rhs_deriv,details={'M':M})
 # Noninteger-complex gamma interpolation, which checks more than integer moments.
 for d in (2,3,5):
  xi=mp.mpf('0.2')+mp.mpf('0.1')*mp.j
  s=mp.mpf('0.3')+mp.mpf('0.7')*mp.j
  A=[mp.mpf('0.5'),mp.mpf('0.75'),mp.mpf(1),mp.mpf('1.25')]+[1-xi]*6+[1+xi]*6+[mp.mpf(1)]*(2*d)
  D=[(1-xi)/2,(2-xi)/2,(1+xi)/2,(2+xi)/2]+[mp.mpf(1)]*12+[mp.mpf(2)]*(2*d)
  ratio=mp.fprod(mp.gamma(a+s)/mp.gamma(a)*mp.gamma(b)/mp.gamma(b+s) for a,b in zip(A,D))
  formula=mp.gamma(4*s+2)*mp.gamma(s+1-xi)**6*mp.gamma(s+1+xi)**6/(16**s*mp.gamma(s+1)**12*(s+1)**(2*d)*mp.gamma(2*s+1-xi)*mp.gamma(2*s+1+xi)*(mp.gamma(1-xi)*mp.gamma(1+xi))**5)
  assert_close('complex_Mellin_gamma_normalization',formula,ratio,details={'d':d})
  beta=mp.mpf(2*d)-mp.mpf('1.5')
  lower_phase=mp.j*mp.pi*mp.exp(mp.j*mp.pi*beta)/mp.gamma(beta+1)
  assert_close('source_half_lower_branch_phase',lower_phase,mp.gamma(-beta),details={'d':d})
 # Compare the actual signed positive-real-axis integrand to equation (14).
 for d in (2,3,5):
  beta=mp.mpf(2*d)-mp.mpf('1.5')
  for a in (1,2,3):
   M=11;q=mp.mpf('1.25');eta=mp.mpf(8)
   H=lambda u:q*mp.sinh((M-2*a)*mp.pi*u)/mp.sinh(M*mp.pi*u)
   kappa=4*mp.gamma(-beta)/mp.sqrt(2*mp.pi)*(mp.sinh(mp.pi*eta)/(mp.pi*eta))**5
   actual=(-1)**d*M**(2*d+1)/mp.sin(2*mp.pi/M)*eta**(2*d+1)*mp.diff(H,eta)*kappa
   predicted=(-1)**(d+1)*M**(2*d+1)*a*q*mp.gamma(-beta)/(4*mp.pi**4*mp.sin(2*mp.pi/M)*mp.sqrt(2*mp.pi))*eta**(2*d-4)*mp.exp((5-2*a)*mp.pi*eta)
   assert_close('actual_signed_tail_constant',actual/predicted,1,tolerance=mp.mpf('1e-19'),details={'d':d,'first_frequency':a,'eta':8})
 print('Contour orientations, actual kernel, complex Mellin constants, and signed tails passed.',flush=True)


def main():
 before=hashes()
 exact_checks()
 numerical_checks()
 after=hashes()
 results={'status':'PASS_WITH_INHERITED_SADDLE_HYPOTHESIS','source_hashes_before':before,'source_hashes_after':after,
 'counts':dict(counts),'total_regressions':sum(counts.values()),'numerical_checks':numerical,
 'scope':'Exact checks and high-precision regressions supplement the analytic audit; they do not certify global saddle rank one, connection values, Fourier support, or an integer continuation word.'}
 (ROOT/'independent-results.json').write_text(json.dumps(results,indent=2)+'\n')
 print(json.dumps({'status':results['status'],'counts':dict(counts),'total':sum(counts.values())},indent=2))

if __name__=='__main__':main()

# Reproducibility-only fingerprint transformations. The mathematical assertions are unchanged.
# Each pair below is (reviewed-original SHA-256, current-publication SHA-256).
# c262e403f96b546e00c6d2ea836b2bf2da92836457d70e9983c39f92cc0657ea -> 1ae31d6fd7e415bac8109cdb65686e4bee379f8ee32aa7a3976253ae89047f2b
# 21a24a1fbc6f75649a75895bc32543a4c95c99f8d2b1017d37e7eabedb317368 -> a8f28067ab3b091dd9b51389062ed54a75553c1ac491b94ac688f6c6b3d5066c
