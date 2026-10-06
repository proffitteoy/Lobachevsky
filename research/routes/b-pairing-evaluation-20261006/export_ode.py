from pathlib import Path
import sys,json,argparse
import sympy as s
import mpmath as mp
ROOT=Path(__file__).resolve().parent
BASE=ROOT/'input'/'source_lift'
OLD=BASE/'input/Lobachevsky_full_source_return_20261006/input/Lobachevsky_source_global_connection_20261006'
sys.path[:0]=[str(OLD/'input'),str(OLD)]
import actual_ray_one_third as w
from pearson_direct import ray
ap=argparse.ArgumentParser();ap.add_argument('--xi',default='1/3');ap.add_argument('--d',type=int,default=8);ap.add_argument('--paired',action='store_true');o=ap.parse_args()
k=s.Symbol('k');u=s.Symbol('u');xi=s.Rational(o.xi);d=o.d
if xi==s.Rational(1,3):A,B=w.A,w.B
elif xi==s.Rational(2,3):
 dat=json.loads((BASE/'filtered_coupling.json').read_text());A=s.Matrix([[s.sympify(x,locals={'k':k})for x in row]for row in dat['A']]);B=s.Matrix([[s.sympify(x,locals={'k':k})for x in row]for row in dat['B']])
else:
 mat=ray(k,xi,2);A,B=mat[:3,:3],mat[:3,3:]
if o.paired:
 if xi != s.Rational(1,3):raise ValueError('This paired exporter currently supports xi=1/3 only.')
 dat=json.loads((BASE/'filtered_coupling.json').read_text());Br=s.Matrix([[s.sympify(x,locals={'k':k})for x in row]for row in dat['B']])
 vv=s.Symbol('vv');RR=(vv/(1-vv))**5*((k+1-vv)/(k+vv))**6*(k+vv/2)/(k+(1-vv)/2)
 rr=RR.subs(vv,xi);dr=s.diff(RR,vv).subs(vv,xi)
 B=s.Matrix.hstack((B[:,0]-rr*Br[:,0]+dr*Br[:,1]).applyfunc(s.cancel),(B[:,1]+rr*Br[:,1]).applyfunc(s.cancel))
scale=((k+1)/(k+2))**(2*d-4)
A=(scale*A).applyfunc(s.cancel);B=(scale*B).applyfunc(s.cancel)
Q=s.Poly(1,k,domain=s.QQ)
for e in list(A)+list(B):Q=s.lcm(Q,s.Poly(s.denom(e),k,domain=s.QQ))
Q=Q.monic();N=Q.degree();qe=s.Poly(Q.as_expr().subs(k,k-1),k)
P=[[s.Poly(s.cancel(Q.as_expr()*A[i,j]/16),k)for j in range(3)]for i in range(3)]
F=[[s.Poly(s.cancel(Q.as_expr()*B[i,j]/16),k)for j in range(2)]for i in range(3)];J=max(p.degree()for row in F for p in row)
AA=[s.Rational(1,2),s.Rational(3,4),s.Rational(5,4)]+[1-u]*6+[1+u]*6+[s.Integer(1)]*max(2*d-10,0)
DD=[(1-u)/2,(2-u)/2,(1+u)/2,(2+u)/2]+[s.Integer(1)]*max(11-2*d,1)+[s.Integer(2)]*(2*d)
pe=s.Poly(s.prod(k+a for a in AA),k);qs=s.Poly(s.prod(k+a-1 for a in DD),k);p=len(AA)
peu=s.Poly(s.diff(pe.as_expr(),u).subs(u,xi),k);qsu=s.Poly(s.diff(qs.as_expr(),u).subs(u,xi),k)
pe=s.Poly(pe.as_expr().subs(u,xi),k);qs=s.Poly(qs.as_expr().subs(u,xi),k)
mp.mp.dps=500
xm=mp.mpf(int(xi.p))/int(xi.q);beta=2*d-mp.mpf(3)/2
kap=4*mp.gamma(-beta)/mp.sqrt(2*mp.pi)*(mp.sin(mp.pi*xm)/(mp.pi*xm))**5
kp=kap*5*(mp.pi/mp.tan(mp.pi*xm)-1/xm)
name=f'xi_{xi.p}_{xi.q}_d{d}'+('_paired' if o.paired else '')
root=ROOT/'models';root.mkdir(exist_ok=True)
with (root/(name+'.ode')).open('w')as f:
 f.write(f'{N} {p} {J}\n');f.write(f'{mp.nstr(beta,510)} {mp.nstr(kap,510)} {mp.nstr(kp,510)}\n')
 for pol in [qe]+[P[i][j]for i in range(3)for j in range(3)]+[F[i][j]for i in range(3)for j in range(2)]+[qs,pe,qsu,peu]:
  f.write(str(pol.degree())+' '+' '.join(str(pol.nth(a))for a in range(pol.degree()+1))+'\n')
(root/(name+'.json')).write_text(json.dumps({'xi':str(xi),'d':d,'N':N,'source_order':p,'force_degree':J,'Q':str(s.factor(Q.as_expr())),'A':[[str(x)for x in A.row(i)]for i in range(3)],'B':[[str(x)for x in B.row(i)]for i in range(3)]},indent=2))
print(name,N,p,J,'Q=',s.factor(Q.as_expr()),flush=True)
