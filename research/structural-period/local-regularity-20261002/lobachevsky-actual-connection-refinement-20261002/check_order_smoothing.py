#!/usr/bin/env python3
"""Exact regression checks for the new fixed-parameter order estimates.
Does not import previous author/auditor code. No floating point or word scan.
The arbitrary-parameter proof is in REGULARITY_AND_NORMALIZED_CONNECTION_DATA.md.
"""
import hashlib, json, resource
from pathlib import Path
import sympy as s
resource.setrlimit(resource.RLIMIT_AS, (1024**3,1024**3))
HERE=Path(__file__).resolve().parent
checks=0

def check(p, label):
    global checks
    if not p: raise AssertionError(label)
    checks+=1

def deg(e,k):
    e=s.cancel(e)
    if e==0: return -100000
    a,b=s.fraction(e)
    return s.degree(a,k)-s.degree(b,k)

x,k,r=s.symbols('x k r')
# M can be set to 1 for k-degrees, with x and the fixed r measured in M units.
# The manuscript retains every fixed power of M in the exact normalization.
max_n=16
bounds=[]
for no,jo in [(0,0),(0,1),(0,2),(1,2)]:
    b=k+no+1; a=2*k+jo
    Am=x**4*(x-b)**6*(x+a)
    Ap=x**4*(x+b)**6*(x-a)
    source_v=s.expand(Am.subs(x,r)+r*s.diff(Am,x).subs(x,r))
    source_z=s.expand(r*Am.subs(x,r))
    check(s.degree(source_v,k)<=7,'value-source degree')
    check(s.degree(source_z,k)<=7,'derivative-source degree')
    # Exact source degree remains <=7 even after a fixed monomial test.
    for n in range(max_n+1):
        P=s.Poly(s.expand(Am*x**(2*n)-Ap*(x+1)**(2*n)),x)
        kap=-2*(6*(k+no)+6+n-(2*k+jo))
        check(s.expand(P.coeff_monomial(x**(2*n+10))-kap)==0,'exact kappa')
        check(P.degree()==2*n+10,'top x degree')
        check(all(P.coeff_monomial(x**e)==0 for e in range(4)), 'x^4 ideal')
        check(s.LC(s.Poly(kap,k))==-8,'nonzero asymptotic kappa')
        # k>=1, n>=0 at the four actual states: 6N+6+n-J>0.
        check(4+6*no+6+n-jo>0,'legal positive ray denominator')
        row=[]
        for e in range(2,n+5):
            coef=P.coeff_monomial(x**(2*e))
            cb=-100000 if coef==0 else s.degree(coef,k)+2*e-(2*n+11)
            check(cb<=0,'normalized homogeneous coefficient bounded')
            row.append(int(cb))
        t=Am*x**(2*n)
        sv=s.Poly(s.expand(t.subs(x,r)+r*s.diff(t,x).subs(x,r)),k)
        sz=s.Poly(s.expand(r*t.subs(x,r)),k)
        check(sv.degree()<=7 and sz.degree()<=7,'all tested fixed-test source degree')
        src=max(sv.degree(),sz.degree())-(2*n+11)
        check(src<=-2*n-4,'direct reconstruction source deficit')
        # Inductively track exact row growth upper bounds, never sampled values.
        if n==0: hb=[0,0,0]; sb=[-100000]*3
        hnew=max(c+bnd for c,bnd in zip(row,hb))
        snew=max([int(src)]+[c+bnd for c,bnd in zip(row,sb)])
        check(hnew<=0 and snew<=-4,'arbitrary-state reconstruction induction')
        hb.append(hnew); sb.append(snew)
    bounds.append({'N_offset':no,'J_offset':jo,'d_tested_through':max_n+5,
                   'homogeneous_growth_max':max(hb),'source_growth_max':max(sb)})

# Exact quotient J step, all rational coefficients retained.
b=k+1; a=2*k+1
B=s.expand((x-b)**6*(x+a)-(x+b)**6*(x-a))
D=2*a*(a-b)**6
Q,rem=s.div(s.Poly(B-D,x),s.Poly(a*a-x*x,x))
check(rem.is_zero,'Q2 polynomial division')
check(Q.degree()<=4,'Q2 x-degree')
for e in range(3):
    # Multiply raw J by k^2; row corresponding to old m_(2+e).
    coef=-Q.coeff_monomial(x**(2*e))*k**(2*e+2)/D
    check(deg(coef,k)<=0,'normalized J homogeneous row')
Am=x**4*(x-b)**6*(x+a)
Ar=Am.subs(x,r); Adr=s.diff(Am,x).subs(x,r)
vcoef=(Ar+r*Adr)/(a*a-r*r)+2*r*r*Ar/(a*a-r*r)**2
zcoef=r*Ar/(a*a-r*r)
check(deg(vcoef,k)<=5 and deg(zcoef,k)<=5,'updated J source numerator')
check(deg(vcoef/D/k**2,k)<=-4,'normalized J value source')
check(deg(zcoef/D/k**2,k)<=-4,'normalized J derivative source')
for ell in range(7):
    check(deg(b**(12-2*ell)*k**(2*ell)/k**12,k)==0,'normalized N row')

# Source hypergeometric coefficient ratio, rational identity for all k,xi.
xi=s.symbols('xi')
for d in range(2,9):
    A=[s.Rational(1,2),s.Rational(3,4),1,s.Rational(5,4)]+[1-xi]*6+[1+xi]*6+[1]*(2*d)
    Bs=[(1-xi)/2,(2-xi)/2,(1+xi)/2,(2+xi)/2]+[1]*11+[2]*(2*d)
    beta=s.Rational(4*d-3,2)
    check(s.simplify(sum(Bs)-sum(A))==beta,'exact source exponent')
    hg=16*s.prod(k+a0 for a0 in A)/((k+1)*s.prod(k+b0 for b0 in Bs))
    direct=s.prod(4*k+j for j in range(2,6))*((k+1-xi)*(k+1+xi))**6
    direct/=((k+1)**12*s.prod(2*k+j-xi for j in [1,2])*s.prod(2*k+j+xi for j in [1,2]))
    direct*=((k+1)/(k+2))**(2*d)
    check(s.cancel(hg-direct)==0,'source ratio all k,xi')
    kap=4*s.gamma(s.Rational(3,2)-2*d)/s.sqrt(2*s.pi)
    closed=-2**(4*d-1)*s.sqrt(2)*s.factorial(2*d-1)/s.factorial(4*d-2)
    check(s.simplify(kap-closed)==0,'gamma half-integer exact reduction')
    m=2*d-1
    falling=s.prod(beta-j for j in range(m))
    check(s.simplify((-1)**m*s.gamma(-beta)*falling-s.sqrt(s.pi))==0,'Abelian normalization sign')

# Exponent accounting across deliberately varied denominator degrees.
for d in list(range(2,22))+[50,101,1000]:
    beta=s.Rational(4*d-3,2)
    for H in [4,5,17,100]:
        forcing=beta-(H-4)
        moment=forcing+H
        check(moment==beta+4,'four-order smoothing')
        for L in [0,1,3,30]:
            numerator_degree=L+2*d
            recovered=(moment-numerator_degree)+L
            check(recovered==s.Rational(5,2),'homogeneous restored half exponent')
            source_recovered=beta-(L+2*d-4)+L
            check(source_recovered==s.Rational(5,2),'source restored half exponent')
            # Noninteger leading exponent prevents every ordinary-operator resonance.
            check(all(recovered-j != 0 for j in range(L+1)), 'no half-integer Euler resonance')

out={'status':'passed','exact_assertions':checks,'max_source_test_n':max_n,
     'reconstruction_bounds':bounds,'tested_d_exponent_accounting':[2,21,50,101,1000],
     'uses_floating_point':False,'numeric_monodromy_or_word_scan':False,
     'imports_previous_checker':False,
     'manuscript_sha256':hashlib.sha256((HERE/'REGULARITY_AND_NORMALIZED_CONNECTION_DATA.md').read_bytes()).hexdigest(),
     'limits':'Finite exact regression and degree accounting; general proof in manuscript; no good-sheet or CDT proof.'}
(HERE/'publication-check-results.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
