#!/usr/bin/env python3
"""Exact finite regressions for the general alias-indicator proof (no periods evaluated)."""
from pathlib import Path
import json
import sympy as s
z=s.Symbol('z');fourier=0;blind=0;examples=[]
for M in (7,11,17,29):
 phi=s.Poly(s.cyclotomic_poly(M,z),z)
 for a in range(1,(M+1)//2):
  for n in range(1,(M+1)//2):
   counts=[0]*M
   for r in range(M):
    for j,c in ((a+n,1),(a-n,-1),(-a+n,-1),(-a-n,1)):counts[(j*r)%M]+=c
   poly=s.Poly(sum(c*z**i for i,c in enumerate(counts)),z)
   expected=-2*M*(int(n==a)-int((n+a)%M==0))
   assert s.rem(poly-s.Poly(expected,z),phi).is_zero
   fourier+=1
 for N in range(1,(M-2)//2):
  if M<=2*N+2:continue
  r=(M-1)//2
  for a in range(N+1,r+1):
   for n in range(1,N+1):
    assert n%M != a%M and n%M !=(-a)%M;blind+=1
  examples.append({'M':M,'N':N,'rational_blind_subspace_dimension':r-N,'explicit_blind_direction':N+1,'single_angle_is_strictly_between_0_and_pi_over_2':0<2*(N+1)<M})
out={'status':'PASS','cyclotomic_exact_sine_orthogonality_cases':fourier,'high_frequency_alias_zero_checks':blind,'examples':examples,'scope':'Exact finite regressions; no Fourier cutoff or coefficient, period value, integer word, or arithmetic budget has been computed. General theorem follows from the written alias proof.'}
Path(__file__).with_name('exact-check-results.json').write_text(json.dumps(out,indent=2));print(json.dumps({k:v for k,v in out.items()if k!='examples'},indent=2))
