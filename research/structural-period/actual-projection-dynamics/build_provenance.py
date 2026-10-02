#!/usr/bin/env python3
from pathlib import Path
import hashlib,json,sys
P=Path(__file__).resolve().parent
source=json.loads((P/'SOURCE_MANIFEST.json').read_text())
for row in source:
 data=(P/row['local_path']).read_bytes()
 assert hashlib.sha256(data).hexdigest()==row['sha256']
 assert hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()==row['git_blob_sha']
required=['ACTUAL_RODRIGUES_UNIT_RETURN_AND_RECURRENCE_ZH.md','INDEPENDENT_REVIEW_ZH.md',
          'check_actual_recurrence.py','exact-checks.json','check_independent_actual_recurrence.py','independent-exact-checks.json']
for f in required:assert (P/f).is_file(),f
mainhash=hashlib.sha256((P/required[0]).read_bytes()).hexdigest()
assert mainhash in (P/'INDEPENDENT_REVIEW_ZH.md').read_text(),'Review must bind final manuscript hash'
files=[]
for p in sorted(P.rglob('*')):
 if not p.is_file() or '__pycache__' in p.parts or p.name in ('PROVENANCE.json','SHA256SUMS'):continue
 data=p.read_bytes();files.append({'path':str(p.relative_to(P)),'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()})
out={'date_utc':'2026-10-02','baseline_repository':'proffitteoy/Lobachevsky','baseline_commit':'94fed8a6b46f5a982b58cf709dfa53c2b9529525',
     'status':'Independent mathematical review passed; exact QA passed; original conjecture unresolved',
     'scope':{'recurrence':'Original full Rodrigues sums, fixed arbitrary integer q, even M, n>=1; explicit fixed-dimensional rational transfer along n=3m,L=m',
              'unit_return':'Conditional on Xi_id(q)=0 at M=12 only, D=8^m, epsilon=2+sqrt(3), fixed eta<Q/320, integral basis (1,sqrt(3)), specified unit rule and coordinate rounding',
              'excluded_claims':['Existence of a nonzero period relation','Winning original-target norm inequality','Exclusion of other subsequences or projections','Asymptotic conclusions from finite numerical tests']},
     'sources':source,'files':files,
     'reproduction':['python check_actual_recurrence.py','python check_independent_actual_recurrence.py','python build_provenance.py'],
     'remote_writes':False,'python':sys.version.split()[0]}
(P/'PROVENANCE.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
paths=[p for p in P.rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.name!='SHA256SUMS']
(P/'SHA256SUMS').write_text(''.join(f'{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(P)}\n' for p in sorted(paths)))
print(json.dumps({'sources_verified':len(source),'files':len(files),'manuscript_sha256':mainhash,'status':'pass'},indent=2))
