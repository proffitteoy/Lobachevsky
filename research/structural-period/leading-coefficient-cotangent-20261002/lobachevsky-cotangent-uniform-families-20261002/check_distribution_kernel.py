#!/usr/bin/env python3
"""Independent exact cotangent/kernel comparisons; no earlier checker imports."""
from pathlib import Path
import json, math
import sympy as s
X=s.symbols('X')
results=[]
for N in [9,15,16,18,21,25,30,45]:
    d=(N-1)//2
    def coord(a):
        a%=N
        if a==0 or 2*a==N:return None,0
        if 2*a>N:return N-a-1,-1
        return a-1,1
    R=s.eye(d)
    for p in s.factorint(N):
        P=s.zeros(d)
        for a in range(1,d+1):
            col,sign=coord(p*a)
            if sign:P[a-1,col]=sign
        R=R*(s.eye(d)-P/p).inv()
    U=[a for a in range(1,d+1) if math.gcd(a,N)==1]
    K=R.extract([a-1 for a in U],range(d))
    phi=s.cyclotomic_poly(N,X)
    degree=s.degree(phi,X)
    columns=[]
    for a in range(1,d+1):
        # i*cot(pi*a/N)=(1+X^a)/(1-X^a), evaluated at zeta_N.
        val=s.Poly(s.rem((1+X**a)*s.invert(1-X**a,phi,X),phi,X),X)
        columns.append([val.nth(j) for j in range(degree)])
    A=s.Matrix.hstack(*[s.Matrix(c) for c in columns])
    rank=A.rank()
    assert rank==len(U)
    assert K.rank()==rank
    assert A.col_join(K).rank()==rank
    results.append({'N':N,'odd_dimension':d,'primitive_dimension':len(U),'kernel_dimension':d-rank,'row_spaces_equal':True})
out={'checks_passed':len(results)*3,'cases':results,'verdict':'Exact row-space/kernel identities passed; the all-N statement is proved analytically in the companion theorem.'}
Path(__file__).with_name('distribution-kernel-check-results.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
