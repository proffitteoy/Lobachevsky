import sympy as s, json
from pathlib import Path
u,v,T,t,z,x=s.symbols('u v T t z x');I=s.eye(3)
a=1-3*u;b=u*(5-12*u);c=u*(8*u-1);d=u*(4*u-1)
X=s.Matrix([[0,0,-d/a],[1,0,-c/a],[0,1,-b/a]])
clean=lambda M:M.applyfunc(s.factor)
r2=I+2*X-3*X*X
W=clean(r2*((1-8*u)*I-X)*(I+X).inv())
assert clean(W*W-(I-X*X)*(I-9*X*X))==s.zeros(3)
F=clean((3*I+4*X-3*X*X+W)*r2.inv()/4)
B=clean(r2*F*F)
s1=s.factor(s.trace(B));s2=s.factor((s1*s1-s.trace(B*B))/2)
p=s.factor(F.det()/(1-3*u));s3=s.factor(B.det())
assert s.factor(p*p-s3)==0
assert s.factor(r2.det()-1/(1-3*u)**2)==0
assert s1==3-12*u-4*u*u
assert s2==s.factor(-(2*u-1)*(72*u**3+4*u*u-18*u+3))
assert p==24*u**3+4*u*u-6*u+1
quartic=s.factor(T**4-2*s1*T*T-8*p*T+s1*s1-4*s2)
claimed=u**3*(u*(t**4+8*t*t-192*t+592)-4*(t-2)**3)
assert s.factor(quartic.subs(T,u*t-1)-claimed)==0
D=v**4-2*v**3+2*v*v+2*v+1
uv=v/D; Tv=uv*(2+4/v)-1
assert s.factor(quartic.subs({u:uv,T:Tv}))==0
cub=a*x**3+b*x*x+c*x+d
Q=576*u**3+48*u*u-148*u+27
assert s.factor(s.discriminant(cub,x)-u*u*(4*u-1)**3*Q)==0
crit=s.factor(D-v*s.diff(D,v))
res=s.factor(s.resultant(3*v**3-v*v+v+1,u*D-v,v))
assert s.factor(res/Q).is_Integer
out={'status':'PASS','method':'quotient-algebra multiplication matrices, no author imports','s1':str(s1),'s2':str(s2),'product_g':str(p),'quartic':str(quartic),'u_of_v':str(uv),'G_of_v':str(s.factor(Tv)),'ramification_numerator':str(crit),'u_quarter_pullback':str(s.factor(D-4*v)),'ordinary_critical_resultant':str(res)}
Path(__file__).with_name('cubic-resolvent-results.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
