import contextlib,io,sympy as s
with contextlib.redirect_stdout(io.StringIO()):
 import check_series as v
x=s.symbols('x'); N=v.N
rq=v.subst(v.sqrt(v.mul(v.add(v.ONE,v.scale(v.X,-1)),v.add(v.ONE,v.scale(v.X,3)))),v.xq)
sq=v.subst(v.sqrt(v.mul(v.add(v.ONE,v.X),v.add(v.ONE,v.scale(v.X,-3)))),v.xq)
P4q=v.eta({4:-1,6:4,8:-4,12:1});P6q=v.eta({6:-4,8:9,12:-6,24:1})
def solve(target,maxdeg):
 cols=[]
 for r in [rq,sq]:
  for k in range(maxdeg+1):cols.append(v.mul(v.pw(v.xq,k),r))
 A=s.Matrix([[s.Rational(c[n].numerator,c[n].denominator) for c in cols] for n in range(N-5)])
 b=s.Matrix([s.Rational(c.numerator,c.denominator) for c in target[:N-5]])
 sol=A.gauss_jordan_solve(b)[0]
 aa=s.factor(sum(sol[k]*x**k for k in range(maxdeg+1)))
 bb=s.factor(sum(sol[maxdeg+1+k]*x**k for k in range(maxdeg+1)))
 print('degree',maxdeg,'r_coeff',aa,'s_coeff',bb)
 assert A*sol==b
 return aa,bb
print('P4:')
a4,b4=solve(P4q,3)
print('P6:')
denq=v.mul(v.pw(v.xq,3),v.pw(v.add(v.ONE,v.scale(v.pw(v.xq,2),-1)),2))
a6,b6=solve(v.mul(P6q,denq),5)
print('units leading',list(map(str,P4q[:13])),list(map(str,P6q[:15])))
print('P4^2 reducible relation:')
rr=(1-x)*(1+3*x);ss=(1+x)*(1-3*x)
for nm,a,b in [('P4',a4,b4),('P6numerator',a6,b6)]:
 print(nm,'diag',s.factor(a*a*rr+b*b*ss),'rscoeff',s.factor(2*a*b))
