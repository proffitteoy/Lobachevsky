from pathlib import Path
import sympy as s,contextlib,io,json
with contextlib.redirect_stdout(io.StringIO()):import cocycle as c
z=s.symbols('z');out={}
for nm,a,d,D,coef in [('C0',6,23,3,s.Rational(28,207)),('E0',16,23,4,-s.Rational(1,23)),('Ci',11,42,3,s.Rational(8,63)),('Ei',39,56,4,-s.Rational(1,28))]:
 M=c.lcm(d,D);v,cyc=c.exact(a,d,D)
 target=coef*(2*z**(M//3)+1) if D==3 else coef*z**(M//4)
 assert s.rem(s.together(v-target).as_numer_denom()[0],cyc,z)==0
 out[nm]={'D':D,'rational_angle':f'{a}/{d}','coefficient':str(coef),'basis':'i*sqrt(3)' if D==3 else 'i','PASS':True}
 print(nm,'exact passed',flush=True)
# Verify complete Eichler cocycles at two points, using smaller Im to keep the transformed q convergent.
m=c.m;L=c.L;G=c.G
for t in [m.mpc('-.1365','.01'),m.mpc('-.12','.03')]:
 ga=(-73*t-10)/(168*t+23);j=168*t+23
 pc=12*L+84*L*t+1j*m.pi**2*m.sqrt(3)*(m.mpf(28)/9+m.mpf(64)/3*t)
 pe=12*G+84*G*t-1j*m.pi**2*(1+6*t)
 errC=abs(j*c.gnum(4*ga,3)+c.gnum(4*t,3)-pc);errE=abs(j*c.gnum(3*ga,4)+c.gnum(3*t,4)-pe)
 assert max(errC,errE)<m.mpf('1e-52')
 print('cocycle errors',m.nstr(errC,10),m.nstr(errE,10),flush=True)
open(str(Path(__file__).resolve().parent / 'CRITICAL_COCYCLE_EXACT.json'),'w').write(json.dumps(out,indent=2)+'\n')
for nm,a,d,coef in [('C20',3,23,-s.Rational(4,207)),('C2i',11,84,-s.Rational(1,63))]:
 M=c.lcm(d,3);value,cycl=c.exact(a,d,3);target=coef*(2*z**(M//3)+1)
 assert s.rem(s.together(value-target).as_numer_denom()[0],cycl,z)==0
 print(nm,'exact passed',flush=True)
 out[nm]={'D':3,'rational_angle':f'{a}/{d}','coefficient':str(coef),'basis':'i*sqrt(3)','PASS':True}
rho,mu=s.symbols('rho mu',real=True)
A=1+28*rho/3-32*s.sqrt(3)*mu/9;B=6+64*rho-24*s.sqrt(3)*mu
mB=s.solve(B,mu)[0]
assert s.simplify(A.subs(mu,mB)-(3-4*rho)/27)==0
print('D0 repair residual after cancelling tau coefficient:',s.factor(A.subs(mu,mB)),flush=True)
print('simultaneous solutions',s.solve([A,B],[rho,mu]),flush=True)
assert s.Rational(209,225)/(s.Rational(309,400)*s.Rational(5,3))<s.Rational(3,4)
open(str(Path(__file__).resolve().parent / 'CRITICAL_COCYCLE_EXACT.json'),'w').write(json.dumps(out,indent=2)+'\n')
