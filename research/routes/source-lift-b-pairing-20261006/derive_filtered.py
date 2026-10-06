from pathlib import Path
import sys,time,json
import sympy as s
ROOT=Path(__file__).resolve().parent
P=ROOT/'input/Lobachevsky_full_source_return_20261006/input/Lobachevsky_source_global_connection_20261006'
sys.path.insert(0,str(P))
from pearson_direct import ray
k=s.symbols('k');start=time.perf_counter()
print('deriving',flush=True)
T=ray(k,s.Rational(2,3),2)
B=T[:3,3:];a=k+s.Rational(1,3)
BF=B*s.Matrix([[1/a,0],[-1/(2*a*a),1/a]])
BF=BF.applyfunc(s.factor)
print('derived seconds',time.perf_counter()-start,flush=True)
vals=[]
for i in range(3):
 for j in range(2):
  num,den=s.fraction(BF[i,j]);p=s.Poly(num,k);mult=0
  while p.eval(-s.Rational(1,3))==0:
   p,r=p.div(s.Poly(3*k+1,k));assert r.is_zero;mult+=1
  print(i,j,'filtered_order',mult,'denominator_safe',den.subs(k,-s.Rational(1,3))!=0,flush=True)
  vals.append({'row':i,'col':j,'order':mult})
payload={'xi':'2/3','d':2,'A':[[str(s.factor(T[i,j])) for j in range(3)] for i in range(3)],'B':[[str(s.factor(B[i,j])) for j in range(2)] for i in range(3)],'filtered_B':[[str(BF[i,j]) for j in range(2)] for i in range(3)],'orders':vals}
(ROOT/'filtered_coupling.json').write_text(json.dumps(payload,indent=2))
