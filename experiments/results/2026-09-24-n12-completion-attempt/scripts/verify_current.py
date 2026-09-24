"""Independent exact validation of this turn's targets and finite-height certificate.
Uses a coefficient recurrence for the original two series, instead of factorial/binomial denominators.
All numerical assertions use Fraction; floating point is display-only.
"""
from fractions import Fraction as F
from pathlib import Path
import json,math,sys,random
ROOT=Path(__file__).resolve().parent.parent
sys.set_int_max_str_digits(0)
if not __debug__:raise RuntimeError('Do not run with -O')

def mul(x,y):return (x[0]*y[0]+3*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def add(x,y):return (x[0]+y[0],x[1]+y[1])
def scale(x,c):return (x[0]*c,x[1]*c)
def eval_pair(x,L,U):return (x[0]+x[1]*L,x[0]+x[1]*U) if x[1]>=0 else (x[0]+x[1]*U,x[0]+x[1]*L)
def sign_interval(c,I):return (c*I[0],c*I[1]) if c>=0 else (c*I[1],c*I[0])

def independent_targets():
    den=10**512;r=math.isqrt(3*den*den);assert r*r<3*den*den<(r+1)**2
    L,U=F(r,den),F(r+1,den);out=[]
    for X,A,B in [((288,-168),(7,3),(2,1)),((14310,-8262),(81,51),(27,16))]:
        xl,xu=eval_pair(X,L,U);assert -3<xl<xu<0
        assert eval_pair((A[0]-3*B[0],A[1]-3*B[1]),L,U)[0]>0
        assert eval_pair(B,L,U)[0]>0
        c=F(1,12);xp=(F(1),F(0));s=(F(0),F(0));end={}
        for k in range(1,82):
            xp=mul(xp,X);w=(A[0]*k-B[0],A[1]*k-B[1]);s=add(s,scale(mul(xp,w),c))
            if k in (80,81):end[k]=eval_pair(s,L,U)
            c*=F(k**3,6*(2*k+1)*(3*k+1)*(3*k+2))
        I=(end[81][0],end[80][1]);assert I[0]<I[1]<0;out.append(I)
    return out

def main():
    Ss=independent_targets();fc=json.loads((ROOT/'results'/'finite_relation_certificate.json').read_text())
    assert [[str(x) for x in I] for I in Ss]==fc['S_intervals']
    ratios=[x/y for x in Ss[0] for y in Ss[1]];lo,hi=min(ratios),max(ratios)
    assert [str(lo),str(hi)]==fc['alpha_interval']
    a,b=fc['lower_farey'];c,d=fc['upper_farey'];Q=fc['Q']
    assert F(a,b)<lo<hi<F(c,d) and c*b-a*d==1 and b+d>Q==10**60
    probes=json.loads((ROOT/'results'/'pole_coefficients.json').read_text());checks=[]
    for row in probes:
        a,b=row['target'];assert math.gcd(a,b)==1
        l0,u0=sign_interval(a,Ss[0]);l1,u1=sign_interval(b,Ss[1]);l,u=l0+l1,u0+u1
        assert [str(l),str(u)]==row['form_interval']
        assert l>1 or u< -1
        checks.append(row['n'])
    sys.path.insert(0,str(ROOT/'scripts'));from finite_relation_certificate import farey_exclusion
    rng=random.Random(125)
    for _ in range(500):
        a,b=sorted(rng.sample(range(1,300),2));l,u=F(a,301),F(b,301);Qsmall=rng.randint(1,25)
        ans=farey_exclusion(l,u,Qsmall)
        brute=any(l<=F(p,q)<=u for q in range(1,Qsmall+1) for p in range(q+1))
        assert ans['excluded']!=brute
    result={'N12_proved':False,'pole_coefficient_forms_independently_certified_abs_gt_1':checks,
            'target_intervals_match_independent_coefficient_recurrence':True,
            'farey_certificate_valid':True,'rational_denominators_excluded_through':10**60,
            'farey_small_interval_regressions':500}
    (ROOT/'results'/'verification.json').write_text(json.dumps(result,indent=2))
    print(json.dumps(result,indent=2))
if __name__=='__main__':main()
