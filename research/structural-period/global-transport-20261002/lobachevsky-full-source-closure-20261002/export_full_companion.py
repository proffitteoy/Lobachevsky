#!/usr/bin/env python3
import argparse,json,sympy as s
from source_closure import *
p=argparse.ArgumentParser();p.add_argument('--M',type=int,default=3);p.add_argument('--d',type=int,default=2);args=p.parse_args()
A,meta=full_companion(args.M,args.d,verbose=True)
z=s.Symbol('z'); ns=meta['source_dimension']; nm=meta['moment_dimension']
# Check every source entry has denominators with roots only 0 and 1/16.
count=0
for v in A[nm:,nm:]:
    if v==0:continue
    den=s.Poly(s.denom(s.cancel(v)),z)
    for fac,mult in s.factor_list(den.as_expr(),z)[1]:
        assert s.degree(fac,z)==1
        assert s.solve(fac,z)[0] in (0,s.Rational(1,16))
    count+=1
assert A[nm:,:nm]==s.zeros(ns,nm)
meta['exact_source_entry_pole_checks']=count
meta['source_no_moment_feedback']=True
out={'metadata':meta,'variable':'z','matrix_format':'sparse_i_j_expression','nonzero_entries':[]}
for i in range(A.rows):
  for j in range(A.cols):
    if A[i,j]!=0:out['nonzero_entries'].append([i,j,str(s.cancel(A[i,j]))])
name=f'full-companion-M{args.M}-d{args.d}.json'
(ROOT/name).write_text(json.dumps(out,indent=2,default=int));print(json.dumps(meta,indent=2,default=int));print('written',name)
