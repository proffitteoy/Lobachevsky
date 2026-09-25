"""Reproduce the fixed-q Legendre common-factor results.
Python >=3.11, sympy. This is finite exact verification, not a proof of
Milnor B or an extrapolation of after-summation cancellation.
Run: python scripts/verify_gcd.py
"""
from math import gcd,lcm,comb,log,isqrt
from fractions import Fraction as F
from pathlib import Path
from functools import reduce
import sys,time,json
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form,hermite_normal_form
from sympy.polys.domains import ZZ
sys.set_int_max_str_digits(0)
from cyclotomic import Field, x
from functools import lru_cache
@lru_cache(None)
def weights(n):
    return tuple([1]+[comb(n,j)*comb(n+j,j)//2 for j in range(1,n+1)])


def primitive(v):
 ds=lcm(*(sp.denom(x) for x in v)); ns=[int(x*ds) for x in v];g=reduce(gcd,ns)
 return tuple(x//g for x in ns)

def uq_list(K,q):
 return [tuple(sum(qi*K.u(a*k)[i] for qi,a in zip(q,K.I)) for i in range(K.r)) for k in range(K.M)]

def deepest_q(K):
 rows=[];q=tuple([1]+[0]*(K.r-1));k0=1
 for k in range(1,K.r+1):
  rows.extend([[K.u(a*k)[i] for a in K.I] for i in range(K.r)])
  null=sp.Matrix(rows).nullspace()
  if not null:return q,k
  q=primitive(null[0])
 raise AssertionError('Vandermonde failed')

def vp(n,p):
 if n==0:return 10**9
 ret=0
 while n%p==0:ret+=1;n//=p
 return ret

def calc(K,q,n,ideal=True):
 h,r=K.h,K.r;L=h*n+r
 ls=[1]*(L+1)
 for k in range(1,L+1):ls[k]=lcm(ls[k-1],k)
 ell=ls[-1];ws=weights(n);A=sum(ws);D=A*ell**2
 tails=[0]*(n+1);gcdtails=[0]*(n+1)
 for j in range(n,-1,-1):
  tails[j]=ws[j]+(tails[j+1] if j<n else 0)
  gcdtails[j]=gcd(ws[j],gcdtails[j+1] if j<n else 0)
 U=uq_list(K,q);m0=next(k for k in range(1,r+1) if any(U[k]))
 X=[0]*r;G=0;ct=[0]*K.M
 for k in range(1,L+1):
  u=U[k%K.M]
  if not any(u):continue
  j=max(0,(k-r+h-1)//h);c=(ell//k)**2
  X=[x+c*tails[j]*ui for x,ui in zip(X,u)]
  d=c*gcdtails[j];G=gcd(G,d);ct[k%K.M]=gcd(ct[k%K.M],d)
 assert ell**2%G==0
 for p in sp.primerange(isqrt(L)+1,L+1):
  if p==2:continue
  # Frobenius support: q-dependent exceptional primes affect units, not zero pattern.
  expected=2 if m0*p>L else (1 if p>n and (h-m0)*p<=h*n+h-r-1 else 0)
  assert vp(G,p)==expected,(K.M,q,n,p,vp(G,p),expected)
 kappa=F(m0,h-m0)+2*h*(1-F(1,m0))
 lam=2*h-kappa
 rec={'M':K.M,'h':h,'r':r,'n':n,'q':q,'m0':m0,'scalar_gcd':str(G),'scalar_gcd_rate':log(G)/n,'kappa':str(kappa),'lambda':str(lam),'threshold_rate':(r-1)*log(3+2*2**.5)+2*r*h}
 rec['term_proven_asymptotic_rate']=r*float(kappa)
 if ideal:
  assert any(X)
  # Extract scalar gcd before lattice reductions, to limit bit lengths.
  assert all(x%G==0 for x in X)
  D0=D//G;Y=[x//G for x in X]
  H=sp.eye(r)*D0
  for t,c in enumerate(ct):
   if c:
    assert c%G==0
    H=hermite_normal_form(H.row_join(K.mul_matrix([c//G*x for x in U[t]])))
  nt_extra=abs(int(H.det()));Ct=(G**r)*nt_extra
  S=smith_normal_form(K.mul_matrix(Y),domain=ZZ)
  ss=[abs(int(S[i,i])) for i in range(r)];assert all(ss)
  Cs=1
  for s in ss:Cs*=gcd(D0,s)
  Ctrue=(G**r)*Cs;nd=D**r//Ctrue
  assert Ctrue%Ct==0
  rec.update({'normalizer':str(A),'standard_denominator':str(D),'term_ideal_norm':str(Ct),'true_gcd_ideal_norm':str(Ctrue),'extra_after_sum_norm':str(Ctrue//Ct),'denominator_ideal_norm':str(nd),'H_fin_rate':log(nd)/n,'true_gcd_rate':log(Ctrue)/n,'term_ideal_rate':log(Ct)/n,'after_sum_rate':log(Ctrue//Ct)/n,'budget_over_n':(n*log(3+2*2**.5)-log(nd)-.5*log(n))/n})
  # Independent summation order, with exact rational coefficients.
  if n<=23:
   direct=[F(0)]*r
   for j,w in enumerate(ws):
    part=[F(0)]*r
    for k in range(1,h*j+r+1):
     part=[z+F(ui,k*k) for z,ui in zip(part,U[k%K.M])]
    direct=[z+w*t for z,t in zip(direct,part)]
   assert all(F(X[i],ell**2)==direct[i] for i in range(r))
  # The discrepancy between ideal and scalar termwise gcd is bounded
  # by a single fixed product of norms, independently of n.
  unit_product=1
  for u in U:
   if any(u):unit_product*=abs(int(K.mul_matrix(u).det()))
  assert unit_product%nt_extra==0
  rec['_X']=X;rec['_D']=D;rec['_tails']=tails;rec['_U']=U;rec['_ell']=ell;rec['_global_smith']=[int(s*G) for s in ss]
 return rec

def verify_local(K,rec):
 n=rec['n'];h=K.h;r=K.r;L=h*n+r;A=int(rec['normalizer']);W=rec['_tails'];U=rec['_U'];X=rec['_X'];ell=rec['_ell'];ss=rec['_global_smith'];out=[]
 for p in sp.primerange(isqrt(L)+1,L+1):
  if p==2 or K.M%p==0 or A%p==0:continue
  p2=p*p;Z=[0]*r
  for m in range(1,L//p+1):
   j=max(0,(m*p-r+h-1)//h)
   c=W[j]*pow(m*m,-1,p2)%p2
   Z=[(x+c*v)%p2 for x,v in zip(Z,U[(m*p)%K.M])]
  scalar=pow((ell//p)**2,-1,p2)
  assert all(Z[i]==(X[i]*scalar)%p2 for i in range(r))
  # If every entry is zero mod p^2, local cancellation equals 2r.
  S=smith_normal_form(K.mul_matrix(Z),domain=ZZ)
  exp_local=sum(min(2,vp(abs(int(S[i,i])),p)) for i in range(r))
  exp_global=sum(min(2,vp(s,p)) for s in ss)
  assert exp_local==exp_global
  f=sp.Poly(sum(v*x**j for j,v in enumerate(K.poly)),x,modulus=p)
  zz=sp.Poly(sum(v*x**j for j,v in enumerate(Z)),x,modulus=p)
  g1=sp.gcd(f,zz).degree()
  s1=sum(vp(abs(int(S[i,i])),p)>=1 for i in range(r))
  assert s1==g1
  out.append({'M':K.M,'n':n,'q':rec['q'],'ell':p,'g1':int(g1),'g2':int(exp_local-g1),'C_exponent':int(exp_local),'H_exponent':2*r-int(exp_local),'verified':True})
 return out


@lru_cache(None)
def normalizer_primes(n):
 return tuple(int(p) for p in sp.factorint(sum(weights(n))))

def verify_all_prime_layers(K,rec):
 """Check (30)-(31), including normalization and ramified primes.
 Used only at n=23: factoring A_n is not needed for the global algorithm.
 """
 n=rec['n'];L=K.h*n+K.r;A=int(rec['normalizer']);W=rec['_tails'];U=rec['_U']
 X=rec['_X'];ls=rec['_ell'];ss=rec['_global_smith'];out=[]
 ps=sorted(set(sp.primerange(2,L+1))|set(normalizer_primes(n)))
 for p in ps:
  nu=vp(ls,p);a=vp(A,p);e=a+2*nu;mod=p**e;Z=[0]*K.r
  for k in range(1,L+1):
   b=vp(k,p);k0=k//(p**b);j=max(0,(k-K.r+K.h-1)//K.h)
   c=(W[j]*pow(p,2*nu-2*b,mod)*pow(k0*k0,-1,mod))%mod
   Z=[(z+c*u)%mod for z,u in zip(Z,U[k%K.M])]
  unit=pow((ls//p**nu)**2,-1,mod)
  assert all(Z[i]==X[i]*unit%mod for i in range(K.r))
  S=smith_normal_form(K.mul_matrix(Z),domain=ZZ)
  c=sum(min(e,vp(abs(int(S[i,i])),p)) for i in range(K.r))
  assert c==sum(min(e,vp(s,p)) for s in ss)
  out.append({'M':K.M,'n':n,'q':rec['q'],'ell':p,'A_valuation':a,'lcm_valuation':nu,'D_valuation':e,'C_exponent':c,'H_exponent':K.r*e-c,'verified':True})
 return out

def clean(rec):return {k:v for k,v in rec.items() if not k.startswith('_')}

def main():
 st=time.time();results=[];locals=[];all_primes=[]
 for M in (8,10,14,16,18,20,22,24,26,28,30,32):
  K=Field(M);qdeep,k=deepest_q(K)
  qs=list(dict.fromkeys([tuple([1]+[0]*(K.r-1)),tuple((-1)**i*(i+1) for i in range(K.r)),qdeep]))
  for n in (23,47,97):
   for q in qs:
    rec=calc(K,q,n)
    if n in (23,47):locals+=verify_local(K,rec)
    if n==23:all_primes+=verify_all_prime_layers(K,rec)
    results.append(clean(rec))
  print('M',M,'qdeep',qdeep,'m0',k,'elapsed',round(time.time()-st,2),flush=True)
 p=Path(__file__).resolve().parents[1]/'results';p.mkdir(exist_ok=True)
 (p/'gcd_heights.json').write_text(json.dumps(results,indent=2))
 (p/'local_residues.json').write_text(json.dumps(locals,indent=2))
 (p/'all_prime_layers.json').write_text(json.dumps(all_primes,indent=2))
 (p/'summary.json').write_text(json.dumps({'records':len(results),'local_checks':len(locals),'all_prime_checks':len(all_primes),'seconds':time.time()-st,'all_checks_passed':True,'claim':'Finite verification only; Milnor B remains unproved','python':sys.version,'sympy':sp.__version__},indent=2))
 print('DONE',len(results),len(locals),len(all_primes),time.time()-st)
if __name__=='__main__':main()
