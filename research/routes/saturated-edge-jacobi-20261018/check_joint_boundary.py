from __future__ import annotations
import json, math, sys
from pathlib import Path
import numpy as np

# All NumPy entries are reduced before matrix products.
# Largest possible dot product in this delivered test: 529 terms modulo 3121**2.
assert 529 * (3121**2 - 1)**2 < np.iinfo(np.int64).max

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / 'saturated-carry-20261018'))
from check_actual_local import rank_null

def conv(a,b,p):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): out[i+j]=(out[i+j]+x*y)%p
    return out

def rectangular_moments(d,e,weight,p):
    rows=[(i,j) for i in range(d) for j in range(d)]
    cols=[(k,l) for k in range(e) for l in range(e)]
    inv=[0]+[pow(i,-1,p) for i in range(1,d+e+len(weight))]
    return np.array([[sum(int(c)*inv[i+k+a+1]*inv[j+l+a+1] for a,c in enumerate(weight))%p
                      for k,l in cols] for i,j in rows],dtype=np.int64)

def null_checks(d,a,b,D,p):
    assert b<=a<=d and D[-1]%p
    assert p>2*d+a+b-1
    A=rectangular_moments(d,d+b,[1],p)
    B=rectangular_moments(d,d+b,D,p)
    stacked=np.concatenate((A,B),axis=0)
    rank,ker=rank_null(stacked,p)
    nullity=(d+b)**2-rank
    assert nullity<=2*a*b
    if a==b: assert nullity==2*a*a
    for v in ker:
        assert not np.any(stacked@v%p)
    return {'d':d,'a':a,'b':b,'D':D,'p':p,'nullity':nullity,
            'bound':2*a*b,'equal_degree_equality':nullity==2*a*a if a==b else None}

def run():
    cases=[]
    for d,a,b,D,p in [
        (3,1,1,[2,1],101),
        (5,2,2,[1,-1,1],101),
        (5,3,3,[1,2,-2,1],101),
        (6,3,2,[1,2,-2,1],101),
        (7,4,2,[1,0,-1,0,1],101),
        (7,4,4,[1,0,-1,0,1],101),
        (19,4,4,[1,0,-1,0,1],3121),
    ]:
        cases.append(null_checks(d,a,b,D,p))

    # The original N=12 regularizer; reconstruct both full Gram maps.
    d=19;p=3121;r=2421
    D=[1,0,-1,0,1]
    S=[5,3*r,-4,-3*r,3]
    W=conv(D,S,p)
    GS=rectangular_moments(d,d,S,p)
    GW=rectangular_moments(d,d,W,p)
    rw,kw=rank_null(GW,p)
    rs,_=rank_null(GS,p)
    rjoint,_=rank_null(np.concatenate((GS,GW),axis=0),p)
    assert rw==d*d-1 and rs==d*d and rjoint==d*d
    assert all(np.any(GS@v%p) for v in kw)

    out={'general_residue_field_checks':cases,
         'actual_n12':{'n':1,'d':d,'p':p,'sqrt3_mod_p':r,
                      'rank_G_W':rw,'rank_G_S':rs,'rank_stacked':rjoint,
                      'common_kernel_dimension':d*d-rjoint},
         'all_assertions_passed':True,
         'scope':'Exact modular checks of derived all-order identities; no distribution or conjecture claim.'}
    (ROOT/'joint_boundary_checks.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(out,ensure_ascii=False,indent=2))

if __name__=='__main__':run()
