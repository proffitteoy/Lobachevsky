from pathlib import Path
import sys,time,json
import sympy as s
ROOT=Path(__file__).resolve().parent
P=ROOT/'input/Lobachevsky_full_source_return_20261006/input/Lobachevsky_source_global_connection_20261006'
sys.path.insert(0,str(P))
from pearson_direct import ray
xi=s.symbols('xi');start=time.perf_counter()
# At the actual resonant exponent, keep the source parameter symbolic.
T=ray(-s.Rational(1,3),xi,2)
B=T[:3,3:]
print('derived',time.perf_counter()-start,flush=True)
for i in range(3):
 for j in range(2):
  num,den=s.fraction(s.factor(B[i,j]));p=s.Poly(num,xi);m=0
  while p.eval(s.Rational(2,3))==0:
   p,rem=p.div(s.Poly(3*xi-2,xi));assert rem.is_zero;m+=1
  print(i,j,'order',m,'denominator_at_2/3',den.subs(xi,s.Rational(2,3)),flush=True)
(ROOT/'coupling_at_exponent.json').write_text(json.dumps({'s':'-1/3','xi':'symbolic','d':2,'B':[[str(s.factor(B[i,j])) for j in range(2)] for i in range(3)]},indent=2))
