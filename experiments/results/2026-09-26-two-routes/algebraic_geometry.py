"""Exact ramification data for the full normalization generating function.

A(z)=CT_u 1/(1-z*(1+u)^4*(2+u)^3/u^3).
The associated seven-sheet root cover has monodromy S_7; the trace of
three small-root residues has degree 35 and genus 6 (proof in the report).
This is NOT a quadratic generating function or a computed CDT capacity.
"""
from itertools import combinations
from math import factorial
from pathlib import Path
import json
import sympy as sp

def cycle_lengths(p):
    seen=set();ans=[]
    for a in range(len(p)):
        if a in seen:continue
        x=a;k=0
        while x not in seen:
            seen.add(x);k+=1;x=p[x]
        ans.append(k)
    return sorted(ans)

def subset_permutation(p,size=3):
    subsets=list(combinations(range(len(p)),size));idx={s:i for i,s in enumerate(subsets)}
    return [idx[tuple(sorted(p[i] for i in s))] for s in subsets]

def data():
    u=sp.symbols('u');P=(1+u)**4*(2+u)**3;z=u**3/P
    derivative=sp.factor(sp.diff(z,u))
    expected=-2*u**2*(u-1)*(2*u+3)/((u+1)**5*(u+2)**4)
    assert sp.cancel(derivative-expected)==0
    assert z.subs(u,1)==sp.Rational(1,432)
    assert z.subs(u,-sp.Rational(3,2))==-432
    p0=[1,2,0,4,5,6,3]
    pt=[3,1,2,0,4,5,6]  # the positive critical point exchanges one small/large root
    lengths0=cycle_lengths(subset_permutation(p0))
    lengthst=cycle_lengths(subset_permutation(pt))
    assert lengths0==[1,4,6,12,12]
    assert lengthst==[1]*15+[2]*10
    subset={0,1,2}
    after={pt[j] for j in subset};assert after=={1,2,3}
    moving=after.copy();steps=0
    while True:
        moving={p0[j] for j in moving};steps+=1
        if moving==after:break
        assert steps<=12
    assert steps==12
    degree=35;total_defect=2*(degree-len(lengths0))+2*(degree-len(lengthst))
    assert total_defect==80
    genus=(2-2*degree+total_defect)//2
    assert genus==6
    # Independent explicit group enumeration: a 3x4 cycle and a connecting
    # transposition generate S7. The proof uses prime degree + a transposition
    # and does not assume this specific labelling for the full branch group.
    identity=tuple(range(7));seen={identity};todo=[identity]
    while todo:
        p=todo.pop()
        for g in [p0,pt]:
            new=tuple(p[g[i]] for i in range(7))
            if new not in seen:seen.add(new);todo.append(new)
    assert len(seen)==factorial(7)
    return {'status':'passed','rational_map':str(z),'derivative':str(derivative),
      'critical_values':['1/432','-432'],'root_cover_degree':7,'root_monodromy':'S7',
      'explicit_generated_group_order':len(seen),'normalization_GF_degree':35,
      'normalization_GF_genus':genus,'subset_cycles_at_zero_and_infinity':lengths0,
      'subset_cycles_at_each_simple_critical_value':lengthst,
      'branch_after_one_positive_critical_loop_ramification_at_zero':steps,
      'note':'The old double-Blaschke covering is insufficient. No holonomy capacity is claimed.'}

if __name__=='__main__':
    result=data();out=Path(__file__).resolve().parent/'results';out.mkdir(exist_ok=True)
    (out/'algebraic_geometry.json').write_text(json.dumps(result,indent=2))
    print(json.dumps(result,indent=2))
