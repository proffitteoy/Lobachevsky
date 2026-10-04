#!/usr/bin/env python3
"""Light exact identities and labelled numerical regression; no determinant scan."""
from fractions import Fraction as Q
from pathlib import Path
import json
import sympy as S
import mpmath as mp

x,t,d,p,k,c3,c4=S.symbols('x t d p k c3 c4')
lam=16*x**3/((1-x)**3*(1+3*x))
assert S.factor(S.diff(lam,x)-48*x*x*(x+1)**2/((1-x)**4*(3*x+1)**2)) == 0
assert S.factor((lam-2)*((1-x)**3*(1+3*x))/2) == 3*x**4+6*x*x-1
logistic=S.series(1/(1+S.exp(d*t)),t,0,7).removeO()
assert S.expand(logistic-(S.Rational(1,2)-d*t/4+d**3*t**3/48-d**5*t**5/480)) == 0
S1=3*(1+c4/p+1/p**2)-4*k*(1+c3/p+1/p**2)
S3=27*(1+c4*p+p*p)-64*k*(1+c3*p+p*p)
C=(1+c4/p**2+1/p**4-k*(1+c3/p**2+1/p**4))/2
weights=[(3,1),(4,-k),(3*p,c4/p**2),(4*p,-k*c3/p**2),(3*p*p,1/p**4),(4*p*p,-k/p**4)]
assert S.simplify(sum(w for dd,w in weights)/2-C) == 0
assert S.simplify(sum(w*dd for dd,w in weights)-S1) == 0
assert S.simplify(sum(w*dd**3 for dd,w in weights)-S3) == 0
# Coefficient after multiplying pi/(3t) and substituting t=-pi^2/(6 log Q).
assert S.simplify((S.pi/3)*(S3/48)*(S.pi**4/36)-S.pi**5*S3/5184)==0

# Exact rational safety margins used in the proof.
assert Q(3,4)+Q(1,16)-Q(1,25)+Q(1,3)*(Q(1,4)-Q(1,5)) == Q(947,1200) < Q(4,5)
assert Q(8,9)/Q(4,5)==Q(10,9)
assert Q(13,12)<Q(10,9)
midpoint_margin=Q(16,85)-Q(2,21)
assert midpoint_margin==Q(166,1785)>Q(9,100)
# At y=1, r^3<1/4, p>=5, D>=51, |kappa|<4/3, |c_repair|<4.
full_source_error_bound=2*Q(7,3)*Q(1,4)**5/(25*Q(3,4)**2)+8*Q(1,4)**51/Q(3,4)**2
assert full_source_error_bound < Q(1,1000) < midpoint_margin
# Worst S3 ratio for p>=5 is bounded using (p²+p+1)/(p²-p+1)<=(p+1)/(p-1)<=3/2.
assert Q(27,64)*Q(3,2)<Q(10,9)
assert S.expand((p*p+p+1)*(p-1)-(p*p-p+1)*(p+1))==-2

# Exact recovery of the unshifted Hankel through the shifted moment block.
cvars=S.symbols('c1:7')
coeff=[S.Integer(0),*cvars]
A=S.Matrix([[coeff[i+j] for j in range(4)] for i in range(4)])
M=A[1:,1:];bv=A[1:,0]
assert S.expand(A.det()+(bv.T*M.adjugate()*bv)[0])==0
# The AM-GM saddle inequality is equivalently a perfect square.
v,r=S.symbols('v r', positive=True)
assert S.simplify(v/S.Integer(2)+r*r/(2*v)-r-(v-r)**2/(2*v))==0
# Small exact basis-normalization checks, not a growing Hankel determinant scan.
for dim in range(2,7):
    TT=S.zeros(dim)
    for j in range(dim):
        Pj=S.Integer(1) if j==0 else S.sqrt(2)*S.chebyshevt(j,x/3)
        for ell in range(j+1):TT[j,ell]=S.expand(Pj).coeff(x,ell)
        Qj=S.cancel((Pj-Pj.subs(x,0))/x)
        assert S.expand(Qj-sum(TT[j,ell]*x**(ell-1) for ell in range(1,j+1)))==0
    assert S.simplify(TT.det()**2-2**(S.Integer(1)-dim)*S.Rational(3,2)**(-dim*(dim-1)))==0

def chi4(m): return 0 if m%2==0 else (1 if m%4==1 else -1)
def chi3(m): return 0 if m%3==0 else (1 if m%3==1 else -1)

mp.mp.dps=60
L=(mp.polygamma(1,mp.mpf(1)/3)-mp.polygamma(1,mp.mpf(2)/3))/9
kap=mp.catalan/L

def logistic_q(q,dd):
    z=q**dd
    return z/(1+z)

def finite(p,q,kap):
    return sum((mp.mpf(chi4(m))*logistic_q(q,3*m)-kap*chi3(m)*logistic_q(q,4*m))/(m*m) for m in [1,p,p*p])

def full(p,q,kap,M=600):
    Z=2*p*p
    primes=[int(e) for e in S.primerange(2,Z+1) if e!=p]
    a3=a4=Q(1)
    for ell in primes:
        a3*=1-Q(chi3(ell),ell*ell)
        a4*=1-Q(chi4(ell),ell*ell)
    c=a3-a4
    D=1
    while D<=Z:D*=2
    h=mp.mpc(0)
    for m in range(1,M+1):
        if all(m%ell for ell in primes):
            h+=(chi4(m)*logistic_q(q,3*m)-kap*chi3(m)*logistic_q(q,4*m))/(m*m)
    repair=sum(mp.mpf(chi4(m))*logistic_q(q,3*D*m)/(m*m) for m in range(1,25))
    h+=mp.mpf(c.numerator)/c.denominator*repair
    # A conservative absolute truncation upper bound for the first sum.
    r=abs(q)
    tail=(1+abs(kap))*r**(3*(M+1))/((M+1)**2*(1-r**3)**2)
    repair_tail=4*r**(3*D*25)/(25**2*(1-r**3)**2)
    return h,tail+repair_tail

regression=[]
for p0 in [5,7,11]:
    for y0 in [mp.mpf('0.1'),mp.mpf(1),mp.mpf(3)]:
        v=mp.pi*y0/(3*(1+y0*y0));phi=mp.pi*y0*y0/(3*(1+y0*y0))
        q=mp.exp(-v+1j*phi)
        for sign in [1,-1]:
            kk=sign*kap
            baseline=logistic_q(q,3)-kk*logistic_q(q,4)
            fp,tail=full(p0,q,kk)
            hn=lambda h:mp.im((1+1j*y0)*h)
            # Direct complex evaluation vs real jump summands.
            elementary=mp.mpf(0)
            for m in [1,p0,p0*p0]:
                for dd,w in [(3*m,mp.mpf(chi4(m))/(m*m)),(4*m,-kk*chi3(m)/(m*m))]:
                    rr=mp.exp(-dd*v)
                    elementary+=w*rr*(mp.sin(dd*phi)+y0*mp.cos(dd*phi)+y0*rr)/(1+2*rr*mp.cos(dd*phi)+rr*rr)
            assert abs(elementary-hn(finite(p0,q,kk)))<mp.mpf('1e-50')
            regression.append({'p':p0,'y':str(y0),'embedding_sign':sign,
                'baseline_normalized_density':mp.nstr(hn(baseline),22),
                'finite_normalized_density':mp.nstr(elementary,22),
                'full_normalized_density_truncated':mp.nstr(hn(fp),22),
                'full_tail_bound_before_gauge':mp.nstr(tail,5)})

out={'exact_checks_pass':True,
     'exact_checks':['lambda derivative','lambda=2 quartic','logistic Taylor through t^5',
                     'one-witness C,S1,S3','inverse-log coefficient','L and kappa rational bounds',
                     'midpoint margin','uniform full-source midpoint error','S3 sign margin',
                     'exact one-border Hankel identity','TV saddle perfect-square inequality',
                     'Chebyshev determinant normalization','Chebyshev border-polynomial identity'],
     'midpoint_margin':str(midpoint_margin),'full_source_midpoint_error_bound':str(full_source_error_bound),
     'numerical_regression_is_not_the_proof':True,'regression':regression}
Path(__file__).with_name('JUMP_EXACT_CHECKS.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
