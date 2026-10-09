from __future__ import annotations
import sympy as s
from sympy.polys.matrices import DomainMatrix
from sympy.matrices.normalforms import smith_normal_form
from functools import lru_cache
from math import gcd, comb, lcm
from fractions import Fraction
import time, json, sys, os
if hasattr(sys, "set_int_max_str_digits"): sys.set_int_max_str_digits(0)
X,Z=s.symbols('X Z')
@lru_cache(None)
def field(M):
 phi=s.Poly(s.cyclotomic_poly(M,Z),Z);r=phi.degree()//2
 t0=s.Poly(2,X);t1=s.Poly(X,X);ps=s.Poly(phi.nth(r),X)
 for k in range(1,r+1):
  tk=t1 if k==1 else s.Poly(X,X)*t1-t0
  if k>1:t0,t1=t1,tk
  ps+=int(phi.nth(r+k))*tk
 K=s.QQ.alg_field_from_poly(ps,alias='th')
 theta=K.unit
 u=[K.zero,K.one]
 for k in range(1,M):u.append(theta*u[-1]-u[-2])
 assert u[M]==K.zero
 return K,ps,u
@lru_cache(None)
def natural(M,q,A):
 K,ps,u=field(M);I=tuple(a for a in range(1,M//2) if gcd(a,M)==1)
 U=[sum((K.convert(qa)*u[(a*k)%M] for a,qa in zip(I,q)),K.zero) for k in range(M)]
 s1=[K.zero];s2=[K.zero]
 for k in range(1,M*A+1):
  v=U[k%M]/K.convert(k)
  s1.append(s1[-1]+v);s2.append(s2[-1]+v/K.convert(k))
 B=[]
 for i in range(A+1):
  row=[]
  for j in range(A+1):
   row.append(-s2[M*i] if i==j else (s1[M*j]-s1[M*i])/K.convert(M*(j-i)))
  B.append(row)
 return B

def norm_den(v,M):
 K,ps,u=field(M);r=ps.degree();cc=[s.Rational(c.numerator,c.denominator) for c in v.to_list()]
 pol=s.Poly.from_list(cc,X);D=s.ilcm(*[c.q for c in cc]) if len(cc)>1 else (cc[0].q if cc else s.Integer(1))
 P=s.Poly(pol*D,X);cols=[]
 for j in range(r):
  rem=(P*s.Poly(X**j,X)).rem(ps)
  cols.append([int(rem.nth(i)) for i in range(r)])
 mat=s.Matrix(r,r,lambda i,j:cols[j][i]);sm=smith_normal_form(mat,domain=s.ZZ)
 nd=s.Integer(1)
 for i in range(r):nd*=D//s.gcd(D,sm[i,i])
 norm=mat.det()/D**r
 return int(nd),norm,tuple(cc)

def Vmatrix(A,B,d):
 return s.Matrix(A+1,d,lambda j,i:(-1)**(j+B+i)*comb(A,j)*comb(B+j,B)*(1 if i==0 else comb(j+i-1,i)) if not(j==0 and i>0) else 0)

def lograt(x):
 return float(s.log(abs(x)).evalf(18))

def evaluate(M,q,d,B,kind='compressed'):
 if M<4 or M%2 or d<2 or B<0: raise ValueError('Require even M>=4, d>=2, B>=0')
 if kind not in ('compressed','legendre','natural'): raise ValueError('Unknown basis kind')
 q=tuple(q)
 if len(q)!=int(s.totient(M))//2 or not any(q): raise ValueError('Invalid fixed direction')
 A=d+B-1 if kind in ('compressed','legendre') else d-1
 if kind=='compressed': V=Vmatrix(A,B,d)
 elif kind=='legendre': V=s.Matrix(A+1,d,lambda j,i: (-1)**j*comb(B+i,j)*comb(B+i+j,j) if j<=B+i else 0)
 else: V=s.eye(d)
 K,ps,u=field(M);r=ps.degree();N=natural(M,q,A)
 # multiply in coefficient field, use integer coefficients without symbolic expressions.
 VI=[[int(V[j,i]) for i in range(d)] for j in range(A+1)]
 NV=[[sum((N[i][j]*K.convert(VI[j][l]) for j in range(A+1) if VI[j][l]),K.zero) for l in range(d)] for i in range(A+1)]
 Bmat=[[sum((K.convert(VI[j][i])*NV[j][l] for j in range(A+1) if VI[j][i]),K.zero) for l in range(d)] for i in range(d)]
 C=V.T*V;detC=C.det(method='domain-ge');
 detB=DomainMatrix(Bmat,(d,d),K).det();beta=detB/K.convert(detC)
 if beta==K.zero:return {'M':M,'q':q,'d':d,'B':B,'kind':kind,'zero':True}
 nd,norm,coeff=norm_den(beta,M)
 H=s.Matrix(A+1,A+1,lambda i,j:s.Rational(1,M*(i+j)+1));G=V.T*H*V
 ratio=G.det(method='domain-ge')/detC
 tau=(C.inv()*G).trace()
 Q=sum(abs(x) for x in q);C0=s.Rational((M//2-1)*M*Q,4);L0=s.Rational(M*Q,2)
 bound=nd*C0**d*ratio*(C0*tau+L0)**(d*(r-1))
 return {'M':M,'q':q,'d':d,'B':B,'A':A,'kind':kind,'zero':False,'den_norm':str(nd),
  'norm':str(norm),'coefficients_desc':[str(x) for x in coeff], 'detC':str(detC),
  'gram_ratio':str(ratio),'tau':str(tau),'arch_bound':str(C0**d*ratio),
  'certificate':str(bound),'log_certificate_per_d2':lograt(bound)/d**2,
  'log_den_per_d2':lograt(nd)/d**2,'energy_per_d2':-lograt(ratio)/d**2}

if __name__=='__main__':
 M=int(sys.argv[1]) if len(sys.argv)>1 else 8
 r=int(s.totient(M))//2
 qs=[tuple([1]+[0]*(r-1)),tuple((-1)**j for j in range(r))]
 out=[]
 for q in qs:
  for d in [2,3,4,5,6]:
   for B in [0,d//2,d]:
    t=time.time();ans=evaluate(M,q,d,B);out.append(ans)
    print(M,q,d,B,ans.get('log_certificate_per_d2'),ans.get('log_den_per_d2'),round(time.time()-t,3),flush=True)
    json.dump(out,open(os.path.join(os.path.dirname(__file__),f'scan_{M}.json'),'w'),indent=2)
