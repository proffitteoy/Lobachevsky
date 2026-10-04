import mpmath as m
from fractions import Fraction as Q
from math import gcd
m.mp.dps=65
exps={'x':{2:2,12:4,4:-4,6:-2},'P4':{4:-1,6:4,8:-4,12:1},'P6':{6:-4,8:9,12:-6,24:1}}
def eta(t):
 q=m.exp(2j*m.pi*t)
 return m.exp(m.pi*1j*t/12)*m.qp(q,q)
def etaq(t,es):
 return m.fprod(eta(d*t)**e for d,e in es.items())
for c in [1,2,3,4,6,8,12]:
 t=m.mpc(Q(1,c).numerator/Q(1,c).denominator,'0.001')
 print(c,*[nm+'='+m.nstr(etaq(t,es),15) for nm,es in exps.items()])
