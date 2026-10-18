from fractions import Fraction as F
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parent

def rank_q(a):
    a=[[F(x) for x in row] for row in a]
    r=0
    for c in range(len(a[0])):
        pivot=next((j for j in range(r,len(a)) if a[j][c]),None)
        if pivot is None:continue
        a[r],a[pivot]=a[pivot],a[r]
        v=a[r][c];a[r]=[x/v for x in a[r]]
        for j in range(len(a)):
            if j!=r and a[j][c]:
                v=a[j][c];a[j]=[x-v*y for x,y in zip(a[j],a[r])]
        r+=1
    return r

def eta_coefficient(i,j,h):
    if i==j:return F(0)
    return F((-1)**j-(-1)**i,h*(i-j))

def eta_matrix(n,h):
    basis=[(0,0)]+[(j,0) for j in range(1,n+1)]+[(0,j) for j in range(1,n+1)]
    return [[eta_coefficient(a+c,b+d,h) for c,d in basis] for a,b in basis]

def ell(M,q):return sum((M-2*a)*c for a,c in q.items())

def distribution_vector(M,p):
    assert M%p==0 and M%2==0 and p%2==1
    out={}
    def add(a,c):
        a%=M
        if a==0 or 2*a==M:return
        if 2*a>M:a=M-a;c=-c
        out[a]=out.get(a,0)+c
    for k in range(p):add(1+k*(M//p),p)
    add(p,-1)
    return {a:c for a,c in sorted(out.items()) if c}

def qmul(x,y):return (x[0]*y[0]+3*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def padd(a,b):
    c=[(0,0)]*max(len(a),len(b))
    for i in range(len(c)):
        x=a[i] if i<len(a) else (0,0);y=b[i] if i<len(b) else (0,0)
        c[i]=(x[0]+y[0],x[1]+y[1])
    return c
def scale(a,c):return [(c*x,c*y) for x,y in a]
def pmul(a,b):
    c=[(0,0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            z=qmul(x,y);c[i+j]=(c[i+j][0]+z[0],c[i+j][1]+z[1])
    return c

def run():
    ranks=[]
    for n in (1,2,5,6):
        C=eta_matrix(n,6);r=rank_q(C)
        assert r==2*n
        ranks.append({'n':n,'rank':r,'radical':len(C)-r,'maximum_isotropic_dimension':n+1})
    dv=[]
    for M,p in ((12,3),(18,3),(20,5),(30,3),(6,3),(10,5)):
        v=distribution_vector(M,p)
        target=(p-1)*(M-2*p)
        assert ell(M,v)==target
        if M>2*p:assert v.get(p,0) in (-1,p-1,-p-1)
        else:assert v=={} and target==0
        dv.append({'M':M,'p':p,'vector':v,'ell':target})
    D1=[(1,0),(0,-1),(1,0)]
    D3=[(1,0),(0,0),(1,0)]
    D5=[(1,0),(0,1),(1,0)]
    den=pmul(pmul(D1,D3),D5)
    assert den==[(1,0),(0,0),(0,0),(0,0),(0,0),(0,0),(1,0)]
    qchecks=[]
    for q1,q5 in ((1,0),(0,1),(1,-2)):
        A=-3*(3*q1+q5);B=4*(5*q1+q5);C=3*(q5-5*q1)
        assert 10*A+6*B+2*C==0
        assert (A-6*q1,B,C-6*q5)==(-(5*q1+q5)*3,(5*q1+q5)*4,-(5*q1+q5)*3)
        num=padd(padd(scale(pmul(D3,D5),A),scale(pmul(D1,D5),2*B)),scale(pmul(D1,D3),C))
        target=[(8*(2*q1+q5),0),(0,6*(q1-q5)),(-8*(11*q1+q5),0),(0,6*(q1-q5)),(8*(2*q1+q5),0)]
        assert num==target
        qchecks.append({'q':[q1,q5],'lift':[A,B,C],'numerator_Q_sqrt3':num,'ell':0})
    out={'eta_form':ranks,'distribution_vectors':dv,'n12_kernel_identity':qchecks,
         'all_assertions_passed':True,'scope':'Exact rational and quadratic-ring identities; analytic period identities proved in accompanying text.'}
    (ROOT/'half_boundary_checks.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(out,ensure_ascii=False,indent=2))

if __name__=='__main__':run()
