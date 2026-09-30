#!/usr/bin/env python3
"""Reproducible exact tests; writes only the explicitly selected output file."""
from __future__ import annotations
import argparse
from collections import Counter
from fractions import Fraction as F
import hashlib
import json
from math import comb, prod
from pathlib import Path
import platform
import random

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form

from algorithms import *

BASELINE = 'b698cfa1cf68de0f7ae27d200df00d46eaccab00'


def vp_fraction(a,p):
    a=frac(a)
    return valuation(a.numerator,p)-valuation(a.denominator,p)


def digest(obj):
    return hashlib.sha256(json.dumps(obj,sort_keys=True).encode()).hexdigest()


def verify_smith():
    rng=random.Random(20260930)
    count=0
    for p in (2,3,5,7):
        for precision in (1,2,3,5):
            for rows,cols in ((1,1),(2,3),(3,2),(4,4)):
                for _ in range(3):
                    A=[[rng.randint(-300,300)*p**rng.randrange(3)
                        for _ in range(cols)] for _ in range(rows)]
                    S=smith_normal_form(sp.Matrix(A),domain=sp.ZZ)
                    expected=[precision if not S[i,i] else min(precision,valuation(S[i,i],p))
                              for i in range(min(rows,cols))]
                    assert smith_profile(A,p,precision)==expected
                    count+=1
    assert smith_profile([[0,0],[0,0]],2,4)==[4,4]
    assert smith_profile([[3,3],[3,3]],3,2)==[1,2]
    return dict(random_exact_SNF_comparisons=count,zero_and_cross_block_regressions=2)


def verify_regularizers():
    rows=[]
    for M in (4,6,8,10,12,14,16,18,20,22,24,26,28,30,32,36,40):
        C=Field(M)
        directions=[tuple([1]+[0]*(C.r-1)),tuple((-1)**i*(i+1) for i in range(C.r)),
                    tuple(-1 for _ in range(C.r))]
        for q in dict.fromkeys(directions):
            reg=bezout_regularizer(C,q)
            payload={key:[C.serial(a) for a in coefficients(C,reg[key])]
                     for key in ('R','D','S','Z','correction')}
            # Exact certificate, not positivity inferred from sampled t-values.
            assert reg['shift']*reg['D_lower']-reg['S1_bound']>=1
            rows.append(dict(M=M,q=q,degree=C.r,degree_Z=reg['Z'].degree(),
                             lam=str(reg['lam']),shift=str(reg['shift']),
                             positivity_lower=fs(reg['shift']*reg['D_lower']-reg['S1_bound']),
                             polynomial_sha256=digest(payload)))
    return dict(cases=len(rows),max_field_degree=max(r['degree'] for r in rows),rows=rows)


def verify_rodrigues():
    rows=[];local_cases=0;weight_checks=0;max_precision=0;max_A_valuation=0
    for m in range(1,9):
        exact=[comb(3*m,j)*comb(4*m+j,3*m) for j in range(3*m+1)]
        for p in (2,3,5,7,11,13):
            for precision in (1,2,4):
                assert weights_mod(m,p,precision)==tuple(v%(p**precision) for v in exact)
                weight_checks+=len(exact)
            assert normalizer_valuation(m,p)[0]==valuation(sum(exact),p)
    for M in (4,6,8,10,12,14,16,18,20,24,30):
        C=Field(M)
        directions=[tuple([1]+[0]*(C.r-1)),tuple((-1)**i*(i+1) for i in range(C.r))]
        for q in dict.fromkeys(directions):
            for m in range(1,6):
                b,A,T=rodrigues_exact(C,q,m)
                assert b!=C.z
                expected=int(C.denominator(b)['ideal_denominator_norm'])
                # Complete support: all cutoff primes plus EVERY prime dividing A.
                primes=sorted(set(map(int,sp.primerange(2,T+1)))|set(map(int,sp.factorint(A))))
                reconstructed=1; exponents=[]
                for p in primes:
                    ans=rodrigues_local(C,q,m,p)
                    assert ans['exponent']==valuation(expected,p),(M,q,m,p,ans)
                    if ans['precision']:
                        e=0;pp=p
                        while pp<=T:e+=1;pp*=p
                        raw=C.cs(C.rat(p**(2*e)*A)*b)
                        oracle=[rational_mod(c,p,ans['precision']) for c in raw]
                        assert oracle==ans['numerator'],(M,q,m,p,'numerator')
                    reconstructed*=p**ans['exponent']
                    if ans['exponent']:exponents.append([str(p),ans['exponent']])
                    local_cases+=1
                    max_precision=max(max_precision,ans['precision'])
                    max_A_valuation=max(max_A_valuation,ans['A_valuation'])
                assert reconstructed==expected
                rows.append(dict(M=M,q=q,m=m,ideal_denominator_norm=str(expected),
                                 tested_prime_count=len(primes),prime_exponents=exponents))
    high_lifts=[]
    for M,m,p in ((8,10,3),(8,37,3),(16,37,3),(8,64,5)):
        C=Field(M);q=tuple((-1)**i*(i+1) for i in range(C.r))
        b,A,T=rodrigues_exact(C,q,m)
        ans=rodrigues_local(C,q,m,p)
        expected=valuation(int(C.denominator(b)['ideal_denominator_norm']),p)
        assert ans['exponent']==expected and ans['A_valuation']==valuation(A,p)
        e=0;pp=p
        while pp<=T:e+=1;pp*=p
        oracle=[rational_mod(c,p,ans['precision']) for c in C.cs(C.rat(p**(2*e)*A)*b)]
        assert oracle==ans['numerator']
        max_precision=max(max_precision,ans['precision'])
        max_A_valuation=max(max_A_valuation,ans['A_valuation'])
        high_lifts.append(dict(M=M,q=q,m=m,p=p,**ans))
    return dict(cases=len(rows),local_prime_cases=local_cases,weight_residue_checks=weight_checks,
                max_precision=max_precision,max_A_valuation=max_A_valuation,
                high_normalizer_lifts=high_lifts,rows=rows)


def verify_joint_and_mellin():
    C=Field(8)
    # Equal rational norms do not imply a common prime IDEAL.
    a,b=3*C.o+C.t,3*C.o-C.t
    assert field_norm(C,a)==field_norm(C,b)==7 and joint_cost(C,a,b)==1
    assert joint_cost(C,C.rat(F(2,3)),C.rat(F(4,5)))==F(225,4)
    legacy_cases=0
    for M in (8,10,12):
        C=Field(M)
        for q in ((1,0),(1,-1),(1,-2)):
            for n in (1,2):
                H,_=legacy_construct(C,q,n,n)
                T=hyperbola_basis(C,n);Hn=C.mm(C.mm(T,H),C.trans(T));s=2*n+1
                gamma=C.det(H);delta=C.det([row[s:] for row in Hn[s:]])
                if gamma==C.z:continue
                cost=joint_cost(C,gamma,delta)
                oracle=F(int(C.denominator(gamma/delta)['ideal_denominator_norm']))/abs(field_norm(C,delta))
                assert cost==oracle
                legacy_cases+=1
    configs=[]
    for M in (8,10,12,14,16,18,20,24,30):
        C=Field(M);q=tuple((-1)**i*(i+1) for i in range(C.r))
        configs.extend((M,q,n,n) for n in (1,2))
    configs.extend([(8,(1,-2),3,3),(10,(1,-2),3,3),(14,(1,-2,3),3,3),
                    (16,(1,-2,3,-4),3,3),(8,(1,-2),4,4)])
    rows=[];pole_cases=0;retention_checks=0;retention_nonzero=0;passes=0
    for M,q,n,m in configs:
        C=Field(M);obj=make_mellin(C,q,n,m)
        gamma=C.det(obj['H']);delta=C.det(obj['interior'])
        assert gamma!=C.z and delta!=C.z
        cost=joint_cost(C,gamma,delta)
        direct=F(int(C.denominator(gamma/delta)['ideal_denominator_norm']))/abs(field_norm(C,delta))
        assert cost==direct
        net=cost*obj['aid']*obj['other']**(C.r-1)
        passes+=net<1
        cs=obj['interior_coeffs'];T=len(cs)+2*C.M*(n-1)
        primes=list(map(int,sp.primerange(max(T//2,2*C.M*(n-1))+1,T+1)))
        poles=[]
        for p in primes:
            full=regular_mod(C,obj['interior'],p,1,2)
            fullrank=smith_profile(full,p,1).count(0)
            parts=high_prime_blocks(C,cs,n,p)
            ranks=[smith_profile(regular_mod(C,H,p,1),p,1).count(0) for _,H in parts]
            assert fullrank==sum(mult*rank for (mult,_),rank in zip(parts,ranks))
            inds=[(i,j) for i in range(n) for j in range(n)]
            pred=[[cs[v] if i+k==j+l and 0<=(v:=p-1-C.M*(i+k))<len(cs) else C.z
                   for k,l in inds] for i,j in inds]
            assert full==regular_mod(C,pred,p,1)
            poles.append(dict(p=p,rank=fullrank,Hankel_ranks=ranks))
            pole_cases+=1
        retention=[]
        if n>=3:
            for p in (2,3,5,7,11,13):
                ell=max(valuation(z.denominator,p) for row in obj['Hnew'] for a in row for z in C.cs(a))
                profile=smith_profile(regular_mod(C,obj['interior'],p,3,ell),p,3)
                lower=retained_smith_lower(profile,C.r,n*n,2*n+1)
                actual=C.r*ell*(n+1)**2-vp_fraction(cost,p)
                assert 0<=lower<=actual,(M,n,p,lower,actual)
                retention.append(dict(p=p,scale=ell,retained_lower=lower,
                                      common_ideal_valuation=actual,profile_counts=dict(Counter(profile))))
                retention_checks+=1;retention_nonzero+=lower>0
        reg=obj['regularizer']
        rows.append(dict(M=M,q=q,n=n,m=m,dimension=(n+1)**2,field_degree=C.r,
                         degree_Z=reg['Z'].degree(),degree_interior=obj['degree_interior'],
                         log_net_diagnostic=lf(net),passes=net<1,
                         effective_cost=fs(cost),certificate_sha256=digest(fs(net)),
                         single_pole_blocks=poles,retained_Smith_checks=retention))
        print('Mellin',M,q,n,m,'lognet',round(lf(net),3),'pole checks',len(primes),flush=True)
    return dict(legacy_joint_identity_cases=legacy_cases,new_family_cases=len(rows),
                pole_block_cases=pole_cases,retention_checks=retention_checks,
                retention_positive_lower_bounds=retention_nonzero,passes=passes,rows=rows,
                split_prime_norm_gcd_counterexample=True)


def compact_result(result):
    out={k:v for k,v in result.items() if k not in ('regularizers','rodrigues','mellin')}
    for key in ('regularizers','rodrigues','mellin'):
        source=result[key]
        out[key]={k:v for k,v in source.items() if k!='rows'}
        out[key]['full_rows_sha256']=digest(source['rows'])
    out['regularizers']['conductors']=sorted({r['M'] for r in result['regularizers']['rows']})
    out['regularizers']['directions']='e_1; alternating (1,-2,3,...); all -1; duplicates removed'
    out['rodrigues']['conductors']=sorted({r['M'] for r in result['rodrigues']['rows']})
    out['rodrigues']['orders']=[1,2,3,4,5]
    out['rodrigues']['directions']='e_1 and alternating (1,-2,3,...); duplicates removed'
    out['mellin']['cases']=[{k:r[k] for k in ('M','q','n','m','dimension','field_degree',
        'degree_Z','degree_interior','log_net_diagnostic','passes','certificate_sha256',
        'retained_Smith_checks')} | {'single_pole_count':len(r['single_pole_blocks'])}
        for r in result['mellin']['rows']]
    paths=[Path(__file__),Path(__file__).with_name('algorithms.py'),
           LEGACY/'core.py',LEGACY/'verify_mellin.py']
    out['source_sha256']={str(p.relative_to(LEGACY.parent)):hashlib.sha256(p.read_bytes()).hexdigest()
                          for p in paths}
    return out


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--out',type=Path,default=Path(__file__).with_name('results.json'))
    p.add_argument('--overwrite',action='store_true')
    p.add_argument('--details',type=Path,help='optional complete exact results (large)')
    args=p.parse_args()
    if args.details and args.details.resolve()==args.out.resolve():
        p.error('--details and --out must be different paths')
    if args.details and args.details.exists() and not args.overwrite:
        p.error('details output exists; choose another path or explicitly pass --overwrite')
    if args.out.exists() and not args.overwrite:
        p.error('output exists; choose another --out or explicitly pass --overwrite')
    result=dict(baseline=BASELINE,python=platform.python_version(),sympy=sp.__version__,
                exact_arithmetic=True,seed=20260930,
                limitations='Finite regression coverage only. All-order identities require the report proofs; neither infinite net budget is proved.')
    result['smith']=verify_smith();print('Smith verified',flush=True)
    result['regularizers']=verify_regularizers();print('Regularizers verified',flush=True)
    result['rodrigues']=verify_rodrigues();print('Rodrigues verified',flush=True)
    result['mellin']=verify_joint_and_mellin()
    args.out.parent.mkdir(parents=True,exist_ok=True)
    if args.details:
        args.details.parent.mkdir(parents=True,exist_ok=True)
        args.details.write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    args.out.write_text(json.dumps(compact_result(result),indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    print('Saved',args.out,flush=True)


if __name__=='__main__':
    main()
