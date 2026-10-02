#!/usr/bin/env python3
"""Validated 63D actual d=8 pairing, Arb arithmetic and explicit series tails.
No fit, PSLQ, or word search. See CERTIFICATE.md for analytic bounds.
"""
import sys,json,time,argparse,math
from pathlib import Path
sys.set_int_max_str_digits(0)
HERE=Path(__file__).resolve().parent
from flint import arb,arb_mat,ctx

def isolate_root(lo,hi,bits):
 def p(x,d):return x*x*x-385277200*x*x*d+707092545536*x*d*d-17592186044416*d*d*d
 den=1;pl=p(lo,den);ph=p(hi,den);assert pl*ph<0
 for _ in range(bits):
  lo*=2;hi*=2;den*=2;mid=(lo+hi)//2;pm=p(mid,den)
  if pm*pl<0:hi=mid;ph=pm
  else:lo=mid;pl=pm
 assert p(lo,den)*p(hi,den)<0
 return arb((lo+hi,-bits-1),(hi-lo,-bits-1)),[str(lo),str(hi),bits]

def dot(x,y):return sum((a*b for a,b in zip(x,y)),arb(0))
def infnorm(x):return max(v.abs_upper()for v in x)
def onenorm(x):return sum((v.abs_upper()for v in x),arb(0)).abs_upper()
def maxrad(x):return max(v.rad()for v in x)
def plus(x,y):return[a+b for a,b in zip(x,y)]
def scale(x,a):return[v*a for v in x]

class System:
 def __init__(self,bits):
  data=json.loads((HERE/'newton_d8.json').read_text());bal=json.loads((HERE/'path_balance.json').read_text())
  self.lams=[];self.isolations=[]
  for lo,hi in [(25,26),(1810,1811),(385275364,385275365)]:
   lam,iso=isolate_root(lo,hi,bits);self.lams.append(lam);self.isolations.append(iso)
  self.rs=[1/x for x in self.lams]
  V=arb_mat([[arb(1)for L in self.lams],[(8588832*L-62226694144)/(L*L-383142096*L+726017245184)for L in self.lams],[(34547984*L+4496293888)/(L*L-383142096*L+726017245184)for L in self.lams]])
  Vi=V.inv();PN=[Vi*arb_mat([[arb(v)for v in row]for row in P])*V for P in data['Pnew']]
  self.d=[arb((1,p))for p in bal['powers']];self.a=[arb(s)for s in data['roots']]
  self.super=[self.d[j+3]/self.d[j]for j in range(60)]
  self.rows=[]
  for i in range(3):self.rows.append([-PN[j][i,k]/self.lams[i]*self.d[3*j+k]/self.d[60+i]for j in range(21)for k in range(3)])
  self.Cnorm=max([abs(self.a[j//3])+(self.super[j]if j<60 else 0)for j in range(63)]).abs_upper()
  self.Rnorm=[onenorm(row)for row in self.rows]
  self.norms=[self.Cnorm]+self.Rnorm
  self.poles=[arb(0)]+self.rs
 def Mv(self,p,y):
  if p==0:return[self.a[j//3]*y[j]+(self.super[j]*y[j+3]if j<60 else 0)for j in range(63)]
  out=[arb(0)for _ in range(63)];out[59+p]=dot(self.rows[p-1],y);return out
 def vM(self,p,y):
  if p==0:return[self.a[j//3]*y[j]+(self.super[j-3]*y[j-3]if j>=3 else 0)for j in range(63)]
  return scale(self.rows[p-1],y[59+p])
 def combine(self,states,row=False):
  out=self.vM(0,states[0])if row else self.Mv(0,states[0])
  for p in range(1,4):
   if row:
    c=states[p][59+p]
    for j in range(63):out[j]+=c*self.rows[p-1][j]
   else:out[59+p]+=dot(self.rows[p-1],states[p])
  return out
 def frobenius(self,i,N,t,rad=arb('1/2'),row=False):
  """Local t=1-z/r_i, canonical hhat (column) or lambda_loc (row)."""
  singular=i+1
  ps=[arb(1)]+[1-r/self.rs[i]for r in self.rs]
  regular=[p for p in range(4)if p!=singular]
  def mv(p,y):return self.vM(p,y)if row else self.Mv(p,y)
  def A(n,y):
   out=[arb(0)for _ in range(63)]
   for p in regular:
    x=mv(p,y);f=-1/ps[p]**(n+1)
    out=[a+f*b for a,b in zip(out,x)]
   return out
  e=[arb(0)for _ in range(63)];e[60+i]=1/self.d[60+i]
  if not row:
   u=A(0,e);ru=self.Mv(singular,u);v1=[-a-b for a,b in zip(u,ru)]
   obs=plus(A(0,v1),A(1,e));ro=self.Mv(singular,obs)
   y0=[-a-b/2 for a,b in zip(obs,ro)]
  else:y0=[arb(0)for _ in range(63)]
  states={p:scale(y0,-1/ps[p])for p in regular}
  ys=[y0];power=arb(1);value=y0[:];normfun=onenorm if row else infnorm;norms=[normfun(y0)]
  a0=scale(self.rows[i],-self.d[60+i]/2)
  for n in range(1,N+1):
   rhs=[arb(0)for _ in range(63)]
   for p in regular:rhs=plus(rhs,mv(p,states[p]))
   if row:
    if n==2:yn=a0
    elif n==1:yn=[arb(0)for _ in range(63)]
    else:
     rr=self.vM(singular,rhs);yn=[(-a+b/(n-2))/n for a,b in zip(rhs,rr)]
   else:
    rr=self.Mv(singular,rhs);yn=[(a+b/(n+2))/n for a,b in zip(rhs,rr)]
   for p in regular:states[p]=[(a-b)/(-ps[p])for a,b in zip(yn,states[p])]
   power*=t;value=[v+power*y for v,y in zip(value,yn)];norms.append(normfun(yn))
  # Absolute coefficient-norm tail at rad via recurrence, then geometric shrink to t.
  regbound=sum((self.norms[p]/(ps[p].abs_lower()-rad)for p in regular),arb(0))
  den=N+1-self.norms[singular]-rad*regbound
  if not den>0:raise RuntimeError('Frobenius tail denominator not positive '+str(den))
  numerator=arb(0)
  for p in regular:
   dist=ps[p].abs_lower();ratio=rad/dist;ss=norms[0];rpow=arb(1)
   for nn in norms[1:]:rpow*=rad;ss=ratio*ss+nn*rpow
   numerator+=rad*self.norms[p]/dist/(1-ratio)*ss
  tail=(t.abs_upper()/rad)**(N+1)*numerator/den
  numeric=onenorm([v.rad()for v in value])if row else maxrad(value)
  error=(numeric+tail).abs_upper()
  return [v.mid()for v in value],error,{'tail':str(tail),'rounding':str(numeric),'den':str(den),'norm':str(normfun(value))}
 def step(self,y,c,h,N):
  factors=[h/(c-p)for p in self.poles]
  states=[scale(y,f)for f in factors];value=y[:];yn=y[:]
  for n in range(N):
   rhs=self.combine(states);yn=[x/(n+1)for x in rhs]
   value=plus(value,yn)
   for p in range(4):states[p]=[(a-b)*factors[p]for a,b in zip(yn,states[p])]
  # Cauchy disk radius rho=2|h|; path amplification along straight segment.
  hh=h.abs_upper();rho=2*hh
  ds=[(c-p).abs_lower()for p in self.poles]
  assert all(d>rho for d in ds)
  M=sum((norm/(d-rho)for norm,d in zip(self.norms,ds)),arb(0))
  tail=infnorm(y)*(rho*M).exp()*arb(2)**(-N)
  # Integral norm bound; pole lies outside segment and all locations are real.
  growth=arb(0)
  for norm,p in zip(self.norms,self.poles):
   q=((c+h-p)/(c-p)).abs_lower()if c>p else ((c-p)/(c+h-p)).abs_lower()
   # avoid underestimated log: compute with complete enclosing arb ratio and upper.
   ratio=(c+h-p)/(c-p)if c>p else(c-p)/(c+h-p)
   growth+=norm*ratio.log().abs_upper()
  amp=growth.exp()
  numeric=maxrad(value)
  return[v.mid()for v in value],tail+numeric,amp,{'tail':str(tail),'rounding':str(numeric),'growth_log':str(growth),'norm':str(infnorm(value))}

def main():
 p=argparse.ArgumentParser();p.add_argument('--bits',type=int,default=4096);p.add_argument('--order',type=int,default=2048);p.add_argument('--output',default='certificate.json');p.add_argument('--uncertified',action='store_true');args=p.parse_args()
 ctx.prec=args.bits;start=time.time();S=System(args.bits+64)
 print('system ready',time.time()-start,'norms',[str(x)for x in S.norms],flush=True)
 y,E,fh=S.frobenius(2,args.order,arb('-1/4'))
 row,Er,fr=S.frobenius(1,args.order,arb('1/4'),row=True)
 print('frobenius done',time.time()-start,fh,fr,flush=True)
 c=5*S.rs[2]/4;end=3*S.rs[1]/4;steps=[];totalgrowth=arb(0)
 while c<end:
  dist=min(float((c-p).abs_lower())for p in S.poles)
  h=arb((1,math.floor(math.log2(dist/4))))
  if c+h>end:h=end-c
  y,e,amp,info=S.step(y,c,h,args.order)
  E=(E*amp+e).abs_upper();totalgrowth+=amp.log();c+=h
  info.update({'z':str(c),'error':str(E)})
  steps.append(info)
  if len(steps)%5==0:print('step',len(steps),'time',round(time.time()-start,2),'z',float(c),'log10err',float(E.log()/arb(10).log()),'log10norm',float(infnorm(y).log()/arb(10).log()),flush=True)
  if len(steps)>500:raise RuntimeError('too many steps')
 scalar=dot(row,y)
 err=E*onenorm(row)+Er*infnorm(y)+E*Er
 result=scalar+arb(0,err)
 imaginary=-2*arb.pi()*result
 out={'bits':args.bits,'order':args.order,'normalization':'Ahat_1B=-2*pi*i*lambda_loc1(hhatB); hhat_U=t^18 v/18!, v0=1, d=8 and m=2.','full_dimension':63,'root_isolations':S.isolations,'lambdas':[str(x)for x in S.lams],'residue_norms':[str(x)for x in S.norms],'hhat_frobenius':fh,'lambda_frobenius':fr,'steps':steps,'total_growth_log':str(totalgrowth),'raw_midpoint_pairing':str(scalar),'pairing_absolute_error_bound':str(err),'column_error_bound':str(E),'row_error_bound':str(Er),'lambda_pairing':str(result),'Ahat_imaginary_part':str(imaginary),'contains_zero':result.contains(0),'certificate_method':'outward-rounded real-ball arithmetic with explicit tails'}
 (HERE/args.output).write_text(json.dumps(out,indent=2));print('FINAL',out['lambda_pairing'],out['Ahat_imaginary_part'],'contains0',out['contains_zero'],'certified',not out['contains_zero'],flush=True)
if __name__=='__main__':main()
