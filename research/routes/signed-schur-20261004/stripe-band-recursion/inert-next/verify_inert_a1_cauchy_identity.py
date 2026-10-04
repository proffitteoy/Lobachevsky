"""Verify the symbolic A1 kernel identities in the same two fixed checks.
No extra prime or parameter sampling. Every left-kernel basis vector is checked.
"""
from pathlib import Path
import importlib.util,json
reports=[]
for name in ('check_inert_rank_formula','check_inert_e7_formula'):
 spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'));x=importlib.util.module_from_spec(spec);spec.loader.exec_module(x)
 p,r,m,k,L,R=x.p,x.r,x.m,x.k,x.L,x.R;e=p%12;z=(0,1);zero=(0,0)
 arms=[]
 for j in range(-k,k+1):
  d=12*abs(j)
  if d<=R+1:continue
  for n in range(L-d+1):
   if p-d-1<n<p-R-3:arms.append((j,n,x.mono(j,n)))
 N=len(arms);G=[[x.pole(f,g,1)for _,__,g in arms]for _,__,f in arms]
 rank,rows=x.eliminate([G[i]+[(int(i==j),0)for j in range(N)]for i in range(N)],N)
 asserts=0;nonzero=0
 for row in rows:
  v=[tuple(map(int,t))for t in row[N:]]
  for sign in(1,-1):
   def fn(n):return {sign*j:v[ii]for ii,(j,nn,f)in enumerate(arms)if j*sign>0 and nn==n and v[ii]!=zero}
   def combine(terms):
    out={}
    for coef,rr in terms:
     for j,c in rr.items():out[j]=x.add(out.get(j,zero),x.mul(coef,c))
    return {j:c for j,c in out.items()if c!=zero}
   def h(q):
    return fn(12*q+10)if e==5 else combine([(z,fn(12*q+11)),((-1%p,0),fn(12*q+10))])
   def at(rr,T):
    out=zero
    for j,c in rr.items():out=x.add(out,x.scale(c,pow((T+12*j)%p,-1,p)))
    return out
   for NN in range(R+3,p):
    if NN%12>=3:
     assert combine([((1,0),fn(NN)),((0,-1%p),fn(NN-1)),((1,0),fn(NN-2))])=={}
     asserts+=1
   for q in range(r,m-r+1):assert h(q)=={};asserts+=1
   initial=h(r-1)
   if e==7:assert initial=={};asserts+=1
   else:
    poles=list(range(m-r+1,m+1));nodes=list(range(r+1,2*r))
    assert set(initial)<=set(poles);asserts+=1
    for ell in nodes:assert at(initial,12*ell)==zero;asserts+=1
    nonzero+=bool(initial)
    # Check (5.2) via its residues at all possible poles.
    first=poles[0]
    def numerator(T):
     o=1
     for ell in nodes:o=o*(T-12*ell)%p
     return o
    num=numerator(-12*first);den=1
    for jj in poles:
     if jj!=first:den=den*(12*(jj-first))%p
    lam=x.scale(initial.get(first,zero),den*pow(num,-1,p)%p)
    for jj in poles:
     den=1
     for hh in poles:
      if hh!=jj:den=den*(12*(hh-jj))%p
     predicted=x.scale(lam,numerator(-12*jj)*pow(den,-1,p)%p)
     assert initial.get(jj,zero)==predicted;asserts+=1
 reports.append(dict(p=p,r=r,arm_dimension=N,kernel_basis_dimension=N-rank,all_kernel_identity_assertions=asserts,nonzero_initial_functions=nonzero,pass_=True))
 print(reports[-1],flush=True)
Path(__file__).with_name('A1_CAUCHY_IDENTITY_CHECKS.json').write_text(json.dumps(reports,indent=2))
