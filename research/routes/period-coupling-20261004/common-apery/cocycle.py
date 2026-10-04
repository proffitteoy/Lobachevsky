import sympy as s
import mpmath as m
from math import lcm
m.mp.dps=60

def chi(n,D):return 0 if n%D==0 or (D==4 and n%2==0) else (1 if n%D==1 else -1)
def imagcoef(a,c,D):
 M=lcm(c,D); acc=m.mpf(0)
 for r in range(1,M):
  ch=chi(r,D)
  if ch:
   acc+=ch*m.tan(m.pi*a*r/c)/(m.sin(m.pi*r/M)**2)
 return acc/(4*M*M)
for lab,a,c,D in [('C0',2,5,3),('E0',3,5,4),('Ci',5,12,3),('Ei',5,8,4),('C_at_1_3',2,3,3),('C_at_1_12',1,6,3),('E_at_1_12',1,4,4)]:
 v=imagcoef(a,c,D)
 print(lab,m.nstr(v,55),'guess',s.nsimplify(str(v),[s.sqrt(3)]))
# exact field arithmetic: g(root)-L/2 divided by pi²
z=s.symbols('z')
def exact(a,c,D):
 M=lcm(c,D);cycl=s.Poly(s.cyclotomic_poly(M,z),z,domain=s.QQ)
 acc=s.Poly(0,z,domain=s.QQ)
 for r in range(1,M):
  ch=chi(r,D)
  if not ch:continue
  wr=(a*r*(M//c))%M
  num=s.Poly(-ch*z**r*(z**wr-1),z,domain=s.QQ)
  den=s.Poly((z**wr+1)*(z**r-1)**2,z,domain=s.QQ)
  acc=(acc+num*s.invert(den,cycl)).rem(cycl)
 return s.factor(acc.as_expr()/M**2),cycl.as_expr()
for lab,a,c,D in [('C0',2,5,3),('E0',3,5,4),('Ci',5,12,3),('Ei',5,8,4)]:
 v,cyc=exact(a,c,D);print('EXACT',lab,v,'cycl',cyc)
def gnum(z,D):
 q=m.exp(2j*m.pi*z);qn=q;out=0
 for n in range(1,100000):
  out+=chi(n,D)*qn/(n*n*(1+qn))
  if abs(qn)<m.mpf('1e-57'):break
  qn*=q
 return out
L=m.nsum(lambda k:1/(3*k+1)**2-1/(3*k+2)**2,[0,m.inf]);G=m.catalan
for t in [m.mpc('0.03','0.2'),m.mpc('0.1','0.5')]:
 gam=(5*t+1)/(24*t+5);j=24*t+5
 pc=(12*t+3)*L+4j*m.sqrt(3)*m.pi**2/9*(6*t+1)
 pe=(12*t+2)*G-3j*m.pi**2*(t+m.mpf(1)/4)
 print('numeric cocycle',m.nstr(abs(j*gnum(2*gam,3)+gnum(2*t,3)-pc),8),m.nstr(abs(j*gnum(3*gam,4)-gnum(3*t,4)-pe),8))
print('C4 boundary exact',exact(4,5,3),exact(5,6,3))
for t in [m.mpc('0.03','0.2'),m.mpc('0.1','0.5')]:
 gam=(5*t+1)/(24*t+5);j=24*t+5
 print('C4 cocycle error',m.nstr(abs(j*gnum(4*gam,3)+gnum(4*t,3)-(12*t+3)*L),8))
