import contextlib,io,sympy as s
with contextlib.redirect_stdout(io.StringIO()):import cocycle as c
m=c.m;G=c.G;L=c.L
rho=G/(m.sqrt(3)*L);kap=rho*m.sqrt(3);aa=9*m.sqrt(3)/32
for t in [m.mpc('.03','.2'),m.mpc('.1','.5')]:
 P=t/(12*t+1);j=12*t+1
 errs=[j*c.gnum(3*P,4)+c.gnum(3*t,4)-(G+(6*G+3j*m.pi**2/4)*t),j*c.gnum(2*P,3)-c.gnum(2*t,3)-6*L*t,j*c.gnum(4*P,3)+c.gnum(4*t,3)+4*c.gnum(2*t,3)-(3*L+(6*L+8j*m.sqrt(3)*m.pi**2/9)*t)]
 h=lambda u:c.gnum(3*u,4)-aa*c.gnum(4*u,3)-(kap-aa)*c.gnum(2*u,3)
 trace=j*h(P)+h(t)
 want=2*(3*aa-kap)*(c.gnum(2*t,3)-L/2)
 errs.append(trace-want)
 assert max(abs(v) for v in errs)<m.mpf('1e-55')
 print('transport and trace errors',[m.nstr(abs(v),10) for v in errs])
for lab,root,D,bnd,der in [('C16',m.mpf(1)/6,3,L/2,3*L),('C13',m.mpf(1)/3,3,L/2+2j*m.sqrt(3)*m.pi**2/27,-15*L/2+2j*m.sqrt(3)*m.pi**2/9),('E14',m.mpf(1)/4,4,G/2+1j*m.pi**2/16,-2*G+1j*m.pi**2/4),('E13',m.mpf(1)/3,4,G/2+1j*m.pi**2/12,5j*m.pi**2/8)]:
 t=m.mpf('.0005')
 got=(c.gnum(root+1j*t,D)-bnd)/(1j*t)
 assert abs(got-der)<m.mpf('1e-40')
 print('full Abel derivative',lab,'error',m.nstr(abs(got-der),10))
r=s.symbols('rho',real=True);mu=s.sqrt(3)*(9-32*r)/80;nu=(32*r-9)/15
assert s.simplify(s.Rational(1,16)-2*r/9-4*s.sqrt(3)*mu/27+nu/48)==0
assert s.simplify(s.Rational(3,4)-8*r/3+8*s.sqrt(3)*mu/9+7*nu/4)==0
remain=s.factor((24+6*nu)*s.sqrt(3)*r+90*mu)
print('level96 remaining derivative / L',remain)
print('quadratic discriminant',s.discriminant(512*r*r-624*r+405,r))
