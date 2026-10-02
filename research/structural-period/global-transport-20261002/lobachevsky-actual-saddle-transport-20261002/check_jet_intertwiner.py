#!/usr/bin/env python3
import json,sympy as s
from saddle_frobenius import K,la,zero,ROOT,c

def decode(v):
    y=zero
    for a in v:y=y*la+c(s.Rational(a))
    return y
base=json.loads((ROOT/'saddle_jets_d2.json').read_text());cnt=0
for d in (8,9):
    other=json.loads((ROOT/f'saddle_jets_d{d}.json').read_text());n=2*d-4
    for jet in range(3):
        hh=[decode(v)for v in other['hhat_coefficients'][jet]]
        bb=[decode(v)for v in base['hhat_coefficients'][jet]]
        for j in range(min(base['H'],other['H']-n)):
            for a in range(3):
                y=sum((c(s.binomial(n,l))*hh[3*(j+l)+a]for l in range(n+1)),zero)
                assert y==bb[3*j+a],(d,jet,j,a)
                cnt+=1
print(json.dumps({'status':'passed','exact_jet_intertwining_checks':cnt,'d_pairs':[[8,2],[9,2]],'scope':'Checks all directly represented derivatives through available three exact jets.'},indent=2))
