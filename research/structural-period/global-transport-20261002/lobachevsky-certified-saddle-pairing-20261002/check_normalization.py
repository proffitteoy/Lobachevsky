import sys,json
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE));from certify_pairing import *
import sympy as sp
ctx.prec=1024;S=System(1100)
old=json.loads((HERE.parent/'lobachevsky-actual-saddle-transport-20261002'/'saddle_jets_d8.json').read_text());new=json.loads((HERE/'newton_d8.json').read_text())
T=sp.Matrix([[sp.Rational(x)for x in r]for r in new['S']]);Ti=T.inv()
V=arb_mat([[arb(1)for L in S.lams],[(8588832*L-62226694144)/(L*L-383142096*L+726017245184)for L in S.lams],[(34547984*L+4496293888)/(L*L-383142096*L+726017245184)for L in S.lams]]);Vi=V.inv()
def evalK(poly,L):
 x=arb(0)
 for c in poly:x=x*L+arb(c)
 return x
checks=[]
for i in range(3):
 L=S.lams[i];pr=[evalK(x,L)for x in old['hhat_coefficients'][0]];ad=[evalK(x,L)for x in old['lambda_coefficients'][0]]
 # W -> Newton -> eigenmodal -> dyadic balanced.
 h=[]
 for j in range(21):
  vec=arb_mat([[sum((arb(str(T[j,k]))*pr[3*k+l]for k in range(21)),arb(0))]for l in range(3)])
  vec=Vi*vec;h.extend([vec[l,0]/S.d[3*j+l]for l in range(3)])
 a=[]
 for k in range(21):
  vec=arb_mat([[sum((ad[3*j+l]*arb(str(Ti[j,k]))for j in range(21)),arb(0))for l in range(3)]])
  vec=vec*V;a.extend([vec[0,l]*S.d[3*k+l]for l in range(3)])
 ps=[arb(1)]+[1-r/S.rs[i]for r in S.rs];regular=[p for p in range(4)if p!=i+1]
 def A(n,y):
  out=[arb(0)for _ in range(63)]
  for p in regular:out=plus(out,scale(S.Mv(p,y),-1/ps[p]**(n+1)))
  return out
 e=[arb(0)for _ in range(63)];e[60+i]=1/S.d[60+i]
 u=A(0,e);v1=scale(plus(u,S.Mv(i+1,u)),-1);obs=plus(A(0,v1),A(1,e));hh=scale(plus(obs,scale(S.Mv(i+1,obs),arb('1/2'))),-1)
 aa=scale(S.rows[i],-S.d[60+i]/2)
 dh=[x-y for x,y in zip(h,hh)];da=[x-y for x,y in zip(a,aa)]
 assert all(x.contains(0)for x in dh+da)
 checks.append({'saddle_index':i,'hhat0_original_jet_matches':True,'adjoint_a0_original_jet_matches':True,'maximum_hhat0_discrepancy_ball':str(infnorm(dh)),'maximum_a0_discrepancy_ball':str(infnorm(da))})
print(json.dumps(checks,indent=2));(HERE/'normalization-checks.json').write_text(json.dumps(checks,indent=2))
