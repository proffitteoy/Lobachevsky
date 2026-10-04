import sympy as s,json
from pathlib import Path
v,u=s.symbols('v u');D=v**4-2*v**3+2*v*v+2*v+1
P3=s.expand(D*(1-v)**2*(1+v*v));den5=(1-v)*(1+v*v)**2
assert s.expand(D-3*v-den5-v**5)==0
assert s.Poly(P3-1,v).nth(1)==s.Poly(P3-1,v).nth(2)==0
assert s.Poly(P3-1,v).nth(3)==-4
assert s.gcd(D,D-3*v,v)==1
assert s.gcd(D*(D-3*v),(1-v)*(1+v*v),v)==1
assert s.gcd(D,s.diff(D,v),v)==1
assert s.gcd(D-3*v,s.diff(D-3*v,v),v)==1
# Independent quotient-algebra matrix evaluation of the P6 norm.
I=s.eye(3);a=1-3*u
X=s.Matrix([[0,0,-u*(4*u-1)/a],[1,0,-u*(8*u-1)/a],[0,1,-u*(5-12*u)/a]])
clean=lambda M:M.applyfunc(s.factor)
A=27*X**4-18*X**3-6*X**2+2*X-I
B=27*X**4+18*X**3-6*X**2-2*X-I
# P6/r, with w/r²=(1-x-8u)/(1+x).
num=clean((I-X)*B*((1-8*u)*I-X)-(I+X)**2*A)
den=64*X**3*(I-X*X)**2*(I+X)
norm=s.factor(num.det()/den.det()/(1-3*u))
assert s.factor(norm-(1-3*u)**8/(1-4*u)**6)==0
out={'status':'PASS','P3':str(P3),'P5_identity':True,'orders':[3,5],'divisor_independent':True,'Norm_P6':str(norm),'scope':'All equalities exact; infinite log-type and Hensel-window independence are proved in prose'}
Path(__file__).with_name('rational-log-aux-results.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
