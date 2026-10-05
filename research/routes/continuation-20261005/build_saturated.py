"""构造同一个 n=1,d=19 饱和商的交换对称分块；精确整数数据。"""
import sys,json,hashlib
from pathlib import Path
from functools import lru_cache
from math import lcm
sys.path.insert(0,str(Path(__file__).parent/'input/Lobachevsky_five_routes_20261005'))
import checks as old
from checks import Quad,F,ZERO,sp,poly_q,poly_integral2
ROOT=Path(__file__).parent
M=12; n=1; d=19
t=sp.symbols('t');rt=sp.sqrt(3)
R=-1+3*rt*t-t*t;D=t**4-t*t+1
S=2+3*rt*t-t*t-3*rt*t**3+3*D;Z=sp.expand(R*S);W=sp.expand(D*S)
HH,rem=sp.div(Z-24,D,t,extension=rt);assert rem==0
P=sp.expand(R*HH)
wp=poly_q(W,t);zp=poly_q(Z,t)
@lru_cache(None)
def wm(a,b):return sum((c*F(1,(a+k+1)*(b+k+1)) for k,c in wp.items()),ZERO)
@lru_cache(None)
def zm(a,b):return sum((c*F(1,(a+k+1)*(b+k+1)) for k,c in zp.items()),ZERO)
@lru_cache(None)
def finite(a,b):
 assert a%M==0 and b%M==0
 v=poly_integral2(P,t,a,b)
 if a==b:
  poly,rem=sp.div(sp.expand(R*(t**a-1)),D,t,extension=rt)
  v+=24*poly_integral2(poly,t,0,0)
 else:
  poly,rem=sp.div(sp.expand(R*(t**b-t**a)),D,t,extension=rt)
  v+=24*sum((c*F(1,(a-b)*(k+1)) for k,c in poly_q(poly,t).items()),ZERO)
 assert rem==0
 return v
L=lcm(*range(1,46))**2
Bp=[[(0,0,1)],[(12,0,1),(0,12,1)]]
Bm=[[(12,0,1),(0,12,-1)]]
Ip=[[(i,j,1)] if i==j else [(i,j,1),(j,i,1)] for i in range(d) for j in range(i,d)]
Im=[[(i,j,1),(j,i,-1)] for i in range(d) for j in range(i+1,d)]
def gram(A,B,moment):
 return [[sum((si*sj*moment(i+k,j+l) for i,j,si in u for k,l,sj in v),ZERO) for v in B] for u in A]
def integer(v):
 a=v.a*L;b=v.b*L
 assert a.denominator==1 and b.denominator==1
 return int(a),int(b)
manifest={'n':n,'d':d,'M':M,'q':[1,-2],'L':str(L),'cutoff':45,'full_original_dimension':364,'exchange_boundary_determinant_squared':4,'blocks':{}}
for name,I,B in [('plus',Ip,Bp),('minus',Im,Bm)]:
 print('building',name,len(I),len(B),flush=True)
 A=gram(I,I,wm);C=gram(I,B,zm);FF=gram(B,B,finite)
 path=ROOT/(name+'.matrix')
 with path.open('w') as out:
  out.write(f'{len(I)} {len(B)}\n{L}\n')
  for arr in [A,C,FF]:
   for row in arr:
    out.write(' '.join(str(x) for v in row for x in integer(v))+'\n')
 manifest['blocks'][name]={'internal':len(I),'boundary':len(B),'sha256':hashlib.sha256(path.read_bytes()).hexdigest(), 'finite_boundary':[[v.data() for v in row]for row in FF]}
print('symmetry cross-check',flush=True)
for u in Ip[::17]:
 for v in Im[::19]:
  assert gram([u],[v],wm)[0][0]==ZERO
for u in Bp:
 for v in Bm: assert gram([u],[v],finite)[0][0]==ZERO
(ROOT/'saturated_input.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2))
print('ready',flush=True)
