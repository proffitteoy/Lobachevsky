import sympy as s
x,u=s.symbols('x u');Q=576*u**3+48*u**2-148*u+27
f=(1-3*u)*x**3+u*(5-12*u)*x*x+u*(8*u-1)*x+u*(4*u-1)
p=(3*x**3-9*x*x-3*x+1)/(x*(x-1)*(x+1)*(3*x-1));q=36*x*(x+1)/((x-1)**2*(3*x-1)*(3*x+1)**2)
xc=-3*(32*u*u+24*u-7)/19
assert s.rem(s.together(f.subs(x,xc)).as_numer_denom()[0],Q,u)==0
assert s.rem(s.together(s.diff(f,x).subs(x,xc)).as_numer_denom()[0],Q,u)==0
E=s.diff(f,x,3)/s.diff(f,x,2)-3*s.diff(f,x,u)/s.diff(f,u)-s.diff(q,x)/q+p
num,den=s.fraction(s.cancel(E.subs(x,xc)));n=s.rem(num,Q,u);d=s.rem(den,Q,u)
EE=s.factor(s.rem(n*s.invert(d,Q,u),Q,u));want=-(81792*u*u+20532*u-8335)/4332
assert s.simplify(EE-want)==0
assert s.gcd(n,Q)==1
for g in [q,s.diff(f,u),s.diff(f,x,2)]:
 nu,de=s.fraction(s.cancel(g.subs(x,xc)))
 assert s.gcd(nu,Q)==1 and s.gcd(de,Q)==1
print('PASS: critical x =',xc)
print('PASS: descent jet obstruction E =',EE)
print('PASS: no zero or undefined value at any root of Q')
