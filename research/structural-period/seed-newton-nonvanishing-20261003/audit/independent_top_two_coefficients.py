#!/usr/bin/env python3
"""Independent leading-two-coefficient construction, without author imports."""
from pathlib import Path
import sympy as s,json,hashlib
ROOT=Path(__file__).resolve().parent.parent
raw=ROOT/'telescoper_e0.json';j=json.loads(raw.read_text());v,k,c,z=s.symbols('m k c z')
P=[s.Poly(s.sympify(x),v) for x in j['P']]
Q=s.Poly(sum(s.sympify(x)*k**i for i,x in enumerate(j['Q'])),v)
q=Q.nth(17);u=Q.nth(16)
assert Q.degree()==17 and q==125605249142400
ps=[p.nth(11) for p in P];pt=[p.nth(10) for p in P]
assert all(p.degree()==11 for p in P)
N0=-27*q;N1=-27*(20*q+u)
H0=256*q;H1=256*(u+(s.Rational(21,2)-k)*q)
cs=[-N0*ps[0],H0*ps[0]-N0*ps[1],H0*ps[1]-N0*ps[2],H0*ps[2]]
ct=[-N0*pt[0]-N1*ps[0],
 H0*(pt[0]+11*ps[0])+H1*ps[0]-N0*pt[1]-N1*ps[1],
 H0*(pt[1]+11*ps[1])+H1*ps[1]-N0*pt[2]-N1*ps[2],
 H0*(pt[2]+11*ps[2])+H1*ps[2]]
A=s.factor(sum(z**(3-i)*cs[i] for i in range(4)))
B=s.expand(sum(z**(3-i)*(ct[i]+32*(c-i)*cs[i]) for i in range(4)))
expected=-150022909575682560000*(z+432)*(27*z+256)*(432*z-1)
assert s.expand(A-expected)==0
rho=s.Rational(1,432);ratio=s.factor(B.subs(z,rho)/(rho*s.diff(A,z).subs(z,rho)))
assert ratio==s.Rational(63,2)
# Direct ordinary-derivative local indicial quotient: s-31+ratio.
exponent=31-ratio;assert exponent==s.Rational(-1,2)
# Binomial-transform singularities, all exact.
old=[s.Rational(1,432),s.Rational(-432),-s.Rational(256,27)]
new=[s.factor(w/(1-w)) for w in old]
assert new==[s.Rational(1,431),-s.Rational(432,433),-s.Rational(256,283)]
assert new[0]<abs(new[1]) and new[0]<abs(new[2]) and new[0]<1
out={'status':'PASS','method':'top two coefficients only, independently combined from original telescoper; no author module imported','source_sha256':hashlib.sha256(raw.read_bytes()).hexdigest(),'top_theta_coefficient':str(A),'indicial_ratio':str(ratio),'noninteger_exponent':str(exponent),'transformed_singularities':list(map(str,new)),'scope':'exact operator/Frobenius input checks; analytic continuation and dominance audited in the companion written report'}
(Path(__file__).resolve().parent/'independent-top-two-results.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
