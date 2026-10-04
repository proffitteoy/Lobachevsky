import sympy as s,json
from pathlib import Path
x,u=s.symbols('x u');Q=576*u**3+48*u*u-148*u+27
f=(1-3*u)*x**3+u*(5-12*u)*x*x+u*(8*u-1)*x+u*(4*u-1)
xc=-3*(32*u*u+24*u-7)/19
D=(1-x)**3*(1+3*x);la=16*x**3/D
p=s.factor((1-2*la)*s.diff(la,x)/(la*(1-la))-s.diff(la,x,2)/s.diff(la,x))
q=s.factor(-s.diff(la,x)**2/(4*la*(1-la)))
def rem(a):
 a=s.cancel(a);n,d=s.fraction(a)
 return s.rem(s.rem(n,Q,u)*s.invert(d,Q,u),Q,u).factor()
assert rem(f.subs(x,xc))==0
assert rem(s.diff(f,x).subs(x,xc))==0
for a in [s.diff(f,u),s.diff(f,x,2),q]: assert rem(a.subs(x,xc))!=0
ratio=s.diff(f,x,3)/s.diff(f,x,2)-3*s.diff(f,x,u)/s.diff(f,u)
E=rem((ratio-s.diff(q,x)/q+p).subs(x,xc))
expect=-(81792*u*u+20532*u-8335)/4332
assert s.factor(E-expect)==0
assert s.gcd(s.fraction(E)[0],Q,u)==1
out={'status':'PASS','method':'independent implicit differentiation and Legendre pullback','critical_x':str(xc),'obstruction_remainder':str(E),'gcd_with_Q':1,'scope':'Conditional on a nonzero homogeneous difference between continued germs; does not certify that path difference is nonzero'}
Path(__file__).with_name('local-trace-descent-results.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
