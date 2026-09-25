"""Finite exact regressions and numerical sanity checks, not a conjecture proof."""
from fractions import Fraction as F
from math import comb, gcd, log
from pathlib import Path
import json
import mpmath as mp
import sympy as sp
from cheb_probe import weights, b12, ideal_data
from split_probe import split12, small_approximant

mp.mp.dps=100
OUT=Path(__file__).parent

def mpf(q):
    return mp.mpf(q.numerator)/q.denominator

def run():
    checks={}
    t,z=sp.symbols('t z')
    for n in range(16):
        poly=sp.Poly((1+sp.chebyshevt(n,1+2*t))/2,t)
        assert [int(poly.nth(j)) for j in range(n+1)]==weights(n)
    checks['chebyshev_weights_exact_degrees_0_to_15']='passed'
    # Exact generating-function transform on arbitrary rational test moments.
    nmax=9
    s=[sp.Rational(1,(j+1)**2) for j in range(nmax+1)]
    T=4*z/(1-z)**2
    rhs=s[0]/(1-z)+(1+z)/(4*(1-z))*sum(s[j]*T**j for j in range(1,nmax+1))
    rhs=sp.series(rhs,z,0,nmax+1).removeO().expand()
    for n in range(nmax+1):
        assert rhs.coeff(z,n)==sum(w*s[j] for j,w in enumerate(weights(n)))
    checks['holonomic_transform_exact_degrees_0_to_9']='passed'
    # Ring index checks: denominator ideal as multiplication kernel modulo D.
    count=0
    for D in range(1,21):
        for a,b in [(1,0),(0,1),(1,1),(2,1),(1,2),(4,3),(7,-2)]:
            if gcd(gcd(abs(a),abs(b)),D)!=1:
                continue
            _,norm,_=ideal_data(F(a,D),F(b,D))
            kernel=sum((a*u+3*b*v)%D==0 and (b*u+a*v)%D==0
                       for u in range(D) for v in range(D))
            assert norm*kernel==D*D
            count+=1
    checks['quadratic_denominator_ideal_exact_cases']=count
    # Legendre leading-coefficient integral identity used in the all-degree proof.
    x=sp.symbols('x'); a=sp.Rational(1,4); length=sp.Rational(1,2)
    for d in range(1,13):
        L=sp.legendre(d,2*(x-a)/length-1)
        got=sp.integrate(x**d*L,(x,a,a+length))
        expect=length**(d+1)/((2*d+1)*comb(2*d,d))
        assert sp.simplify(got-expect)==0
    checks['legendre_identity_exact_degrees_1_to_12']='passed'
    # Independent high-precision comparison to the target Fourier periods.
    G=mp.catalan
    L3=(mp.zeta(2,mp.mpf(1)/3)-mp.zeta(2,mp.mpf(2)/3))/9
    target1=4*G/3+3*mp.sqrt(3)*L3/8
    target5=4*G/3-3*mp.sqrt(3)*L3/8
    target_fourier1=2*mp.im(mp.polylog(2,mp.exp(mp.pi*1j/6)))
    assert abs(target1-target_fourier1)<mp.mpf('1e-95')
    regression=[]
    for n in [1,2,3,5,7,11,17,31,61]:
        sx,sy,de,A=split12(n)
        b1=mpf(sx)+mp.sqrt(3)*mpf(sy)
        b5=mpf(sx)-mp.sqrt(3)*mpf(sy)
        assert abs(b1-target1)<mpf(de) and abs(b5-target5)<mpf(de)
        b4,e4,_=small_approximant(4,n)
        b6,e6,_=small_approximant(6,n)
        assert mpf(b4)>G and mpf(b6)<mp.mpf(3)*L3/2
        ox,oy,Aold=b12(n)
        w=weights(n)
        J=sum((F((-1)**j*w[j],(3+6*j)**2) for j in range(n+1)),F(0))
        olderr=4*J/Aold
        assert abs(mpf(ox)+mp.sqrt(3)*mpf(oy)-target1)<mpf(olderr)
        regression.append({'degree':n,'split_actual_max_error':mp.nstr(max(abs(b1-target1),abs(b5-target5)),25),
                           'split_rational_bound':mp.nstr(mpf(de),25)})
    checks['numerical_period_checks']=regression
    # All-order cotangent recurrence; finite computations only audit indexing.
    y=sp.symbols('y'); P=y; polys=[]
    for k in range(11):
        poly=sp.Poly(P,y)
        assert all(ex[0]%2==1 and coeff>0 for ex,coeff in poly.terms())
        value=sp.expand(P.subs(y,2+sp.sqrt(3)))
        aa=sp.simplify((value+value.xreplace({sp.sqrt(3):-sp.sqrt(3)}))/2)
        bb=sp.simplify((value-value.xreplace({sp.sqrt(3):-sp.sqrt(3)}))/(2*sp.sqrt(3)))
        assert aa.is_positive and bb.is_positive and aa.is_Rational and bb.is_Rational
        polys.append({'k':k,'P':str(P),'A':str(aa),'B':str(bb)})
        P=sp.expand((1+y*y)*sp.diff((1+y*y)*sp.diff(P,y),y)/4)
    checks['cotangent_polynomials']=polys
    # An explicit source-audit counterexample: NOT a disproof of its headline theorem.
    i=sp.symbols('i')
    rational=(2*i+3)*(2*i+5)**2/(2*i+1)**2
    assert sp.limit((i+sp.Rational(1,2))**2*rational,i,-sp.Rational(1,2))!=0
    false_vanishing=sum(F((-1)**j*comb(4,j)*(2*j+3)*(2*j+5)**2,(2*j+1)**2) for j in range(5))
    assert false_vanishing!=0
    checks['sun_2609_04176_v1_page4_counterexample']={
        'parameters':{'B':2,'S':1,'a':0,'j':1},
        'rational_function':str(rational),'claimed_zero_finite_difference':str(false_vanishing)}
    phi=(1+mp.sqrt(5))/2; beta=phi**-5; R=16/beta
    def left(alpha):
        return -mp.log(16*(1+alpha))+alpha*mp.log(alpha/(1+alpha))
    def right(alpha):
        return mp.log(beta)+alpha*mp.log(16*beta-1)
    alpha=mp.findroot(lambda aa:left(aa)-right(aa),(3,4))
    def data(aa):
        lm=mp.log(beta) if aa==0 else max(left(aa),right(aa))
        E=mp.log(16)+4*(1+aa)+lm
        kappa=(mp.log(R)+aa*mp.log(1+R)-mp.log(16)-lm)/(4*(1+aa)+mp.log(R)+aa*mp.log(1+R))
        return {'alpha':mp.nstr(aa,25),'log_M':mp.nstr(lm,25),'cleared_form_exponent_per_n':mp.nstr(E,25),
                'certified_quotient_exponent_lower_bound':mp.nstr(kappa,25)}
    checks['catalan_filter']={'beta':mp.nstr(beta,30),'all_positive_polynomial_growth_lower_exponent':mp.nstr(4+mp.log(4*beta),30),
                            'original':data(mp.mpf(0)),'optimized':data(alpha)}
    checks['status']='Finite checks passed. No proof of Milnor B or N=12 is claimed.'
    (OUT/'verification_results.json').write_text(json.dumps(checks,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({'exact_index_cases':count,'catalan_filter':checks['catalan_filter'],
                     'sun_counterexample':checks['sun_2609_04176_v1_page4_counterexample'],
                     'status':checks['status']},ensure_ascii=False,indent=2))
if __name__=='__main__':run()
