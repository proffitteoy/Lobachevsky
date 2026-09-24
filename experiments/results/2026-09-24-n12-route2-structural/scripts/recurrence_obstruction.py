"""Exact finite exclusion of a specified polynomial-coefficient recurrence template.
This does NOT disprove P-recursiveness or recurrences starting after the tested range.
"""
from pathlib import Path
from fractions import Fraction as F
import json,sys
sys.set_int_max_str_digits(1000000)
ROOT=Path(__file__).resolve().parent.parent
P=1000000007

def modq(q):
    q=F(q);d=q.denominator%P
    if not d:raise ValueError('denominator not invertible; use another prime')
    return (q.numerator%P)*pow(d,-1,P)%P

def rank(A,p):
    A=[r[:] for r in A];i=0;piv=[]
    for j in range(len(A[0])):
        k=next((k for k in range(i,len(A)) if A[k][j]%p),None)
        if k is None:continue
        A[i],A[k]=A[k],A[i];s=pow(A[i][j],-1,p);A[i]=[(s*x)%p for x in A[i]]
        for k in range(i+1,len(A)):
            s=A[k][j]
            if s:A[k]=[(x-s*y)%p for x,y in zip(A[k],A[i])]
        piv.append(j);i+=1
        if i==len(A):break
    return i,piv

rows=[json.loads(x) for x in (ROOT/'results/target_exact.jsonl').read_text().splitlines()]
summary=[]
for name,get in [('innovation_variance',lambda r:r['innovation_variance']),('G11',lambda r:r['G'][0][0])]:
    s={r['d']:modq(get(r)) for r in rows};r=4;k=4
    for start in [2,8]:
        ns=list(range(start,rows[-1]['d']-r+1))
        A=[[pow(n,t,P)*s[n+j]%P for j in range(r+1) for t in range(k+1)] for n in ns]
        rk,piv=rank(A,P)
        summary.append({'sequence':name,'prime':P,'start':start,'last_equation_index':ns[-1],
          'order_at_most':r,'polynomial_degree_at_most':k,'unknowns':(r+1)*(k+1),'matrix_rows':len(A),
          'rank_mod_prime':rk,'full_column_rank':rk==(r+1)*(k+1),
          'meaning':'No nonzero rational-coefficient recurrence in this template can hold on the entire indicated finite window. No claim about larger orders/degrees or recurrences beginning later.'})
assert all(x['full_column_rank'] for x in summary)
(ROOT/'results'/'recurrence_template_exclusion.json').write_text(json.dumps(summary,indent=2))
print(json.dumps(summary,indent=2))
