"""Small exact structural regression, not an asymptotic or numerical search."""
import json
from pathlib import Path
import sympy as s
out=[]
for n in (1,2,3):
  for e in (0,1):
    ix=[(i,j) for i in range(n+1) for j in range(n+1) if (i+j)%2==e]
    pos={x:k for k,x in enumerate(ix)}
    E=s.Matrix([[(-1)**(i+k)*int(i+k==j+l) for k,l in ix] for i,j in ix])
    diffs=[d for d in range(-n,n+1) if d%2==e]
    b=[(d,0) if d>=0 else (0,-d) for d in diffs]
    q=[(i,j) for i in range(n) for j in range(n) if (i+j)%2==e]
    T=s.zeros(len(ix),len(ix))
    for k,z in enumerate(b): T[pos[z],k]=1
    for k,(i,j) in enumerate(q,len(b)):
      T[pos[(i,j)],k]=1
      T[pos[(i+1,j+1)],k]=1
    ET=T.T*E*T
    assert abs(T.det())==1
    assert E.rank()==len(b)
    assert len(q)==len(ix)-len(b)
    assert ET[len(b):,:]==s.zeros(len(q),len(ix))
    assert ET[:,len(b):]==s.zeros(len(ix),len(q))
    J=s.Matrix([[int(d==-f) for f in diffs] for d in diffs])
    assert ET[:len(b),:len(b)]==(-1)**e*J
    out.append(dict(n=n,parity=e,N=len(ix),period_rank=len(b),internal=len(q),basis_det=int(T.det()),status='PASS'))
for a,b in ((3,1),(1,3),(2,2)):
  ix=[(i,j) for i in range(a+1) for j in range(b+1)]
  E=s.Matrix([[int(i+k==j+l) for k,l in ix] for i,j in ix])
  m=min(a,b)
  U=s.Matrix([[int(i-j==d) for d in range(-m,m+1)] for i,j in ix])
  J=s.Matrix([[int(d==-f) for f in range(-m,m+1)] for d in range(-m,m+1)])
  assert E==U*J*U.T and E.rank()==2*m+1
  out.append(dict(a=a,b=b,period_rank=int(E.rank()),status='PASS'))
p=Path(__file__).with_name('parity_structure_checks.json')
p.write_text(json.dumps({'purpose':'Exact structural regression only; all-order claims are proved in notes.','checks':out},indent=2)+'\n')
print(json.dumps({'checks':len(out),'passed':len(out),'output':str(p)}))
