#!/usr/bin/env python3
"""Finite theta QA, fixed M=k=4 only; no conjecture search."""
import mpmath as mp
import json,time
from pathlib import Path

def run(dps,N,J):
 mp.mp.dps=dps
 q=T=mp.exp(-2*mp.pi);h=mp.sqrt(q);A=20;n=5;k=4;D=44;Na=3960;mu=5;r=1
 kap=T**(mu-18)
 def qp(z):
  ans=mp.mpc(1);p=mp.mpf(1)
  for j in range(N):ans*=1-z*p;p*=T
  return ans
 # plus convention; normalization retained but cancels in ratios
 def theta(z):
  B=3*J;term=T**(B*(B+1)//2)*z**(-B);ratio=z*T**(-B);terms=[]
  for j in range(-B,B+1):
   terms.append(term);term*=ratio;ratio*=T
  return mp.fsum(terms)
 def dt(v):return theta(T**(-mp.mpf('.5'))*v**n)/theta(T**(-mp.mpf('.5'))*v)
 def phi(c):return qp(-h*c)**n/qp(-h*c**n)
 def K(v):
  s=mp.j*mp.log(v)/(2*mp.pi)
  # tau=i => -pi*i*A*t^2=-pi*A*s^2 and 2*pi*mu*t/b=-2*pi*i*mu*s
  return mp.fsum([mp.exp(-mp.pi*A*(s+j)**2-2*mp.pi*mp.j*mu*(s+j))*phi(mp.exp(2*mp.pi*(s+j))) for j in range(-J,J+1)])
 vi=[T**(mp.mpf(i)/Na) for i in range(1,D+1)]
 prod=mp.fprod(vi);wi=[kap*vi[i]/prod for i in range(D)]
 denom=[theta(-vi[i]/wi[i])*mp.fprod(theta(-vi[i]/vi[j]) for j in range(D) if j!=i) for i in range(D)]
 Hv=[dt(v)*K(v) for v in vi]
 def lag(v,i):return theta(-v/wi[i])*mp.fprod(theta(-v/vi[j]) for j in range(D) if j!=i)/denom[i]
 result={'dps':dps,'product_terms':N,'bilateral_half_width':J,'theta_half_width':3*J,'points':[]}
 for turn in [mp.mpf(0),mp.mpf(1)/7,mp.mpf(2)/7]:
  v=T**mp.mpf('.25')*mp.exp(2*mp.pi*mp.j*turn)
  direct=dt(v)*K(v);terms=[Hv[i]*lag(v,i) for i in range(D)];recon=mp.fsum(terms)
  original=qp(-T**(-mp.mpf('.5'))*v**5)/qp(-T**mp.mpf('.5')*v)**5/dt(v)
  reduced=(1+T**(-mp.mpf('.5'))*v)*qp(-T**mp.mpf('1.5')/v)/(qp(-T**mp.mpf('.5')*v)**4*qp(-T**mp.mpf('1.5')/v**5))
  result['points'].append({'turn':mp.nstr(turn,20),'direct_H_real':mp.nstr(direct.real,100),'direct_H_imag':mp.nstr(direct.imag,100),'interpolation_relative_error':mp.nstr(abs(recon-direct)/abs(direct),12),'cancellation_digits':mp.nstr(mp.log10(mp.fsum(abs(t) for t in terms)/abs(recon)),12),'W_relative_error':mp.nstr(abs(original-reduced)/abs(original),12)})
 return result
if __name__=='__main__':
 out=[]
 for args in [(260,180,16),(340,220,20),(420,260,24)]:
  start=time.time();x=run(*args);x['seconds']=time.time()-start;out.append(x)
  print(json.dumps(x),flush=True)
  Path(__file__).with_name('results.json').write_text(json.dumps(out,indent=2))
