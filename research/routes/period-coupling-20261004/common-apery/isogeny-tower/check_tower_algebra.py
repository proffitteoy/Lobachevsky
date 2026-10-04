import sympy as s,json
from pathlib import Path
x,w=s.symbols('x w');K=s.QQ.frac_field(x);mod=s.Poly(w*w-(1-x*x)*(1-9*x*x),w,domain=K)
def red(f):
 n,d=s.fraction(s.cancel(f));return s.factor((s.Poly(n,w,domain=K)*s.invert(s.Poly(d,w,domain=K),mod)).rem(mod).as_expr())
z=(1-3*x*x-w)/2;h=(5-9*x*x+3*w)/8;D=(1-x)**3*(1+3*x);S=(1+x)*w/((1-x)**2*(1+3*x));y=(1-S)/8;a=(1+S)/2
r1_over_r=red((1-x)*a/((1-z)*h))
assert red(D*a*a-(1-z)**3*(1+3*z)*h*h)==0
assert red(h*(5-9*x*x-3*w)/2)==1
print('z=',z,'\nh=',h,'\na=',red(a),'\nr1/r=',r1_over_r,'\ns1^2=',red((1+z)*(1-3*z)))
# Legendre quadratic transformation: lambda_1=((1-sqrt(1-lambda))/(1+sqrt(1-lambda)))^2.
lam=lambda t:16*t**3/((1-t)**3*(1+3*t))
assert red(lam(z)-((1-S)/(1+S))**2)==0
# The homogeneous ODE is stable under x->z with gauge J=1/a.
def diff(f):return red(s.diff(f,x)+s.diff(f,w)*(-10*x+18*x**3)/w)
p=lambda t:(3*t**3-9*t**2-3*t+1)/(t*(t-1)*(t+1)*(3*t-1))
q=lambda t:36*t*(t+1)/((t-1)**2*(3*t-1)*(3*t+1)**2)
J=red(1/a);zp=diff(z);zpp=diff(zp);Jp=diff(J);Jpp=diff(Jp)
# y=J f(z) gives L_x y=J z'^2 L_z f when both coefficients vanish.
assert red(2*Jp*zp+J*zpp+p(x)*J*zp-J*zp*zp*p(z))==0
assert red(Jpp+p(x)*Jp+q(x)*J-J*zp*zp*q(z))==0
out={'PASS':True,'x_next':str(z),'h':str(h),'a=F_next/F':str(red(a)),'r_next/r':str(r1_over_r),'s_next_squared':str(red((1+z)*(1-3*z))),'J=F/F_next':str(J),'Landen_lambda_identity':True,'same_monic_Legendre_operator':True}
path=Path(__file__).resolve().parent;(path/'TOWER_ALGEBRA_EXACT.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
