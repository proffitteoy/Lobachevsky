"""Three fixed exact checks, not a prime/rank sweep."""
import json
from pathlib import Path
import sympy as s
X,Y,v,t=s.symbols('X Y v t')
alpha=s.Rational(1,6)
R=1+X*Y

def P(M,j):
    a=s.Poly(s.legendre(2*j,v),v)
    ang=sum(c*v**e[0]*(1-t)**(2*j-e[0]) for e,c in a.terms())
    q=s.expand(ang*s.jacobi(M-2*j,4*j+1,alpha-1,2*t-1))
    return s.expand(q.subs({v:X-Y,t:X*Y}))

def B(f):
    z=0
    for (a,b),c in s.Poly(f,X,Y).terms():
        d=min(a,b)
        z+=c*(-1)**d*X**(a-d)*Y**(b-d)
    return s.expand(z)

def delta(f):return s.expand(X*s.diff(f,X)-Y*s.diff(f,Y))
def quotient(f):
    q,r=s.div(s.Poly(f,X,Y),s.Poly(R,X,Y))
    assert r.is_zero
    return q.as_expr()

def matrix(fs):
    ps=[s.Poly(f,X,Y) for f in fs]
    mons=sorted(set().union(*(set(p.monoms()) for p in ps)))
    return [[p.coeff_monomial(m) for p in ps] for m in mons]

def modq(a,p):
    a=s.Rational(a)
    return int(a.p%p)*pow(int(a.q%p),-1,p)%p

def rankp(rows,p):
    rows=[[modq(a,p) for a in r] for r in rows]
    if not rows:return 0
    row=0
    for c in range(len(rows[0])):
        pivot=next((i for i in range(row,len(rows)) if rows[i][c]),None)
        if pivot is None:continue
        rows[row],rows[pivot]=rows[pivot],rows[row]
        d=pow(rows[row][c],-1,p)
        rows[row]=[(a*d)%p for a in rows[row]]
        for i in range(len(rows)):
            if i!=row:
                d=rows[i][c]
                rows[i]=[(a-d*b)%p for a,b in zip(rows[i],rows[row])]
        row+=1
    return row

def vanishes_mod(f,p):return all(modq(c,p)==0 for c in s.Poly(f,X,Y).coeffs())
def degrees_mod(f,p):
    mons=[m for m,c in s.Poly(f,X,Y).terms() if modq(c,p)]
    return [-1,-1] if not mons else [max(m[i] for m in mons) for i in range(2)]

report={}
gs=[B(P(2,j))-P(2,j) for j in range(2)]
assert s.expand(gs[1]-R*(X*Y+3)/2)==0
assert all(delta(g)==0 for g in gs)
report['k1']={'correction_rank_Q':s.Matrix(matrix(gs)).rank(),'delta_correction_rank_Q':0,'g1':'(1+XY)(XY+3)/2'}

M=4;p=43
qs=[quotient(B(P(M,j))-P(M,j)) for j in range(3)]
anti=[delta(q) for q in qs[1:]]
assert vanishes_mod(anti[0],p)
assert rankp(matrix(anti),p)==1
report['k2_p43']={'anti_quotient_rank_Q':s.Matrix(matrix(anti)).rank(),'anti_quotient_rank_mod_p':rankp(matrix(anti),p),'first_anti_quotient_zero_mod_p':True}

M=6;r=2;p=61;n=10;D=3;L=2
ps=[P(M,j) for j in range(4)]
qs=[quotient(B(f)-f) for f in ps]
anti=[delta(q) for q in qs[1:]]
assert rankp(matrix(anti),p)==3
for j in range(L):
    m=M-2*j;mp=D-2*j
    c=s.Rational(s.binomial(n,m),s.binomial(n,mp))
    ref=P(D,j)
    assert vanishes_mod(ps[j]-c*ref,p)
    assert vanishes_mod(delta(ps[j])-c*delta(ref),p)
    assert B(delta(ps[j]))==delta(B(ps[j]))
    assert delta(B(ps[j])-ps[j])==s.expand(R*delta(qs[j]))
    assert max(degrees_mod(delta(qs[j]),p))<=M-r-2
report['k3_r2_p61']={'anti_quotient_rank_Q':s.Matrix(matrix(anti)).rank(),'anti_quotient_rank_mod_p':rankp(matrix(anti),p),'low_anti_j':[1],'low_anti_per_variable_degrees':degrees_mod(delta(qs[1]),p),'bound':M-r-2,'reflection_and_boundary_commutation':True}
path=Path(__file__).with_name('TANGENTIAL_NATIVE_FIXED_CHECKS.json')
path.write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n')
print(json.dumps(report,indent=2,ensure_ascii=False))
