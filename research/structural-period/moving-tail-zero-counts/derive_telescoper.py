import sympy as s,json,time
from pathlib import Path
ROOT=Path(__file__).resolve().parent
m,k=s.symbols('m k')
e=int(__import__('sys').argv[1]) if len(__import__('sys').argv)>1 else 0
P=s.symbols('P0:3'); Qs=s.symbols('q0:7');Q=sum(v*k**i for i,v in enumerate(Qs))
D=s.prod(4*m-k+v for v in range(1,9))
num=[]
for i in range(3):
 num.append(s.prod(3*m+k+v-e for v in range(1,3*i+1))*s.prod(k-m-v for v in range(i))*s.prod(4*m-k+v for v in range(4*i+1,9)))
expr=(3*m+k+1-e)*(4*m-k+8)*Q.subs(k,k+1)-(k-m)*(k-e)*Q-s.Add(*[P[i]*num[i] for i in range(3)])
A,b=s.linear_eq_to_matrix(s.Poly(expr,k).all_coeffs(),(*Qs,*P))
print('matrix',A.shape,flush=True)
from sympy.polys.matrices import DomainMatrix
DM=DomainMatrix.from_Matrix(A).to_field();print('domain',DM.domain,flush=True)
ns=DM.nullspace().to_Matrix(); print('null rows',ns.shape,flush=True)
for row in ns.tolist():
 den=s.lcm([s.denom(x) for x in row]);vv=[s.factor(x*den) for x in row];g=s.gcd_list(vv);vv=[s.factor(x/g) for x in vv]
 out={'e':e,'Q':[str(x) for x in vv[:7]],'P':[str(x) for x in vv[7:]]}
 print(json.dumps(out,indent=2),flush=True)
 open(ROOT/f'telescoper_e{e}.json','w').write(json.dumps(out,indent=2))
