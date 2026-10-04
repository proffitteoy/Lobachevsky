#!/usr/bin/env python3
import sympy as s,json
from pathlib import Path
x,w,t=s.symbols('x w t');B=(1-x*x)*(1-9*x*x)
ring=s.QQ.frac_field(x);mod=s.Poly(w*w-B,w,domain=ring)
def red(f):
 a,b=s.fraction(s.cancel(f));aa=s.Poly(a,w,domain=ring);bb=s.Poly(b,w,domain=ring)
 return s.factor((aa*s.invert(bb,mod)).rem(mod).as_expr())
def der(f):return red(s.diff(f,x)+s.diff(f,w)*s.diff(B,x)/(2*w))
z=(1-3*x*x-w)/2;h=(5-9*x*x+3*w)/8;tt=red(z*z)
pC=(1-20*t+27*t*t)/(t*(1-10*t+9*t*t));qC=(9*t-3)/(t*(1-10*t+9*t*t))
t1=der(tt);t2=der(t1)
p0=red(pC.subs(t,tt)*t1-t2/t1);q0=red(qC.subs(t,tt)*t1*t1)
a=red(-der(h)/h)
pnew=red(p0-2*a);qnew=red(q0-p0*a+a*a-der(a))
pwanted=2*x*pC.subs(t,x*x)-1/x;qwanted=4*x*x*qC.subs(t,x*x)
assert red(pnew-pwanted)==0 and red(qnew-qwanted)==0
assert red(z*(1-3*x*x-z)-x*x)==0
assert red(h*(5-9*x*x-3*w)/8)==s.Rational(1,4)
# Integral recursion: z=u+4v, h=1-3u-3v, v=u^2+5uv+4v^2.
v=s.symbols('v');zz=x*x+4*v;rhs=s.expand(zz*(1-3*x*x-zz)-x*x)
assert rhs==-4*(4*v*v+5*v*x*x-v+x**4)
assert red(h-(1-3*x*x-3*(z-x*x)/4))==0
out={'status':'PASS','scope':'Exact quadratic-field ODE pullback, source coordinate equation, and h unit identity; no finite-series inference','C4_homogeneous_pullback_identity':True,'z_integral_recursion_verified':True,'h_integral_unit_recursion_verified':True,'h_times_conjugate':'1/4'}
r=Path(__file__).resolve().parent;(r/'c4-operator-results.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
