"""Exact regression for the H_L high-pole identities and the common ideal."""
import sympy as S,json
from math import gcd,comb
from pathlib import Path
ns={};exec(Path(__file__).with_name('check_structure.py').read_text().split('checks=[]')[0],ns)
X,x,y,z,w,v=[ns[k] for k in ('X','x','y','z','w','v')]
rows=[]
for M in (3,4,5,6,8,10,12):
  ell=M//gcd(M,2)
  Psi=S.minpoly(2*S.cos(2*S.pi/M),X)
  def red(P):
    num,den=S.fraction(S.cancel(P))
    return S.rem(S.rem(num,Psi,X)*S.invert(den,Psi,X),Psi,X).expand()
  def redv(P):
    return S.expand(sum(red(co)*v**j for (j,),co in S.Poly(P,v).terms()))
  for n in (1,2):
    F=(((z**ell-w**ell)/(2*S.I))**(2*n)).subs({z:x+S.I*y,w:x-S.I*y},simultaneous=True).expand()
    d,b,A=ns['form'](F,M);A=red(A)
    edge=0
    for (i,j),co in S.Poly(F,x,y).terms():
      assert j%2==0
      edge+=co*(1+(X/2-1)*v)**i*(1-X*X/4)**(j//2)*v**j
    edge=redv(S.expand(edge))
    D0=4**n*ns['L'](d+2)**2
    assert all(co.is_Integer for co in S.Poly(red(D0*A),X).all_coeffs())
    for t in range(1,2*n+1):
      quo,rem=S.div(edge,v**t*(1-v)**t,v)
      assert redv(rem)==0
      B=red(ns['integrate_poly'](quo)/(2-X)**t)
      A=red(B/(2*t)-S.Rational(ell*n+1-t,t)*A)
      b=-S.Rational(ell*n+1-t,t)*b
      assert b==(-1)**t*S.Rational(comb(ell*n,t)*comb(2*n,n),4**n)
      delta=2*ns['L'](t)*D0*(2-X)**t
      integral=red(delta*A)
      assert all(co.is_Integer for co in S.Poly(integral,X).all_coeffs()),(M,n,t,A)
      rows.append({'M':M,'L':ell,'n':n,'t':t,'b':str(b),'A_mod_Psi':str(A),'delta_A_integral':True})
Path(__file__).with_name('high_pole_checks.json').write_text(json.dumps(rows,indent=2))
print('passed',len(rows),'exact high-pole coefficient and full ideal checks')
