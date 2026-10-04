import sympy as s
x,u=s.symbols('x u');p=(1-3*u)*x**3+u*(5-12*u)*x**2+u*(8*u-1)*x+u*(4*u-1)
r2=(1-x)*(1+3*x);w=r2*(1-x-8*u)/(1+x)
A=27*x**4-18*x**3-6*x*x+2*x-1;B=A.subs(x,-x)
f=s.factor(((1-x)*B*w/r2-(1+x)*A)/(64*x**3*(1-x*x)**2))
num,den=s.fraction(f);invden=s.invert(den,p,x)
cols=[]
for j in range(3):
 red=s.rem(s.cancel(s.rem(x**j*num,p,x)*invden),p,x).expand()
 cols.append(s.Matrix([red.coeff(x,k) for k in range(3)]))
normf=s.factor(s.Matrix.hstack(*cols).det())
N=s.factor(normf/(1-3*u));print('NormP6',N);assert s.factor(N-(1-3*u)**8/(1-4*u)**6)==0
print('log leading',s.series(8*s.log(1-3*u)-6*s.log(1-4*u),u,0,6));print('PASS')
