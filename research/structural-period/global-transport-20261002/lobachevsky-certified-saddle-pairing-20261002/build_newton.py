import sys,json
from pathlib import Path
import sympy as sp
SRC=Path(__file__).resolve().parent.parent/'lobachevsky-actual-saddle-transport-20261002'
sys.path.insert(0,str(SRC))
from build_connection import exact_transfer,k
out=Path(__file__).resolve().parent
Q,P,H=exact_transfer(8)
a=[sp.Rational(-3,4),sp.Rational(-5,4)]+[-1]*17+[1,1]
assert len(a)==H
pn=[];cur=P
for root in a:
  pn.append(cur.subs(k,root))
  cur=(cur-pn[-1]).applyfunc(lambda p:sp.cancel(p/(k-root)))
pn.append(cur)
assert pn[-1]==sp.Matrix([[2135104,26151808,17177664],[8588832,105201088,69095968],[34547984,423164640,277941008]])
qs=sp.prod(k-r for r in a)
assert sp.expand(qs-Q.subs(k,k-1))==0
S=[];pol=sp.Integer(1)
for r in a:
  S.append([str(sp.Poly(pol,k).nth(j))for j in range(H)])
  pol=sp.expand(pol*(k-r))
obj={'roots':[str(x)for x in a],'Pnew':[[[str(x)for x in mat.row(i)]for i in range(3)]for mat in pn],'S':S}
(out/'newton_d8.json').write_text(json.dumps(obj,indent=2))
print('Saved exact newton basis; zero blocks',[j for j,p in enumerate(pn)if p==sp.zeros(3)])
