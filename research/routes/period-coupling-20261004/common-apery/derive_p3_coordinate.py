from pathlib import Path
import contextlib,io,sympy as s,json
from fractions import Fraction as Q
from math import gcd
with contextlib.redirect_stdout(io.StringIO()):import check_series as v
x=s.symbols('x');N=v.N
es={3:4,4:-9,6:6,12:-1}
P3q=v.eta(es)
rq=v.subst(v.sqrt(v.mul(v.add(v.ONE,v.scale(v.X,-1)),v.add(v.ONE,v.scale(v.X,3)))),v.xq)
sq=v.subst(v.sqrt(v.mul(v.add(v.ONE,v.X),v.add(v.ONE,v.scale(v.X,-3)))),v.xq)
target=v.mul(P3q,v.add(v.ONE,v.scale(v.xq,3)))
cols=[]
for r in [rq,sq]:
 for k in range(5):cols.append(v.mul(v.pw(v.xq,k),r))
A=s.Matrix([[s.Rational(c[n].numerator,c[n].denominator) for c in cols] for n in range(55)])
b=s.Matrix([s.Rational(t.numerator,t.denominator) for t in target[:55]])
sol=A.gauss_jordan_solve(b)[0]
a=s.factor(sum(sol[k]*x**k for k in range(5)));bb=s.factor(sum(sol[5+k]*x**k for k in range(5)))
assert A*sol==b
print('P3 numerator r',a,'s',bb)
print('q',list(map(str,P3q[:16])))
ords={str(c):str(sum(Q(gcd(c,d)**2,d)*e for d,e in es.items())/gcd(c*c,24)) for c in [1,2,3,4,6,8,12,24]}
print('orders',ords)
print('at x0 r=s=1',(a+bb).subs(x,0),'at x0 r=1 s=-1',(a-bb).subs(x,0))
print('at target',s.simplify(a.subs(x,s.Rational(1,3))*2/s.sqrt(3)/2))
# field product with P6 gives possible simplifying invariant
out={'exponents':es,'r_numerator':str(a),'s_numerator':str(bb),'denominator':'1+3*x','cusps':ords,'verified_order':55,'q':list(map(str,P3q[:16]))}
open(str(Path(__file__).resolve().parent / 'P3_COORDINATE_EXACT.json'),'w').write(json.dumps(out,indent=2)+'\n')
print('OPTIMIZED GLOBAL DEGREE 3')
esopt={3:4,4:-4,6:-6,8:2,12:6,24:-2};Poptq=v.eta(esopt)
wq=v.mul(rq,sq);denq=v.mul(v.add(v.ONE,v.scale(v.xq,-1)),v.add(v.ONE,v.scale(v.xq,3)))
target=v.mul(Poptq,denq);cols=[]
for r,deg in [(v.ONE,3),(wq,1)]:
 for k in range(deg+1):cols.append(v.mul(v.pw(v.xq,k),r))
A=s.Matrix([[s.Rational(c[n].numerator,c[n].denominator) for c in cols] for n in range(55)])
b=s.Matrix([s.Rational(t.numerator,t.denominator) for t in target[:55]])
sol=A.gauss_jordan_solve(b)[0]
aa=s.factor(sum(sol[k]*x**k for k in range(4)));bbb=s.factor(sol[4]+sol[5]*x)
print('num rational',aa,'w coeff',bbb,'den',(1-x)*(1+3*x))
print('q',list(map(str,Poptq[:16])))
# infinity values from w~plus/minus3x² with expansion w=±(3x²-5/3+...)
u=s.symbols('u')
for sg in [-1,1]:
 f=(aa+bbb*sg*(3*x*x-s.Rational(5,3)))/((1-x)*(1+3*x))
 print('infty branch',sg,s.limit(f,x,s.oo))
print('target',s.simplify(aa.subs(x,s.Rational(1,3))/((1-s.Rational(1,3))*(1+1))))
