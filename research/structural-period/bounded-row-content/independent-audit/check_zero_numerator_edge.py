#!/usr/bin/env python3
"""Exercise the zero-numerator branch of the ideal arithmetic.
The synthetic zero element tests this algebraic convention; it is not claimed to
come from a nonzero original direction q, nor to prove an all-order theorem.
"""
from pathlib import Path
import hashlib,json
p=Path(__file__).with_name('replay_check_bounded_content.py')
s=p.read_text()
assert hashlib.sha256(p.read_bytes()).hexdigest()=='eeb93f52f3d829b374933222503dab891b9897b6c2ea40ccaa762f8f791a6843'
ns={}
exec(compile(s.split("counts=")[0],str(p),'exec'),ns)
Field=ns['Field'];sp=ns['sp'];F=ns['F'];hnf=ns['hnf']
rows=[]
for M in range(4,25,2):
    K=Field(M)
    for A in (1,7,129):
        B=K.zero; C=K.ideal(K.scale(K.one,A),B)
        inverse_denominator=K.ideal(K.one,B)
        numerator=sp.zeros(K.r,K.r)
        G=hnf(sp.Matrix.hstack(A*sp.eye(K.r),numerator))
        assert inverse_denominator==sp.eye(K.r)
        assert G==A*sp.eye(K.r)==C
        assert C.det()==A**K.r
        rows.append({'M':M,'A':A,'rank':K.r})
out={'status':'pass','zero_numerator_ideal_edge_cases':len(rows),
     'scope':'Synthetic zero algebraic elements exercise the zero-numerator convention; no nonzero-q original example is asserted.',
     'cases':rows}
Path(__file__).with_name('zero-numerator-edge-checks.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k!='cases'},indent=2))
