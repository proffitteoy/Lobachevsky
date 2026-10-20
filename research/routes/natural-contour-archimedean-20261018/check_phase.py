"""Arb checks and finite diagnostics for the complete phase factorization.

The exact real zero-period direction is used; its rationality is not assumed.
Cached original determinant enclosures are reused instead of recomputing them.
"""
import argparse
import json
import sys
import time
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / 'deps'))
from flint import arb, acb, arb_mat, fmpq, ctx

UA = [0,1,0,2,0,1,0,-1,0,-2,0,-1]
UB = [0,0,1,0,1,0,0,0,-1,0,-1,0]

def parameters():
    xa = arb.const_catalan()*4/3
    xb = (arb(2).zeta(arb(1)/3)-arb(2).zeta(arb(2)/3))/24
    rho = xa/xb
    scale = 2/(rho/arb(3).sqrt()-1)
    R = (rho/arb(3).sqrt()+1)/(rho/arb(3).sqrt()-1)
    assert R > 2 and R < 3
    return rho, scale, R

def first_prefixes(n):
    a=b=fmpq(0); aa=[a];bb=[b]
    for k in range(1,12*(n-1)+1):
        a += fmpq(UA[k%12],k); b += fmpq(UB[k%12],k)
        if k%12==0:aa.append(a);bb.append(b)
    return aa,bb

def gram_and_border(n):
    rho,scale,R=parameters(); aa,bb=first_prefixes(n)
    s=[scale*(arb(a)-rho*arb(b)) for a,b in zip(aa,bb)]
    f0=arb.pi()*(R-5)/6
    H=arb_mat([[(s[i]+s[j]-2*f0)/(12*(i+j)) for j in range(1,n)] for i in range(1,n)])
    b=arb_mat([[s[i]/(12*i)] for i in range(1,n)])
    return H,b,scale,R,s,f0

def elementary_bounds():
    Q=Fraction
    a=1+Q(2,9)+Q(1,25)-Q(1,49)-Q(2,81)-Q(1,121)
    b=Q(1,4)+Q(1,16)-Q(1,64)-Q(1,100)
    assert Q(6,5)<a and a+Q(4,169)<Q(5,4)
    assert Q(1,4)<b and b+Q(2,169)<Q(3,10)
    return {'A_first_period':str(a),'B_first_period':str(b),'bounds_passed':True}

def integral_checks():
    ctx.prec=230
    H,b,scale,R,s,f0=gram_and_border(4)
    theta=arb.pi()/6;cut=arb(240)
    tail=4*(-theta*cut).exp()/(theta*cut*cut)
    def w(z):
        c=(arb.pi()*z/6).cosh()
        u4=16*c**4-12*c*c+1
        u5=32*c**5-32*c**3+6*c
        return 2*(u4-R)/u5
    def wa(z):
        t=arb.pi()*z/6
        return 2*((-t).exp()*(1-(-10*t).exp())-R*(-5*t).exp()*(1-(-2*t).exp()))/(1-(-12*t).exp())
    records=[]
    for kind,i,j in [('H',1,1),('H',1,2),('H',2,3),('border',1,1),('border',2,2),('border',3,3)]:
        x,y=12*i,12*j
        def kernel(z):
            return (x*y+z*z)/((x*x+z*z)*(y*y+z*z)) if kind=='H' else 1/(x*x+z*z)
        v=acb.integral(lambda z,_:w(z)*kernel(z),0,1,rel_tol=arb('1e-42'),abs_tol=arb('1e-45'),eval_limit=50000)
        v+=acb.integral(lambda z,_:wa(z)*kernel(z),1,cut,rel_tol=arb('1e-42'),abs_tol=arb('1e-45'),eval_limit=50000)
        value=v.real+arb(0,tail)
        if kind=='border':value+=f0/x
        target=H[i-1,j-1] if kind=='H' else b[i-1,0]
        assert v.is_finite() and value.overlaps(target)
        assert abs(float((value-target).mid()))<1e-35
        records.append({'kind':kind,'indices':[i,j],'integral_interval':str(value),'direct_interval':str(target),'overlap':True})
    return records

def diagnostic(cached):
    n=cached['n'];ctx.prec=cached['precision_bits'];start=time.monotonic()
    H,b,scale,R,s,f0=gram_and_border(n)
    detH=H.det()
    assert detH>0
    original=cached['zero_period_real_direction']
    assert original['nonzero']
    logalpha=arb(original['logabs'])+n*scale.log()
    L=arb(10*n**3)
    logphase=logalpha-n*arb(2).log()-2*L.log()-detH.log()
    assert logphase<0
    result={'n':n,'precision_bits':ctx.prec,'R':str(R),'positive_gram':True,
            'original_rate':str(-logalpha/(n*n)),
            'positive_gram_rate_on_original_n2':str(-detH.log()/(n*n)),
            'full_phase_rate':str(-logphase/(n*n)),
            'log_absolute_phase':str(logphase),
            'normalization_rate':str((n*arb(2).log()+2*L.log())/(n*n))}
    if n<=60:
        # Independent dual-norm check, without taking a matrix square root.
        dual=(b.transpose()*H.solve(b))[0,0]
        assert dual>=0 and dual<L*L
        result['border_dual_norm_squared']=str(dual)
        result['polynomial_bound_verified']=True
    result['seconds']=time.monotonic()-start
    return result

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--cached',required=True)
    parser.add_argument('--output',required=True)
    args=parser.parse_args();dest=Path(args.output)
    if dest.exists():raise SystemExit('output exists')
    out={'scope':'Finite Arb enclosures on the exact real zero-period direction; no rationality assumption and no asymptotic extrapolation.'}
    out['elementary']=elementary_bounds()
    out['integrals']=integral_checks()
    print('six Gram/border integral checks passed',flush=True)
    out['results']=[]
    for old in json.loads(Path(args.cached).read_text())['results']:
        result=diagnostic(old);out['results'].append(result)
        print(json.dumps({'n':result['n'],'seconds':result['seconds'],**{k:float(arb(result[k]).mid()) for k in ['original_rate','positive_gram_rate_on_original_n2','full_phase_rate']}},ensure_ascii=False),flush=True)
    out['passed']=True
    dest.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
