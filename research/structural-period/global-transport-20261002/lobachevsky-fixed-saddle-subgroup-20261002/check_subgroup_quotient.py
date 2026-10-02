#!/usr/bin/env python3
"""Exact algebraic checks only; no connection constants are fitted or evaluated."""
import json, hashlib
from pathlib import Path
import sympy as S
H=Path(__file__).resolve().parent
x=S.symbols('a01 a02 a10 a12 a20 a21')
A=S.Matrix([[0,x[0],x[1]],[x[2],0,x[3]],[x[4],x[5],0]])
I=S.eye(3); Z=S.zeros(3); E6=S.eye(6)
Tstar=I.row_join(-2*I).col_join(Z.row_join(-I))
n=S.symbols('n',integer=True)
checks=[]
def check(name,mat):
    assert all(S.expand(v)==0 for v in mat),name
    checks.append(name)
check('Tstar involution',Tstar*Tstar-E6)
for j in range(3):
    er=I[j,:]; N=A[:,j]*er
    Sh=I+n*N
    check(f'shear {j} nilpotent',N*N)
    check(f'shear {j} inverse',Sh*(I-n*N)-I)
    T=(I+N).row_join(Z).col_join(Z.row_join(I))
    Ti=(I-N).row_join(Z).col_join(Z.row_join(I))
    expected=I.row_join(-2*N).col_join(Z.row_join(I))
    check(f'commutator {j}',Tstar*T*Tstar*Ti-expected)
    check(f'saddle {j} preserves c',T[3:,:]-Z.row_join(I))
    check(f'commutator {j} identity on c=0',expected[:,:3]-I.col_join(Z))
check('Tstar identity on c=0',Tstar[:,:3]-I.col_join(Z))
report={'status':'PASS','scope':'Universal quotient algebra only; analytic dependencies not checked here',
 'groups':len(checks),'checks':checks,
 'manuscript_sha256':hashlib.sha256((H/'FIXED_SADDLE_SUBGROUP_BOUNDARY.md').read_bytes()).hexdigest()}
(H/'exact-check-results.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
