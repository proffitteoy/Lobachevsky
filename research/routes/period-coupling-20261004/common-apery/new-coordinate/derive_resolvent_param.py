import sympy as s
x,u,z,t=s.symbols('x u z t');p=(1-3*u)*x**3+u*(5-12*u)*x**2+u*(8*u-1)*x+u*(4*u-1)
num=(1+2*x)**2*(1-x);den=1+3*x
poly=s.Poly(s.resultant(p,z*den-num,x),z);poly=poly.monic();S1=s.factor(-poly.coeff_monomial(z*z));S2=s.factor(poly.coeff_monomial(z));S3=s.factor(-poly.coeff_monomial(1))
print('S1=',S1,'\nS2=',S2,'\nS3=',S3)
# Norm g = Norm(1+2x) Norm r / Norm(1+3x), origin +1.
norm1=s.factor(-s.resultant(p,1+2*x,x)/(3*u-1));norm2=s.factor(-s.resultant(p,1+3*x,x)/(3*u-1))
P=s.factor(norm1/(1-3*u)/norm2);assert s.factor(P*P-S3)==0
print('P=',P)
G=s.symbols('G');F=s.factor(G**4-2*S1*G**2-8*P*G+S1*S1-4*S2)
print('F=',F)
print('sub G=ut-1=',s.factor(F.subs(G,u*t-1)))
