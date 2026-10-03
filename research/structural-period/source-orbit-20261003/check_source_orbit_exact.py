#!/usr/bin/env python3
"""Exact QA for the source T0-orbit theorem; no numerical fitting.

The companion-polynomial model checks the algebra, not an unproved
identification of reducible hypergeometric monodromy with that model.
The accompanying proof uses only characteristic polynomials, a rank-one
reflection, and the actual nonzero Taylor vector, so covers the resonances.
"""
from pathlib import Path
from collections import Counter
import hashlib, json, platform
import sympy as s

ROOT=Path(__file__).resolve().parent
counts=Counter()
def check(name, truth):
    assert truth, name
    counts[name]+=1

X,c,k,xi=s.symbols('X c k xi')
Q=X**4-2*c*X**2+1
H=X**2-2*c*X+1
f=s.Poly((X+1)*(X**2+1)*H**6,X)
g=s.Poly((X-1)**11*Q,X)
v=s.Poly((X-1)**10*Q,X)
E_v=s.rem(s.Poly((f.as_expr()-g.as_expr())/2,X),g)
check('actual_spectral_polynomial_degrees',f.degree()==g.degree()==15)
check('Taylor_vector_fixed_by_B',s.rem(s.Poly((X-1)*v.as_expr(),X),g).is_zero)
check('symbolic_reflection_orbit_identity',s.rem(s.Poly(v.as_expr()*E_v.as_expr()-f.eval(1)*v.as_expr()/2,X),g).is_zero)
check('identity_coefficient',s.expand(f.eval(1)/2-128*(1-c)**6)==0)
check('source_one_eigenvalue_is_separated',Q.subs(X,1)==2*(1-c))
check('resultant_Q_H',s.expand(s.resultant(Q,H,X)-4*(c-1)**2*(2*c+1)**2)==0)
check('resultant_Q_fixed_roots',s.expand(s.resultant(Q,(X+1)*(X**2+1),X)+8*(c-1)*(c+1)**2)==0)
exceptional={}
for cc,label in [(s.Integer(-1),'xi=1/2'),(s.Rational(-1,2),'xi=1/3 or 2/3'),(s.Integer(0),'xi=1/4 or 3/4'),(s.Rational(1,2),'xi=1/6 or 5/6')]:
    ff,gg=f.subs(c,cc),g.subs(c,cc)
    gcd=s.gcd(ff,gg)
    degree=s.degree(gg,X)-s.degree(gcd,X)
    check('exact_exceptional_degree',degree==(13 if cc in [-1,s.Rational(-1,2)] else 15))
    exceptional[label]={'gcd':str(s.factor(gcd)),'cyclic_dimension_lower_bound':int(degree)}

# Direct exact relation between the published coefficient ratio and the
# reduced 15F14 coefficient ratio, in variables k and xi.
for d in range(2,6):
    aa=[s.Rational(1,2),s.Rational(3,4),s.Rational(5,4)]+[1-xi]*6+[1+xi]*6
    bb=[(1-xi)/2,(2-xi)/2,(1+xi)/2,(2+xi)/2]+[s.Integer(1)]*(10-2*d)+[s.Integer(2)]*(2*d)
    hyper_ratio=16*s.prod(k+a for a in aa)/((k+1)*s.prod(k+b for b in bb))
    published_ratio=s.prod(4*k+i for i in range(2,6))/(k+1)**12*((k+1)/(k+2))**(2*d)*((k+1)**2-xi**2)**6/(((2*k+1)**2-xi**2)*((2*k+2)**2-xi**2))
    check('all_parameter_reduced_hypergeometric_ratio',s.cancel(hyper_ratio-published_ratio)==0)
    check('reduced_parameter_counts',len(aa)==15 and len(bb)==14)
    check('nonintegral_excess',s.simplify(sum(bb)-sum(aa))==2*d-s.Rational(3,2))

def actual_coeff(K,d,loc):
    R=s.prod((j*j-loc*loc)**6 for j in range(1,K+1))/s.prod(j*j-loc*loc for j in range(1,2*K+1))
    return s.factorial(4*K+1)*R/(s.factorial(K)**12*(K+1)**(2*d))

for loc in [s.Rational(1,3),s.Rational(1,2),s.Rational(2,3),s.Rational(1,5),s.Rational(2,7),s.Rational(3,8)]:
    for K in range(9):
        for d in [2,3,4,5,6,9,21]:
            check('actual_d_intertwiner_coefficients',(K+1)**(2*d-4)*actual_coeff(K,d,loc)==actual_coeff(K,2,loc))
            check('source_coefficients_are_nonzero',actual_coeff(K,d,loc)!=0)

out={'status':'PASS','published_revision':'a6de667a7dd06689197857a694dc3715f52d077e',
     'counts':dict(counts),'exact_assertions':sum(counts.values()),
     'symbolic_coefficient':'f(1)/2 = 128(1-c)^6 = 8192 sin(pi xi)^12',
     'exceptional_cases':exceptional,
     'environment':{'python':platform.python_version(),'sympy':s.__version__},
     'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
     'scope':'Exact algebra and coefficient QA. Actual analytic monodromy follows from the written rank-one proof; no source-to-saddle connection or conjecture proof is claimed.'}
(ROOT/'source-orbit-exact-results.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
