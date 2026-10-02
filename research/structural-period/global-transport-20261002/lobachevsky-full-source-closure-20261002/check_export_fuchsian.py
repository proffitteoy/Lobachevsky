#!/usr/bin/env python3
"""Exact finite-pole and infinity checks on the exported full matrix."""
from pathlib import Path
import json,sympy as s
ROOT=Path(__file__).resolve().parent
z=s.Symbol('z')
p=ROOT/'full-companion-M3-d2.json'; data=json.loads(p.read_text())
Ainf=s.Matrix([[2135104,26151808,17177664],[8588832,105201088,69095968],[34547984,423164640,277941008]])
det=s.expand((s.eye(3)-z*Ainf).det()); allowed=s.Poly(z*(1-16*z)*det,z)
checks=0
for i,j,value in data['nonzero_entries']:
    num,den=s.fraction(s.sympify(value,locals={'z':z}));np=s.Poly(num,z);dp=s.Poly(den,z)
    assert s.rem(allowed,dp).is_zero
    assert s.gcd(dp,dp.diff()).degree()==0
    assert np.degree()<dp.degree()
    checks+=3
out={'status':'passed','dimension':data['metadata']['total_dimension'],
'nonzero_entries':len(data['nonzero_entries']),'exact_assertions':checks,
'finite_poles':'only 0, 1/16, and the three audited saddles; each entry has simple poles',
'infinity':'every entry is O(1/z), so infinity is regular singular in this same gauge'}
(ROOT/'export-fuchsian-checks.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
