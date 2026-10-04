import contextlib,io,sympy as s
with contextlib.redirect_stdout(io.StringIO()):import check_series as v
x=s.symbols('x');N=v.N
w=v.sqrt(v.mul(v.add(v.ONE,v.scale(v.pw(v.X,2),-1)),v.add(v.ONE,v.scale(v.pw(v.X,2),-9))))
z=v.scale(v.add(v.add(v.ONE,v.scale(v.pw(v.X,2),-3)),v.scale(w,-1)),v.Q(1,2))
zq=v.dil(v.xq,2)
print('z candidate matches',v.subst(z,v.xq)[:N-5]==zq[:N-5])
print('first mismatch',next(((i,a,b) for i,(a,b) in enumerate(zip(v.subst(z,v.xq),zq)) if a!=b),None))
# ratio h=A_C(4tau)/A_C(2tau); expression likely algebraic in x,w
ac2=v.subst(v.c,v.dil(v.tc,2));ac4=v.subst(v.c,v.dil(v.tc,4))
hq=v.mul(ac4,v.inv(ac2))
wq=v.subst(w,v.xq)
def solve(target,deg):
 cols=[]
 for r in [v.ONE,wq]:
  for k in range(deg+1):cols.append(v.mul(v.pw(v.xq,k),r))
 A=s.Matrix([[s.Rational(c[n].numerator,c[n].denominator) for c in cols] for n in range(N-5)])
 b=s.Matrix([s.Rational(c.numerator,c.denominator) for c in target[:N-5]])
 try:sol=A.gauss_jordan_solve(b)[0]
 except ValueError:return None
 aa=s.factor(sum(sol[k]*x**k for k in range(deg+1)));bb=s.factor(sum(sol[deg+1+k]*x**k for k in range(deg+1)))
 return aa,bb
for deg in range(6):
 sol=solve(hq,deg)
 if sol:print('h polynomial',deg,sol);break
for den in [v.add(v.ONE,v.scale(v.pw(v.xq,2),-1)),v.add(v.ONE,v.scale(v.pw(v.xq,2),-9)),v.mul(v.add(v.ONE,v.scale(v.pw(v.xq,2),-1)),v.add(v.ONE,v.scale(v.pw(v.xq,2),-9)))]:
 for deg in range(6):
  sol=solve(v.mul(hq,den),deg)
  if sol:print('h den series',list(map(str,den[:9])),deg,sol);break
print('hq',list(map(str,hq[:15])))
w=s.symbols('w');K=s.QQ.frac_field(x);poly=s.Poly(w*w-(1-x*x)*(1-9*x*x),w,domain=K)
def red(f):
 n,d=s.fraction(s.cancel(f)); nn=s.Poly(n,w,domain=K);dd=s.Poly(d,w,domain=K)
 return s.factor((nn*s.invert(dd,poly)).rem(poly).as_expr())
z=(1-3*x*x-w)/2;h=(5-9*x*x+3*w)/8; tt=z*z
D=lambda f:s.diff(f,x)+s.diff(f,w)*(-10*x+18*x**3)/w
f=red(D(tt)**2/(h*tt*(1-tt)*(1-9*tt)))
print('C4 forcing / R',f)
print('ratio C4/C2',red(f*(1-x*x)*(1-9*x*x)/4))
