from fractions import Fraction
from random import Random
from pathlib import Path
import json
import numpy as np
from check_actual_local import rank_null

ROOT=Path(__file__).resolve().parent

def rk(a,p):return rank_null(a,p)[0]

def test_criterion():
    rng=Random(20261018)
    count=0
    for p in (5,7,11):
        for s in range(1,5):
            for t in range(1,s+2):
                for _ in range(8):
                    F=np.array([[rng.randrange(p) for j in range(s)] for i in range(t)],dtype=np.int64)
                    V=np.array([[rng.randrange(p) for j in range(t)] for i in range(s)],dtype=np.int64)
                    E=np.array([[rng.randrange(p) for j in range(s)] for i in range(s)],dtype=np.int64)
                    H=np.block([[np.zeros((t,t),dtype=np.int64),F],[V,E]])
                    lhs=rk(H,p)==s+t
                    rhs=False
                    if t<=s and rk(F,p)==t and rk(V,p)==t:
                        K=rank_null(F,p)[1]
                        L=rank_null(V.T,p)[1]
                        if t==s:rhs=True
                        else:
                            Q=np.array(L,dtype=np.int64)@E@np.array(K,dtype=np.int64).T%p
                            rhs=rk(Q,p)==s-t
                    assert lhs==rhs
                    count+=1
    return count

def valuation(q,p):
    q=Fraction(q);a,b=q.numerator,q.denominator;v=0
    while a%p==0:a//=p;v+=1
    while b%p==0:b//=p;v-=1
    return v

def test_counterexample():
    rows=[]
    for p in (3,5,7):
        for h in (1,2,5):
            u=p**h
            for label,second in [('cancellation',u),('survival',1)]:
                diag=[Fraction(u-1,u),Fraction(second)]
                vs=[valuation(x,p) for x in diag]
                a=sum(max(-v,0) for v in vs)
                b=sum(max(v,0) for v in vs)
                det=diag[0]*diag[1]
                H=max(0,-valuation(det,p))
                assert H==max(a-b,0)
                assert a==h
                assert b==(h if label=='cancellation' else 0)
                assert all(x>0 for x in diag)
                rows.append({'p':p,'h':h,'case':label,'pole_mass':a,'zero_mass':b,'scalar_denominator_exponent':H})
    return rows

if __name__=='__main__':
    out={'seed':20261018,'finite_field_criterion_checks':test_criterion(),'exact_counterexamples':test_counterexample(),'all_assertions_passed':True}
    (ROOT/'local_criterion_checks.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({'criterion_checks':out['finite_field_criterion_checks'],'counterexamples':len(out['exact_counterexamples']),'all_assertions_passed':True},indent=2))
