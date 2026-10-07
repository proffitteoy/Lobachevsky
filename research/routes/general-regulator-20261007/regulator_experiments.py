"""Generate reproducible evidence for the general-N regulator investigation.

The universal theorems are in REPORT_ZH.md. Numerical spectral checks only
check implementation and normalization. Integer direction signs are certified
using rigorous_clausen's outward-rounded rational intervals.
"""
from __future__ import annotations
import argparse
from fractions import Fraction
from itertools import product
from functools import lru_cache
from math import gcd
from pathlib import Path
import json
import platform
import time

import mpmath as mp
import numpy as np
import sympy as sp
from rigorous_clausen import Interval, SCALE, BITS, clausen, smoke_test


def units(N:int)->list[int]:
    return [a for a in range(1,N) if gcd(a,N)==1]


def half_units(N:int)->list[int]:
    return [a for a in units(N) if 2*a<N]


def regulators(N:int)->tuple[list[int],list[list[Interval]]]:
    I=half_units(N)
    return I,[[clausen(a*b,N) for a in I] for b in I]


def odd_characters(N:int):
    G=units(N)
    local=[]
    for p,e in sp.factorint(N).items():
        p,e=int(p),int(e);pe=p**e
        if p==2 and e==1:
            continue
        if p==2 and e>=3:
            order=2**(e-2)
            coord={((-1)**s*pow(5,k,pe))%pe:(s,k)
                   for s in range(2) for k in range(order)}
            local.extend([(2,{a:coord[a%pe][0] for a in G}),
                          (order,{a:coord[a%pe][1] for a in G})])
        else:
            order=int(sp.totient(pe));g=int(sp.primitive_root(pe))
            logs={pow(g,k,pe):k for k in range(order)}
            local.append((order,{a:logs[a%pe] for a in G}))
    for freqs in product(*(range(o) for o,_ in local)):
        phases={a:sum((Fraction(k*coords[a],o) for k,(o,coords) in zip(freqs,local)),Fraction())%1 for a in G}
        if phases[N-1] != Fraction(1,2):
            continue
        conductor=None
        for f in sp.divisors(N):
            f=int(f)
            if all(phases[a]==0 for a in G if a%f==1%f):
                conductor=f;break
        assert conductor is not None and conductor>=3
        cp={a%conductor:phases[a] for a in G}
        yield phases,conductor,cp


def to_mp(x:Fraction):
    return mp.mpf(x.numerator)/x.denominator


def phase(x:Fraction):
    return mp.exp(2j*mp.pi*to_mp(x))


@lru_cache(None)
def zeta_residue(a:int,f:int):
    return mp.zeta(2,mp.mpf(a)/f)/(f*f)


def spectral_diagnostics(max_N:int=48)->dict:
    mp.mp.dps=75
    cases=[];worst=mp.mpf(0);count=0
    for N in range(3,max_N+1):
        I,R=regulators(N);G=units(N)
        numerical={a:mp.mpf(clausen(a,N).lo+clausen(a,N).hi)/(2*SCALE) for a in G}
        singular=[];chars=[]
        for ph,f,cp in odd_characters(N):
            direct=sum((phase(ph[a])*numerical[a] for a in G),mp.mpc(0))
            tau=sum((phase(cp[a]+Fraction(a,f)) for a in units(f)),mp.mpc(0))
            L=sum((phase(-cp[a])*zeta_residue(a,f) for a in units(f)),mp.mpc(0))
            ef=mp.mpc(1)
            for p in sp.factorint(N):
                p=int(p)
                if f%p:
                    ef*=1-p*phase(cp[p%f])
            formula=mp.mpf(f)/N*tau*L*ef/1j
            err=abs(direct-formula)
            assert err<mp.mpf('1e-60'),(N,f,str(err))
            assert abs(tau*tau.conjugate()-f)<mp.mpf('1e-60')
            sv=abs(formula)/2
            lower=mp.pi**2*mp.sqrt(3)/(10*N)
            assert sv>lower
            count+=1;worst=max(worst,err);singular.append(float(sv))
            chars.append({'conductor':f,'singular_value_diagnostic':mp.nstr(sv,20)})
        assert len(singular)==len(I)
        matrix=np.array([[x.midpoint_float() for x in row] for row in R])
        sv=np.linalg.svd(matrix,compute_uv=False)
        sv_err=float(max(abs(np.sort(sv)-np.sort(singular))))
        assert sv_err<1e-10
        cases.append({'N':N,'r':len(I),'characters':chars,
                      'singular_value_match_error_float':sv_err,
                      'minimum_singular_value_float':float(min(sv)),
                      'universal_lower_bound_float':float(mp.pi**2*mp.sqrt(3)/(10*N))})
    return {'status':'finite numerical diagnostics, NOT a proof of single-coordinate independence',
            'range':[3,max_N],'N_count':len(cases),'odd_character_checks':count,
            'max_fourier_residual':mp.nstr(worst,20),'mpmath_digits':75,'cases':cases}


def certified_product(R:list[list[Interval]],q:list[int])->list[Interval]:
    return [sum((x*k for x,k in zip(row,q)),Interval.rational(0)) for row in R]


def propose_q(R:list[list[Interval]],target:list[int])->list[int]:
    # Floating point is ONLY an integer proposal mechanism. Every resulting
    # vector and its claimed output boxes are checked in exact interval arithmetic.
    A=np.array([[x.midpoint_float() for x in row] for row in R])
    v=np.linalg.solve(A,np.array(target,dtype=float))
    return [int(round(float(x))) for x in v]


def directions_certificates()->dict:
    records=[];checks=0;cases=[]
    for N in [17,35,105,256]:
        I,R=regulators(N);r=len(I)
        matrices={a:clausen(a,N).json() for a in units(N)}
        # Deterministic orthants. All orthants are covered by the theorem;
        # only these concrete examples are checked here.
        signs=[ [1]*r,[-1]*r,
                [1 if j%2==0 else -1 for j in range(r)],
                [1 if j<r//2 else -1 for j in range(r)],
                [1 if ((17*j+7)%23)<11 else -1 for j in range(r)] ]
        for s in signs:
            target=[(r+1)*x for x in s]
            q=propose_q(R,target);vals=certified_product(R,q)
            assert any(q)
            for j,v in enumerate(vals):
                assert (v*s[j]).lo>0
                assert (v-target[j]).abs_upper_int() < r*SCALE
                checks+=2
            records.append({'N':N,'type':'orthant','q':q,'target':target,
                            'sign_pattern':s,'volume_coordinates':[v.json() for v in vals]})
        for T in [10**3,10**6,10**9]:
            for side in [-1,1]:
                target=[0]*r;target[0]=side*(r+1);target[1]=T
                q=propose_q(R,target);vals=certified_product(R,q)
                for j,v in enumerate(vals):
                    assert (v-target[j]).abs_upper_int() < r*SCALE
                    checks+=1
                assert (side*vals[0]).lo>SCALE
                assert vals[1].lo>(T-r)*SCALE
                assert vals[0].abs_upper_int()<(2*r+1)*SCALE
                checks+=3
                ratio=Fraction(vals[0].abs_upper_int(),vals[1].lo)
                records.append({'N':N,'type':'hyperplane_approach','T':T,'side':side,
                                'q':q,'target':target,'q_height':max(map(abs,q)),
                                'ratio_upper_fraction':[str(ratio.numerator),str(ratio.denominator)],
                                'ratio_upper_display':float(ratio),
                                'volume_coordinates':[v.json() for v in vals]})
        cases.append({'N':N,'I_N':I,'r':r,'signed_clausen_intervals':matrices})
    return {'status':'rigorous finite interval certificates; not zero relations',
            'rounding':'outward integer dyadic intervals','precision_bits':BITS,
            'integer_vectors':len(records),'strict_interval_checks':checks,
            'cases':cases,'records':records}


def exact_symmetry_checks(max_N:int=200)->dict:
    # On beta_a=[zeta^a], conjugation acts as minus identity rationally.
    # Also verify the rational real part of Li_2 at every primitive residue.
    n=0
    for N in range(3,max_N+1):
        for a in units(N):
            x=Fraction(a,N)
            B=x*x-x+Fraction(1,6)
            y=1-x
            assert B==y*y-y+Fraction(1,6)
            assert (N-a)%N == (-a)%N
            n+=1
    return {'N_range':[3,max_N],'bernoulli_conjugation_identity_checks':n,
            'warning':'identities only; CS redundancy is proved using naturality, not this finite check'}


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--max-N',type=int,default=48)
    parser.add_argument('--out',type=Path,default=Path(__file__).resolve().parent)
    args=parser.parse_args();args.out.mkdir(parents=True,exist_ok=True)
    start=time.perf_counter()
    outputs={'arithmetic_checks.json':smoke_test(),
             'spectral_diagnostics.json':spectral_diagnostics(args.max_N),
             'regulator_direction_certificates.json':directions_certificates(),
             'exact_symmetry_checks.json':exact_symmetry_checks()}
    for name,data in outputs.items():
        (args.out/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
    meta={'python':platform.python_version(),'sympy':sp.__version__,'numpy':np.__version__,
          'mpmath':mp.__version__,'elapsed_seconds':time.perf_counter()-start,
          'files':list(outputs),'not_proved':'Milnor conjecture / any new single-coordinate injectivity claim'}
    (args.out/'RUN.json').write_text(json.dumps(meta,indent=2)+'\n')
    print(json.dumps(meta,indent=2))
    d=outputs['regulator_direction_certificates.json']
    print('Certified vectors:',d['integer_vectors'],'strict checks:',d['strict_interval_checks'])
    s=outputs['spectral_diagnostics.json']
    print('Character checks:',s['odd_character_checks'],'max residual:',s['max_fourier_residual'])

if __name__=='__main__':
    main()
