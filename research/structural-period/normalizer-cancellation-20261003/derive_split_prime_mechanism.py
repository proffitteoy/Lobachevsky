#!/usr/bin/env python3
"""Exact unramified normalizer-only cancellation, original full Rodrigues sum."""
from exact_content_scan import *
M,m,p=14,1,43;C,mult,U=setup(M);A,D,base=basis_numerators(C,U,m);T=4*C.h*m+C.r
assert T==31 and p>T and A==129 and D%p!=0
x=s.Symbol('x');poly=C.psi.as_expr();roots=[a for a in range(p)if int(poly.subs(x,a))%p==0];assert len(roots)==C.r and len(set(roots))==C.r
# Branch values of B for each original q basis, modulo p; D is a p-unit.
F=s.Matrix([[sum(base[j][v]*pow(root,v,p)for v in range(C.r))*pow(D,-1,p)%p for j in range(C.r)]for root in roots])
det=int(F.det())%p;assert det!=0
Finv=F.inv_mod(p); q0=[int(v)%p for v in Finv[:,0]]
# Normalize one nonzero coordinate to 1 modulo p, then lift it as the integer 1.
idx=next(i for i,v in enumerate(q0)if v);q=[v*pow(q0[idx],-1,p)%p for v in q0];q=[v if v<=p//2 else v-p for v in q];assert q[idx]==1 and math.gcd(*q)==1
examples=[]
for qq in [[1,-1,1],q]:
 cm,dB,db,coords=content(C,mult,A,D,base,qq);values=[]
 for a in roots:
  lift=next(a+p*b for b in range(p)if int(poly.subs(x,a+p*b))%(p*p)==0)
  val=sum(coords[v]*pow(lift,v,p*p)for v in range(C.r))*pow(D,-1,p*p)%(p*p)
  vp=0 if val%p else (1 if val else '>=2')
  values.append({'root_mod43':a,'root_mod1849':lift,'B_mod1849':val,'valuation':vp})
 examples.append({'q':qq,'C_m':str(cm),'branch_values':values,'all_prime_denominator_identity':str(db)==str(dB*A**C.r//cm)})
assert int(examples[0]['C_m'])==43
assert int(examples[1]['C_m'])%43**2==0
harmonic_norms=[{'k':k,'norm':str(C.mulmat(C.U([1,-1,1],k)).det())}for k in range(1,M)]
assert all(v['norm']in('1','-1')for v in harmonic_norms if v['k']!=7)
out={'all_nonzero_harmonic_coefficients_are_units_for_first_q':True,'harmonic_norms_first_q':harmonic_norms,'status':'PASS','M':M,'m':m,'p':p,'T':T,'A_m':A,'real_cyclotomic_polynomial':str(poly),'roots_mod_p':roots,'branch_evaluation_matrix_mod_p':F.tolist(),'matrix_determinant_mod_p':det,'examples':examples,'scope':'Exact one-order original-object mechanism and input for general local linear-algebra lemma. This is not a counterexample to log C_m=o(m) for a fixed q and does not prove an infinite cancellation subsequence.'}
ROOT.joinpath('split-prime-mechanism.json').write_text(json.dumps(out,indent=2,default=int));print(json.dumps(out,indent=2,default=int))
