"""Only the existing r1,m5,p61 case; verifies every new lift and boundary formula."""
from pathlib import Path
from math import comb
import json
base=Path(__file__).with_name('check_arm_boundary.py').read_text()
exec(base.split('for a in [0,6]:')[0])
all_results=[]
corner=[(p+U,V)for U in range(12*r)for V in range(12*r)if(p+U-V)%12==0]
assert len(corner)==12*r*r
for a in [0,6]:
 A=a+1;YY={};UU={};R=[]
 for ell in range(-k,k+1):
  d=12*abs(ell);n=L-d+1
  U=list(range(p))if abs(ell)<=r else[b for b in range(n)if b<=p-d-A or b>=p-12*r-A-1]
  UU[ell]=U
  H=[[leadD(mono(ell,b),mono(-ell,c),A)for c in U]for b in U]
  h=[int(b==p-d-A)for b in U]
  yy=solve(H,h)if U else[]
  YY[ell]=[(mono(ell,b),cc)for b,cc in zip(U,yy)if cc]
  if abs(ell)>r:
   R.extend(mono(ell,b)for b in range(n)if b not in U)
 def eff(f,ell):
  return(poleE(f,mono(ell,0),A)-sum(cc*poleD(f,g,A)for g,cc in YY[ell]))%p
 checks=0
 for f in corner:
  U,V=f[0]-p,f[1]
  for ell in range(-k,k+1):
   C,D=12*max(ell,0),12*max(-ell,0);delta=U-V+C-D
   X=[]
   if delta%p:
    for aa,coeff in[(V-C,1),(U-D,-inv(2))]:
     idx=aa if aa>=0 else p+aa
     coeff=coeff*(1 if aa>=0 else 4)*inv(delta)%p
     if idx in UU[ell]:X.append((mono(-ell,idx),coeff))
   for s in range(L-12*abs(ell)+1):
    row=mono(ell,s)
    assert(sum(cc*leadD(row,g,A)for g,cc in X)-poleD(f,row,A))%p==0,(a,f,ell,s,delta,X)
    checks+=1
   assert eff(f,ell)==0,(a,f,ell,eff(f,ell))
   checks+=1
  assert all(poleD(f,g,A)==0 for g in R)
 all_results.append({'a':a,'positive_corner_dimension':len(corner),'corner_response_boundary_assertions':checks})
 if a==6:
  beta=[]
  for q in range(r+1):
   cc=(-1)**q*comb(r,q)
   for hh in range(1,r+1):cc=cc*(12*(q+hh)-1)*inv(12*hh-1)%p
   beta.append(cc%p)
  I=list(range(r+1,m));Cauchy=[[inv(j+ell)for j in I]for ell in I]
  rhs=[-inv(m+ell)%p for ell in I]
  c=solve(Cauchy,rhs)+[1];js=I+[m]
  terms=[((p-1+12*q,p-1-12*j),c0*beta[q]%p)for j,c0 in zip(js,c)for q in range(r+1)]
  assert all(f in R for f,cc in terms)
  wchecks=0
  for j in js:
   for q in range(r+1):
    f=(p-1+12*q,p-1-12*j)
    for ell in range(-k,k+1):
     expected=z*inv(24*(j+ell))%p if(q==0 and ell in I)else 0
     assert eff(f,ell)==expected,(j,q,ell,eff(f,ell),expected)
     wchecks+=1
  for ell in range(-k,k+1):
   assert sum(cc*eff(f,ell)for f,cc in terms)%p==0
   wchecks+=1
  for g in R:
   assert sum(cc*poleD(f,g,A)for f,cc in terms)%p==0
   wchecks+=1
  all_results[-1].update({'W_generator_terms':terms,'W_formula_boundary_radical_assertions':wchecks,'c_coefficients':c,'c_chain_indices':js})
out={'pass':True,'parameters':{'p':p,'m':m,'r':r,'k':k,'z':z},'cases':all_results,'scope':'Same single previously fixed r1 case, both offsets; exact moment checks for all proposed corner and W response/boundary/radical identities; no prime scan'}
Path(__file__).with_name('EXACT_ARM_LIFTS_SINGLE_CASE_CHECK.json').write_text(json.dumps(out,indent=2))
print(json.dumps(out,indent=2))
