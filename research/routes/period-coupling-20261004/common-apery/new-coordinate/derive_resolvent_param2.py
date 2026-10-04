import sympy as s
x,u,z,t,G=s.symbols('x u z t G');p=(1-3*u)*x**3+u*(5-12*u)*x**2+u*(8*u-1)*x+u*(4*u-1)
r2=(1-x)*(1+3*x);w=r2*(1-x-8*u)/(1+x);d=3+4*x-3*x*x
# g=(d+w)/(4r)=r f
f=s.factor((d+w)/(4*r2)); f=s.cancel(s.rem(s.fraction(f)[0],p,x)*s.invert(s.fraction(f)[1],p,x)); f=s.factor(s.rem(f,p,x)); print('f',f)
g2=s.factor(s.rem(r2*f*f,p,x));print('g2',g2)
num,den=s.fraction(g2);poly=s.Poly(s.resultant(p,z*den-num,x),z).monic(); S1=s.factor(-poly.coeff_monomial(z*z));S2=s.factor(poly.coeff_monomial(z));S3=s.factor(-poly.coeff_monomial(1));print('S',S1,S2,S3)
num,den=s.fraction(f);normf=s.factor(s.resultant(p,num,x)/s.resultant(p,den,x)*(1-3*u)**(s.degree(den,x)-s.degree(num,x)));P=s.factor(normf/(1-3*u));print('P',P);assert s.factor(P*P-S3)==0
F=s.factor(G**4-2*S1*G*G-8*P*G+S1*S1-4*S2);print('F',F);print('param',s.factor(F.subs(G,u*t-1)))
