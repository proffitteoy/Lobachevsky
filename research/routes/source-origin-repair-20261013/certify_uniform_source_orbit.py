"""Exact subsystem and validated monodromy experiment for the uniform E16 image.

Only a completed outward-rounded run excluding zero can certify a pairing.
The source is the xi=1/3 derivative-only ambient channel, not the original q germ.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import math
from pathlib import Path
import sys
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / '.local' / 'uniform-source-arb'))
from flint import acb, acb_mat, arb, arb_mat, ctx, fmpq, fmpq_mat

SOURCE = ROOT / 'research/structural-period/global-transport-20261002/lobachevsky-full-source-closure-20261002/full-companion-M3-d2.json'
SCRIPT_SHA256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
ACTIVE = list(range(63)) + list(range(83,103)) + list(range(156,165))
D = len(ACTIVE)

def rational(value):
    return fmpq(str(value))

def newton(roots):
    import sympy as s
    t=s.Symbol('t'); p=s.Integer(1); rows=[]
    for a in roots:
        poly=s.Poly(p,t)
        rows.append([rational(poly.nth(j)) for j in range(len(roots))])
        p=s.expand(p*(t-a))
    return rows

def exact_data(d=2):
    """Construct a closed 92D subsystem; compare every discarded row exactly."""
    import sympy as s
    data=json.loads(SOURCE.read_text()); z=s.Symbol('z'); lookup={v:i for i,v in enumerate(ACTIVE)}
    entries=[]
    for i,j,value in data['nonzero_entries']:
        if j in lookup and i not in lookup:
            raise AssertionError(('not an invariant subsystem',i,j))
        if i in lookup and j in lookup:
            entries.append((lookup[i],lookup[j],s.sympify(value,locals={'z':z})))
    assert d==2
    den=s.Poly(z*(1-16*z)*(1-385277200*z+707092545536*z*z-17592186044416*z**3),z)
    coeff=[fmpq_mat(D,D) for _ in range(5)]
    for i,j,value in entries:
        poly=s.Poly(s.cancel(value*den.as_expr()),z)
        assert poly.degree()<5
        for k in range(5): coeff[k][i,j]+=rational(poly.nth(k))
    S=fmpq_mat([[int(i==j) for j in range(D)] for i in range(D)])
    mr=[s.Rational(-3,4),s.Rational(-5,4)]+[-1]*(2*d+1)+[0]*(16-2*d)+[1]*2
    nr=newton(mr)
    for i in range(21):
        for j in range(21):
            for e in range(3):S[3*i+e,3*j+e]=nr[i][j]
    sr=[s.Rational(-1,6),s.Rational(1,6),s.Rational(1,3),s.Rational(2,3)]+[-1]*(2*d)+[0]*12
    ns=newton(sr)
    for i in range(len(sr)):
        for j in range(len(sr)):S[63+i,63+j]=ns[i][j]
    inv=S.inv(); coeff=[S*p*inv for p in coeff]
    root=fmpq(1,16)
    derivative=sum((rational(den.nth(k))*k*root**(k-1) for k in range(1,6)),fmpq(0))
    for i in range(D):
        seed_residue=sum((coeff[k][i,82]*root**k for k in range(5)),fmpq(0))/derivative
        assert seed_residue==(fmpq(-33,2) if i==82 else 0)
    return coeff, [rational(den.nth(k)) for k in range(6)]

def isolate(lo,hi,bits):
    def p(x,d):return x**3-385277200*x*x*d+707092545536*x*d*d-17592186044416*d**3
    den=1; pl=p(lo,den)
    assert pl*p(hi,den)<0
    exact_bits=min(bits,64)
    for _ in range(exact_bits):
        lo*=2;hi*=2;den*=2;mid=(lo+hi)//2;pm=p(mid,den)
        if pm*pl<0:hi=mid
        else:lo=mid;pl=pm
    assert p(lo,den)*p(hi,den)<0
    interval=arb((lo+hi,-exact_bits-1),(hi-lo,-exact_bits-1))
    # The initial exact sign bracket isolates one root. Real interval Newton
    # preserves it by the mean-value theorem and accelerates to working precision.
    for _ in range(24):
        if interval.rel_accuracy_bits()>=min(bits,ctx.prec-16):return interval
        mid=interval.mid()
        value=mid**3-385277200*mid**2+707092545536*mid-17592186044416
        derivative=3*interval**2-770554400*interval+707092545536
        assert not derivative.contains(0)
        interval=interval.intersection(mid-value/derivative)
    raise RuntimeError('Interval Newton did not reach the requested root precision.')

def system(bits,d=2):
    ctx.prec=bits
    coeff,den=exact_data(d)
    lams=[isolate(a,b,bits+32) for a,b in [(25,26),(1810,1811),(385275364,385275365)]]
    poles=[arb(0),arb('1/16')]+[1/x for x in lams]
    residue=[]
    for p in poles:
        derivative=sum((arb(den[k])*k*p**(k-1) for k in range(1,6)),arb(0))
        matrix=arb_mat(D,D)
        for i in range(D):
            for j in range(D):
                value=sum((arb(coeff[k][i,j])*p**k for k in range(5)),arb(0))
                matrix[i,j]=value/derivative
        residue.append(matrix)
    # The exact homogeneous modal eigenvectors, with first component one.
    V=arb_mat([[arb(1) for x in lams],[(8588832*x-62226694144)/(x*x-383142096*x+726017245184) for x in lams],[(34547984*x+4496293888)/(x*x-383142096*x+726017245184) for x in lams]])
    Vi=V.inv(); modal=arb_mat([[int(i==j) for j in range(D)] for i in range(D)]); inverse=arb_mat(modal)
    for n in range(21):
        for i in range(3):
            for j in range(3):modal[3*n+i,3*n+j]=Vi[i,j];inverse[3*n+i,3*n+j]=V[i,j]
    residue=[modal*R*inverse for R in residue]
    return poles,residue

def balance(residue):
    """Float proposal only: final powers are exact integers and all bounds use Arb."""
    import numpy as np
    from scipy.special import logsumexp
    values=np.array([[sum(float(R[i,j].abs_upper()) for R in residue) for j in range(D)] for i in range(D)])
    # Positive log-domain iteration also handles the triangular source extension.
    logs=np.full((D,D),-np.inf)
    np.log(values,out=logs,where=values>0)
    u=np.zeros(D)
    for block in (slice(0,63),slice(63,D)):
        local=logs[block,block]; v=np.zeros(local.shape[0])
        for _ in range(2000):
            w=logsumexp(local+v[None,:],axis=1)
            w=np.maximum(w,v-10);w-=max(w)
            if max(abs(w-v))<1e-8:break
            v=.5*(v+w)
        u[block]=v
    powers=[int(round(x/math.log(2))) for x in u]
    cross=max(sum(values[i,j]*2.0**(powers[j]-powers[i]) for j in range(63,D)) for i in range(63))
    shift=-math.ceil(math.log2(cross)) if cross else 0
    powers[63:]=[x+shift for x in powers[63:]]
    return powers

def vnorm(y):
    return max(y[i,0].abs_upper() for i in range(D))

def midpoint(y):
    error=max((y[i,0].real.rad()+y[i,0].imag.rad()).abs_upper() for i in range(D))
    return acb_mat([[y[i,0].mid()] for i in range(D)]),error

def frobenius(poles,residue,norms,powers,d,N):
    """The exact local seed is the last derivative-source jet e, lambda=-33/2."""
    lam=arb('-33/2'); t=arb('1/16'); radius=arb('1/4')
    localp=[1-p/poles[1] for p in poles]
    regular=[0,2,3,4]
    seed=acb_mat(D,1); seed[63+(2*d+16)-1,0]=arb((1,-powers[63+(2*d+16)-1]))
    # Exact rank-one residue eigenvector identity is also interval checked.
    residual=residue[1]*seed-seed*lam
    assert all(residual[i,0].contains(0) for i in range(D))
    states={p:seed/(-localp[p]) for p in regular}
    value=acb_mat(seed); power=arb(1); sizes=[vnorm(seed)]
    for n in range(1,N+1):
        rhs=sum((residue[p]*states[p] for p in regular),acb_mat(D,1))
        yn=(rhs+residue[1]*rhs/n)/(lam+n)
        for p in regular:states[p]=(yn-states[p])/(-localp[p])
        power*=t;value+=yn*power;sizes.append(vnorm(yn))
    regular_bound=sum((norms[p]/(localp[p].abs_lower()-radius) for p in regular),arb(0))
    denominator=N+1-norms[1]-abs(lam)-radius*regular_bound
    if not denominator>0:
        raise RuntimeError('Frobenius tail denominator is not positive: '+str(denominator))
    numerator=arb(0)
    for p in regular:
        dist=localp[p].abs_lower();ratio=radius/dist;ss=sizes[0];rpow=arb(1)
        for size in sizes[1:]:rpow*=radius;ss=ratio*ss+size*rpow
        numerator+=radius*norms[p]/dist/(1-ratio)*ss
    tail=(t/radius)**(N+1)*numerator/denominator
    # t^(-33/2) at t=1/16 is exactly 2^66.
    value*=arb((1,66));tail*=arb((1,66))
    mid,rounding=midpoint(value)
    return mid,(tail+rounding).abs_upper(),{'tail':str(tail),'rounding':str(rounding),'tail_denominator':str(denominator)}

def step(y,c,h,poles,residue,norms,N):
    factors=[h/(c-p) for p in poles]
    states=[y*f for f in factors];value=acb_mat(y)
    for n in range(N):
        yn=sum((residue[p]*states[p] for p in range(5)),acb_mat(D,1))/(n+1)
        value+=yn
        for p in range(5):states[p]=(yn-states[p])*factors[p]
    hh=h.abs_upper();rho=2*hh;ds=[(c-p).abs_lower() for p in poles]
    assert all(dist>rho for dist in ds)
    M=sum((norm/(dist-rho) for norm,dist in zip(norms,ds)),arb(0))
    tail=vnorm(y)*(rho*M).exp()*arb((1,-N))
    growth=hh*sum((norm/(dist-hh) for norm,dist in zip(norms,ds)),arb(0))
    mid,rounding=midpoint(value)
    return mid,(tail+rounding).abs_upper(),growth.exp(),{'tail':str(tail),'rounding':str(rounding),'growth_log':str(growth)}

def scalar_row(poles,powers,d):
    """Original d=2 restored output, after the exact d-to-2 Euler map."""
    import sympy as s
    t=s.Symbol('t'); roots=[s.Rational(-3,4),s.Rational(-5,4)]+[-1]*(2*d+1)+[0]*(16-2*d)+[1]*2
    rows=newton(roots); inv=fmpq_mat(rows).inv()
    polynomial=s.Poly(-81*t**4*(t+1)**(2*d-4),t)
    c=[sum((rational(polynomial.nth(k))*inv[k,j] for k in range(21)),fmpq(0)) for j in range(21)]
    # The first component of every normalized homogeneous modal eigenvector is one.
    row=acb_mat(1,D)
    for j in range(21):
        for e in range(3):row[0,3*j+e]=arb(c[j])*arb((1,powers[3*j+e]))
    return row

def transport(poles,residue,norms,powers,args):
    start=time.time(); Rs=[acb_mat(R) for R in residue]
    y,E,initial=frobenius(poles,Rs,norms,powers,args.d,args.order)
    print('INITIAL',round(time.time()-start,2),'error',E.str(18),'norm',vnorm(y).str(18),flush=True)
    c=acb(arb('15/256')); rb=poles[4]; radius=rb/4
    targets=[acb(arb('1/20'),arb('1/80')),acb(arb('1/40'),arb('1/40')),acb(2*rb,2*rb),acb(5*rb/4),
             acb(rb+radius,radius),acb(rb-radius,radius),acb(rb-radius,-radius),acb(rb+radius,-radius),acb(rb+radius)]
    steps=[];before=None;before_error=None;phase=0
    while phase<len(targets):
        target=targets[phase];diff=target-c
        distance=min((c-p).abs_lower() for p in poles)
        proposal=min(1.0,float(distance)/(8*max(float(diff.abs_upper()),1e-300)))
        rate=arb(1) if proposal>=1 else arb((1,math.floor(math.log2(proposal))))
        h=diff*rate
        y,local,amp,info=step(y,c,h,poles,Rs,norms,args.order)
        E=(E*amp+local).abs_upper();c+=h
        info.update({'phase':phase,'center':str(c),'error':str(E),'state_norm':str(vnorm(y))});steps.append(info)
        if rate==1:
            if phase==3:before=acb_mat(y);before_error=E
            phase+=1
        if len(steps)%5==0:print('STEP',len(steps),'phase',phase,'seconds',round(time.time()-start,2),'log10error',(E.log()/arb(10).log()).str(12),flush=True)
        if args.max_steps and len(steps)>=args.max_steps:break
        if len(steps)>1000:raise RuntimeError('Step safety limit exceeded.')
    output={'status':'INCOMPLETE_TRANSPORT','d':args.d,'dimension':D,'bits':args.bits,'order':args.order,'initial':initial,'steps':steps,'phase':phase,'dyadic_powers':powers,'source_sha256':hashlib.sha256(SOURCE.read_bytes()).hexdigest(),'script_sha256':SCRIPT_SHA256,'active_original_indices':ACTIVE,'path_targets':[str(t) for t in targets],'scalar_output':'-81*theta^4*U_2','source_seed':'last xi=1/3 derivative-source Euler jet e, exponent -33/2','run_seconds':time.time()-start}
    if phase==len(targets):
        row=scalar_row(poles,powers,args.d)
        value=(row*(y-before))[0,0]
        rownorm=sum((row[0,j].abs_upper() for j in range(D)),arb(0))
        error=(rownorm*(E+before_error)).abs_upper()
        enclosure=value+acb(arb(0,error),arb(0,error))
        output.update({'status':'CERTIFIED_NONZERO' if not enclosure.contains(0) else 'BOUND_INCONCLUSIVE','restored_scalar_variation':str(enclosure),'scalar_error_bound':str(error),'contains_zero':enclosure.contains(0)})
    if args.output:
        dest=HERE/args.output
        if dest.exists():raise RuntimeError('Refusing to overwrite evidence: '+str(dest))
        dest.write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps({k:output[k] for k in ['status','d','dimension','bits','order','phase','run_seconds']},indent=2),flush=True)

def main():
    global D
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--bits',type=int,default=512)
    p.add_argument('--inspect',action='store_true')
    p.add_argument('--d',type=int,default=2,choices=[2])
    p.add_argument('--transport',action='store_true')
    p.add_argument('--order',type=int,default=2048)
    p.add_argument('--max-steps',type=int,default=0)
    p.add_argument('--output')
    args=p.parse_args()
    D=88+2*args.d
    poles,residue=system(args.bits,args.d)
    powers=balance(residue)
    for R in residue:
        for i in range(D):
            for j in range(D):R[i,j]*=arb((1,powers[j]-powers[i]))
    norms=[max(sum((R[i,j].abs_upper() for j in range(D)),arb(0)).abs_upper() for i in range(D)) for R in residue]
    print(json.dumps({'status':'STRUCTURE_AND_BOUND_INSPECTION_ONLY','dimension':D,'d':args.d,'source_sha256':hashlib.sha256(SOURCE.read_bytes()).hexdigest(),'poles':[x.str(24) for x in poles],'residue_norms':[x.str(24) for x in norms],'dyadic_power_range':[min(powers),max(powers)]},indent=2),flush=True)
    if args.transport:transport(poles,residue,norms,powers,args)

if __name__=='__main__':main()
