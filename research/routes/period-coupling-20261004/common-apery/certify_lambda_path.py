"""Exact rational Rouché/homotopy certificate; floats only propose candidate boxes.
Verification uses Fraction arithmetic throughout. No ODE continuation is used.
Run --generate to create candidate data, then run without arguments to verify it.
"""
from fractions import Fraction as Q
from math import comb
import json,sys,time
from pathlib import Path
from lambda_certificate_data import load_certificate_data
BASE=Path(__file__).resolve().parent
class C:
 def __init__(self,a=0,b=0):
  if isinstance(a,C):self.a,self.b=a.a,a.b
  else:self.a,self.b=Q(a),Q(b)
 def __add__(x,y):y=C(y);return C(x.a+y.a,x.b+y.b)
 __radd__=__add__
 def __neg__(x):return C(-x.a,-x.b)
 def __sub__(x,y):return x+-C(y)
 def __rsub__(x,y):return C(y)+-x
 def __mul__(x,y):y=C(y);return C(x.a*y.a-x.b*y.b,x.a*y.b+x.b*y.a)
 __rmul__=__mul__
 def __truediv__(x,y):y=C(y);d=y.a*y.a+y.b*y.b;return C((x.a*y.a+x.b*y.b)/d,(x.b*y.a-x.a*y.b)/d)
 def __pow__(x,n):
  z=C(1)
  while n:
   if n%2:z=z*x
   x=x*x;n//=2
  return z
 def conj(x):return C(x.a,-x.b)
 def upper(x):return abs(x.a)+abs(x.b)
 def lower(x):return max(abs(x.a),abs(x.b))
 def ser(x):return [str(x.a),str(x.b)]
 def __repr__(x):return str(x.ser())
def Cread(v):return C(*v)
def mul(a,b):
 o=[C() for _ in range(len(a)+len(b)-1)]
 for j,x in enumerate(a):
  for k,y in enumerate(b):o[j+k]+=x*y
 return o
def add(a,b):return [(a[j] if j<len(a) else C())+(b[j]if j<len(b)else C())for j in range(max(len(a),len(b)))]
def scale(a,k):return [v*k for v in a]
def ev(a,z):
 b=C()
 for c in a[::-1]:b=b*z+c
 return b
def shift(a,c):return [sum((a[j]*comb(j,k)*c**(j-k)for j in range(k,len(a))),C())for k in range(len(a))]
def variation(a,c,r):return sum((z.upper()*r**j for j,z in enumerate(shift(a,c))if j),Q())
D=list(map(C,[1,2,2,-2,1]));V=list(map(C,[0,1]));VV=mul(V,V)
# D(v)^2 f(x,v/D(v)) = sum A_i(v) x^i
AA=[add(scale(VV,4),scale(mul(V,D),-1)),add(scale(VV,8),scale(mul(V,D),-1)),add(scale(mul(V,D),5),scale(VV,-12)),add(mul(D,D),scale(mul(V,D),-3))]
BP=list(map(C,[27,-40,49,-56,41,-16,3]))
PUNCT=list(map(Q,['0','1','-1','1/3','-1/3']))
def coeff(v):return [ev(a,v)for a in AA]
def rouche(v,rv,x,r,k=1):
 a=coeff(v);h=shift(a,x)
 at=[shift(A,v) for A in AA]
 perturb=Q()
 for vk in range(1,max(map(len,at))):
  hk=shift([a[vk] if vk<len(a) else C() for a in at],x)
  perturb+=sum((z.upper()*r**j for j,z in enumerate(hk)),Q())*rv**vk
 lhs=perturb+sum((z.upper()*r**j for j,z in enumerate(h)if j!=k),Q());rhs=h[k].lower()*r**k
 assert lhs<rhs,('Rouche fail',float(lhs/rhs),float(r))
 return lhs/rhs

def bernstein(p):
 n=len(p)-1;return [sum((p[k]*Q(comb(j,k),comb(n,k)) for k in range(j+1)),Q())for j in range(n+1)]
def allsign(p):
 b=bernstein(p)
 if min(b)>0:return 1
 if max(b)<0:return -1
 return 0
def polys_lambda(a,b):
 X=[a,b-a];X2=mul(X,X);X3=mul(X2,X);X4=mul(X3,X)
 den=add(add(add([C(1)],scale(X2,-6)),scale(X3,8)),scale(X4,-3))
 denbar=[z.conj()for z in den];nn=mul(scale(X3,16),denbar);dd=mul(den,denbar)
 return [z.b for z in nn],[z.a for z in nn],[(nn[j].a if j<len(nn)else 0)-(dd[j].a if j<len(dd)else 0)for j in range(max(len(nn),len(dd)))]
def restrict(p,a,b):
 return [sum((p[j]*comb(j,k)*a**(j-k)*(b-a)**k for j in range(k,len(p))),Q())for k in range(len(p))]
def segment_cuts(x,y,meta,depth=0):
 im,re,rm=polys_lambda(x,y)
 def scan(lo,hi,depth):
  p=restrict(im,lo,hi);sg=allsign(p)
  if sg:return []
  der=[(j+1)*p[j+1]for j in range(len(p)-1)];ds=allsign(der)
  p0=p[0];p1=sum(p)
  if ds and p0*p1<0:
   rs=allsign(restrict(re,lo,hi));ms=allsign(restrict(rm,lo,hi))
   if rs<0 or ms>0 or(rs>0 and ms<0):
    cut='negative'if rs<0 else'positive'if ms>0 else'interval01'
    return [{'cut':cut,'direction':'lower_to_upper'if ds>0 else'upper_to_lower','box':[str(lo),str(hi)],**meta}]
  assert depth<70,('Bernstein stalled',meta)
  mid=(lo+hi)/2
  return scan(lo,mid,depth+1)+scan(mid,hi,depth+1)
 return scan(Q(0),Q(1),0)

def generate():
 import mpmath as m,numpy as np,itertools
 m.mp.dps=65
 def uf(v):return v/(v**4-2*v**3+2*v*v+2*v+1)
 def fx(x,u):return 3*(1-3*u)*x*x+2*u*(5-12*u)*x+u*(8*u-1)
 def fu(x,u):return -3*x**3+(5-24*u)*x*x+(16*u-1)*x+8*u-1
 def up(v):return -(v-1)*(3*v**3-v*v+v+1)/(v**4-2*v**3+2*v*v+2*v+1)**2
 b=m.findroot(lambda z:3*z**6-16*z**5+41*z**4-56*z**3+49*z*z-40*z+27,m.mpc('-.18','-.93'))
 def rat(z,n=36):return C(m.nstr(z.real,n),m.nstr(z.imag,n))
 bc=rat(b,52);br=Q(1,10**50)
 def rawroots(t):
  u=uf(t*b);r=np.roots(list(map(complex,[1-3*u,u*(5-12*u),u*(8*u-1),u*(4*u-1)])));out=[]
  for xx in r:
   x=m.mpc(xx)
   for k in range(18):x-=((1-3*u)*x**3+u*(5-12*u)*x*x+u*(8*u-1)*x+u*(4*u-1))/fx(x,u)
   out.append(x)
  return out
 t=Q(1,10**6);end=1-t;old=sorted(rawroots(m.mpf(t.numerator)/t.denominator),key=lambda z:z.imag);nodes=[{'t':str(t),'x':[rat(x).ser()for x in old]}];segs=[]
 while t<end:
  tm=m.mpf(t.numerator)/t.denominator;u=uf(tm*b);dtu=.1*min(tm,1-tm,m.mpf('.1'))
  for j,x in enumerate(old):
   sep=min([abs(x-c)for c in [0,1,-1,m.mpf(1)/3,-m.mpf(1)/3]]+[abs(x-y)/3 for k,y in enumerate(old)if k!=j]);speed=abs(fu(x,u)/fx(x,u)*up(tm*b)*b);dtu=min(dtu,.02*sep/speed)
  dt=Q(str(float(dtu)));tn=min(t+dt,end);raw=rawroots(m.mpf(tn.numerator)/tn.denominator)
  perm=min(itertools.permutations(range(3)),key=lambda p:sum(abs(raw[p[j]]-old[j])**2 for j in range(3)));nxt=[raw[p]for p in perm];mid=(t+tn)/2;rawm=rawroots(m.mpf(mid.numerator)/mid.denominator);perm=min(itertools.permutations(range(3)),key=lambda p:sum(abs(rawm[p[j]]-old[j])**2 for j in range(3)));cent=[rawm[p]for p in perm];rads=[Q(str(float(3*max(abs(old[j]-cent[j]),abs(nxt[j]-cent[j])))))for j in range(3)]
  segs.append({'mid':[rat(x).ser()for x in cent],'r':list(map(str,rads))});nodes.append({'t':str(tn),'x':[rat(x).ser()for x in nxt]});old=nxt;t=tn
 uc=uf(b);xc=-3*(32*uc**2+24*uc-7)/19
 obj={'b_center':bc.ser(),'b_radius':str(br),'nodes':nodes,'segments':segs,'endpoint_center':rat(xc).ser(),'endpoint_radius':'1/100','node_radius':'1/1000000000000000000000000000000','initial_matrices':[[1,0,0,1],[1,-2,0,1],[1,2,0,1]],'pair':[1,0]}
 (BASE/'LAMBDA_PATH_CERTIFICATE_DATA.json').write_text(json.dumps(obj,indent=2)+'\n');print('generated',len(segs),'segments',flush=True)

def verify():
 obj=load_certificate_data();b=Cread(obj['b_center']);br=Q(obj['b_radius']);bp=shift(BP,b);lhs=bp[0].upper()+sum((z.upper()*br**k for k,z in enumerate(bp)if k>=2),Q());rhs=bp[1].lower()*br;assert lhs<rhs
 nodes=obj['nodes'];segs=obj['segments'];nr=Q(obj['node_radius'])
 assert len(nodes)==len(segs)+1 and Q(nodes[0]['t'])==Q(1,10**6) and Q(nodes[-1]['t'])==1-Q(1,10**6)
 assert all(Q(a['t'])<Q(b['t']) for a,b in zip(nodes,nodes[1:]))
 assert br>0 and nr>0 and obj['initial_matrices']==[[1,0,0,1],[1,-2,0,1],[1,2,0,1]] and obj['pair']==[1,0]
 assert all(Q(r)>0 for z in segs for r in z['r'])
 cuts=[];maxratio=Q(0);minpunct=Q(1000);tstart=time.time()
 for i,node in enumerate(nodes):
  t=Q(node['t']);v=t*b;rv=t*br
  for j,xdata in enumerate(node['x']):
   x=Cread(xdata);rat=rouche(v,rv,x,nr);maxratio=max(maxratio,rat)
  if i==len(segs):break
  tt=Q(nodes[i+1]['t']);mid=(t+tt)/2;v=mid*b;rv=(tt-t)/2*b.upper()+tt*br
  for j in range(3):
   c=Cread(segs[i]['mid'][j]);r=Q(segs[i]['r'][j]);rat=rouche(v,rv,c,r);maxratio=max(maxratio,rat)
   for endpoint in [node,nodes[i+1]]:assert(Cread(endpoint['x'][j])-c).upper()+nr<r
   for punct in PUNCT:assert(c-punct).lower()>r;minpunct=min(minpunct,(c-punct).lower()-r)
   cuts+=segment_cuts(Cread(node['x'][j]),Cread(nodes[i+1]['x'][j]),{'segment':i,'branch':j,'t_interval':[node['t'],nodes[i+1]['t']]})
  if i%200==0:print('verified',i,'elapsed',round(time.time()-tstart,1),flush=True)
 # The last two coalescing roots remain in one puncture-free disk until t=1.
 c=Cread(obj['endpoint_center']);r=Q(obj['endpoint_radius']);t=Q(nodes[-1]['t']);rat=rouche(b,(1-t)*b.upper()+br,c,r,k=2);maxratio=max(maxratio,rat)
 for punct in PUNCT:assert(c-punct).lower()>r
 for j in obj['pair']:
  assert(Cread(nodes[-1]['x'][j])-c).upper()+nr<r
  cuts+=segment_cuts(Cread(nodes[-1]['x'][j]),c,{'segment':'terminal','branch':j})
 # Certify the endpoint double root is in the tiny disk at c, and this
 # tiny joining disk maps strictly above the real lambda axis.
 db=variation(D,b,br);Db=ev(D,b);u0=b/Db
 assert Db.lower()>db
 du=(br+u0.upper()*db)/(Db.lower()-db)
 assert u0.b>du
 xc0=-Q(3,19)*(32*u0*u0+24*u0-7)
 dx=Q(3,19)*(32*(2*u0.upper()*du+du*du)+24*du)
 assert(xc0-c).upper()+dx<nr
 dlpoly=list(map(C,[1,0,-6,8,-3]));nlpoly=list(map(C,[0,0,0,16]));dc=ev(dlpoly,c);lc=ev(nlpoly,c)/dc
 dl=variation(dlpoly,c,nr);nl=variation(nlpoly,c,nr)
 assert dc.lower()>dl
 lr=(nl+lc.upper()*dl)/(dc.lower()-dl)
 assert lc.b>lr
 # The base segment 0<t<=10^-6 lies in Im(lambda)<0: exact global bounds.
 t0=Q(nodes[0]['t']);vm=t0*b.upper()+t0*br
 dm=sum((D[k].upper()*vm**k for k in range(1,len(D))),Q());assert dm<1
 um=vm/(1-dm);assert 3*um<1
 xr=Q(1,50)
 assert (1-3*um)*xr**3>um*((5+12*um)*xr**2+(1+8*um)*xr+1+4*um)
 E=(3*xr**3+(5+12*um)*xr**2+(1+8*um)*xr+4*um)/(1-3*um)
 dl=6*xr*xr+8*xr**3+3*xr**4;assert dl<1
 relerr=(E+dl)/(1-dl);totalerr=relerr/(1-dm)+dm/(1-dm)
 assert -b.b-br>totalerr*(b.upper()+br)
 # Root sectors fix initial logarithmic shifts 0,-2,+2, respectively.
 x0,x1,x2=[Cread(z) for z in nodes[0]['x']]
 assert x0.a>nr and x0.b<-nr and x0.a+x0.b>2*nr
 assert x1.a<-nr and x1.b<-nr and x1.b-x1.a>2*nr
 assert x2.a>nr and x2.b>nr and x2.b-2*x2.a>3*nr
 
 mats=[list(v)for v in obj['initial_matrices']]
 def mm(a,b):return[a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]]
 for z in cuts:
  if z['cut']=='interval01':continue
  sg=1 if z['direction']=='upper_to_lower'else-1
  Cmat=[1,2*sg,0,1]if z['cut']=='negative'else[1,0,2*sg,1];j=z['branch'];mats[j]=mm(mats[j],Cmat)
 i,j=obj['pair'];B=mats[j];rel=mm(mats[i],[B[3],-B[1],-B[2],B[0]])
 assert rel==[73,60,-28,-23],rel
 out={'status':'PASS','arithmetic':'exact Fraction; floating point only proposes candidate boxes','segments':len(segs),'node_disks':3*len(nodes),'cut_crossings':cuts,'final_matrices':mats,'relative_matrix':rel,'max_Rouche_lhs_over_rhs_upper_rounded':str(Q((maxratio.numerator*1000000)//maxratio.denominator+1,1000000)),'min_puncture_margin_lower_rounded':str(Q((minpunct.numerator*1000000)//minpunct.denominator,1000000)),'b_root_disk_rouche_ratio_upper_rounded':str(Q((lhs.numerator*rhs.denominator*1000000)//(lhs.denominator*rhs.numerator)+1,1000000)),'runtime_seconds':round(time.time()-tstart,2)}
 (BASE/'LAMBDA_PATH_CERTIFIED.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2),flush=True)
if __name__=='__main__':
 if '--generate'in sys.argv:generate()
 else:verify()
