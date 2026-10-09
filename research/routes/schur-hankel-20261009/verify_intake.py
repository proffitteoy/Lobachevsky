"""Read-only hash, symbolic partial-fraction and normalization checks for this intake.
Run with py -3.12 -B verify_intake.py in a restored external copy.
"""
from pathlib import Path
import hashlib,json
import explore as e
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
receipt=json.loads((HERE/'INTAKE_REPLAY.json').read_text(encoding='utf-8'))
for a in receipt['all_archive_members_covered']:
    b=(ROOT/a['project_path']).read_bytes()
    assert len(b)==a['bytes'] and hashlib.sha256(b).hexdigest()==a['sha256'],a['project_path']
s=e.s;x=s.Symbol('x');count=0
for d in range(2,6):
    for B in range(5):
        A=d+B-1;V=e.Vmatrix(A,B,d)
        for i in range(d):
            lhs=sum(V[j,i]/(x+j) for j in range(A+1))
            rhs=s.factorial(A)/s.factorial(B)*s.rf(x-B,B)/s.rf(x,A+1)*s.ff(x,i)/s.factorial(i)
            assert s.cancel(lhs-rhs)==0
            count+=1
row=e.evaluate(10,(1,-2),3,1)
assert row['detC']=='66420'
den=int(row['den_norm'])
for p in s.primerange(2,10*row['A']+1):
    while den%p==0:den//=p
assert den==1681
print(json.dumps({'original_hashes':len(receipt['all_archive_members_covered']),'symbolic_partial_fraction_identities':count,'detC':row['detC'],'denominator_norm_above_cutoff':str(den)},ensure_ascii=False))
