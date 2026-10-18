"""Exact checks for the general prime-power reflection lattice theorem.

One-variable matrices are independently computed as C_w^{-1} C_a, using
the exact shifted Cauchy inverse; no Legendre projection routine is reused.
"""
from fractions import Fraction as F
from math import factorial, prod, comb
from pathlib import Path
import json
import numpy as np

def cauchy_inverse(d,w):
    products=[prod(range(i+w+1,i+w+d+1)) for i in range(d)]
    facts=[factorial(i)*factorial(d-i-1) for i in range(d)]
    return [[F((-1)**(i+j)*products[i]*products[j],
               (i+j+w+1)*facts[i]*facts[j])
             for j in range(d)] for i in range(d)]

def ratio(d,w,a):
    inv=cauchy_inverse(d,w)
    return [[sum(inv[i][k]*F(1,k+j+a+1) for k in range(d))
             for j in range(d)] for i in range(d)]

def mod_fraction(v,p):
    assert v.denominator%p
    return v.numerator*pow(v.denominator,-1,p)%p

def reduce_mat(a,p):
    return [[mod_fraction(v,p) for v in row] for row in a]

def det_mod(a,p):
    a=np.asarray(a,dtype=np.int64).copy()%p
    d=len(a); det=1
    for j in range(d):
        choices=np.flatnonzero(a[j:,j])
        if not len(choices): return 0
        i=j+int(choices[0])
        if i!=j: a[[i,j]]=a[[j,i]]; det=-det
        pivot=int(a[j,j]);det=det*pivot%p
        factors=a[j+1:,j]*pow(pivot,-1,p)%p
        a[j+1:,j+1:]=(a[j+1:,j+1:]-np.outer(factors,a[j,j+1:]))%p
        a[j+1:,j]=0
    return det%p

def vp(x,p):
    k=0
    while x and x%p==0: x//=p;k+=1
    assert x
    return k

def test_reflection(p,k,c,w):
    d=p**k-c;t=c-w
    equalities=0
    for a in range(w+1):
        r=reduce_mat(ratio(d,w,a),p)
        rs=reduce_mat(ratio(t,w,a),p) if t else []
        assert [row[:t] for row in r[:t]]==rs
        for i in range(t,d):
            for j in range(t):
                assert r[i][j]==0;equalities+=1
            for j in range(t,d):
                assert r[i][j]==int(i==j+a-w);equalities+=1
    valuations=[]
    for j in range(w):
        n=d+j
        for i in range(j+1):
            degree=d+i
            coeff=comb(n,degree)*comb(n+degree,degree)
            assert vp(coeff,p)==k
        valuations.append(vp(comb(2*n,n),p))
    return {"p":p,"k":k,"c":c,"w":w,"d":d,"t":t,
            "quotient_equalities":equalities,"high_diagonal_valuations":valuations,
            "all_checks_passed":True}

def test_digit_reflection(p,d,w):
    m,a=divmod(d,p)
    assert p*p>2*(d+w) and (p+1)//2<=a<=p-w
    t=m*p+(p-a-w)
    equalities=0
    for power in range(w+1):
        r=reduce_mat(ratio(d,w,power),p)
        rs=reduce_mat(ratio(t,w,power),p)
        assert [row[:t] for row in r[:t]]==rs
        for i in range(t,d):
            for j in range(t):
                assert r[i][j]==0;equalities+=1
            for j in range(t,d):
                assert r[i][j]==int(i==j+power-w);equalities+=1
    return {"p":p,"d":d,"w":w,"m":m,"a":a,"t":t,
            "quotient_equalities":equalities,"all_checks_passed":True}

def gram_mod(d,coeff,p):
    out=np.zeros((d*d,d*d),dtype=np.int64)
    for a,ca in enumerate(coeff):
        moment=np.array([[pow(i+j+a+1,-1,p) for j in range(d)] for i in range(d)],dtype=np.int64)
        out=(out+int(ca)*np.kron(moment,moment))%p
    return out

def actual_n12():
    p=37;c=18;w=8;t=10
    roots=[r for r in range(p) if r*r%p==3]
    assert roots==[15,22]
    rows=[]
    for root in roots:
        coeff=[14,3*root,-27,-6*root,39,6*root,-25,-3*root,12]
        value=det_mod(gram_mod(t,coeff,p),p)
        rows.append({"sqrt3_mod_p":root,"det_G10_mod_p":value})
    return {"normalizer":"q=(1,-2), S=S0+12D", "p":p,"c":c,"w":w,"t":t,
            "embeddings":rows,"all_unit":all(row['det_G10_mod_p'] for row in rows),
            "d_sequence":"37^k-18", "n_sequence":"(37^k-25)/12"}

def det_fraction(a):
    a=[row[:] for row in a]
    out=F(1);n=len(a)
    for j in range(n):
        i=next(i for i in range(j,n) if a[i][j])
        if i!=j: a[i],a[j]=a[j],a[i];out=-out
        pivot=a[j][j];out*=pivot
        for i in range(j+1,n):
            factor=a[i][j]/pivot
            for k in range(j+1,n): a[i][k]-=factor*a[j][k]
    return out

def actual_length_counterexample():
    d=4;w=2;p=7
    ks=[ratio(d,0,a) for a in range(w+1)]
    matrix=[[sum(ks[a][i][k]*ks[a][j][ell] for a in range(w+1))
             for k in range(d) for ell in range(d)]
            for i in range(d) for j in range(d)]
    value=det_fraction(matrix)
    expected=F(118210623874798881123153247,1275852843693507502080000)
    assert value==expected
    vdet=vp(value.numerator,p)-vp(value.denominator,p)
    ep=2*d*w+vdet
    small=sum(F(1,(a+1)**2) for a in range(w+1))
    small_ep=vp(small.numerator,p)-vp(small.denominator,p)
    assert ep==1 and small_ep==2
    return {"W":[1,1,1],"d":d,"w":w,"p":p,"t":1,
            "det_A4":str(value),"Eminus_A4":16,"Eplus_A4":ep,
            "det_A1":str(small),"Eplus_A1":small_ep}

if __name__=='__main__':
    result={"reflection_checks":[],"digit_reflection_checks":[],"actual_n12":actual_n12(),
            "length_transfer_counterexample":actual_length_counterexample()}
    for args in [(5,1,2,1),(7,1,3,2),(11,1,4,2),(11,1,5,3),(7,2,3,2)]:
        entry=test_reflection(*args)
        result['reflection_checks'].append(entry)
        print(json.dumps(entry),flush=True)
    for args in [(7,11,2),(11,17,3)]:
        entry=test_digit_reflection(*args)
        result['digit_reflection_checks'].append(entry)
        print(json.dumps(entry),flush=True)
    print(json.dumps(result['actual_n12']),flush=True)
    print(json.dumps(result['length_transfer_counterexample']),flush=True)
    Path(__file__).with_name('reflection_positive_checks.json').write_text(json.dumps(result,indent=2)+'\n')
