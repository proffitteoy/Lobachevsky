#!/usr/bin/env python3
"""Finite exact checks of the statements proved in REPORT_ZH.md."""
from __future__ import annotations
import argparse, hashlib, json, platform, random, time
from pathlib import Path
from lift import *


def run():
    rng = random.Random(20260930)
    out = dict(python=platform.python_version(),sympy=sp.__version__,seed=20260930,
               proof_status='Milnor B not proved; finite tests do not prove all-order statements')
    scalar_rows=[];poly_checks=tail_checks=direct_checks=modular_checks=0
    for n in (1,2,3,4,5,6,9,12,15,25):
        small=exact_weights(n)
        for p in (3,5,7,11,19,29):
            large=exact_weights(n*p)
            exp=vp(n,p)+1; mod=p**exp
            for precision in (exp,2):
                assert weights_mod(n*p,p,precision)==tuple(v%(p**precision) for v in large)
                modular_checks+=len(large)
            for j,a in enumerate(large):
                assert (a-(small[j//p] if j%p==0 else 0))%mod==0
                poly_checks+=1
            S=sum((3*n-j)*a for j,a in enumerate(small))
            assert (sum(large)-sum(small)-2*p*fermat_q2(p)*S)%(p*p)==0
            tails=tail_array(large,p*p)
            candidates=sorted(set([0,1,p-1,p,p+1,3*n*p,3*n*p+1]+
                                  [rng.randrange(0,3*n*p+2) for _ in range(12)]))
            for j in candidates:
                assert first_tail_lift(n,p,j)==tail_at(tails,j),(n,p,j)
                tail_checks+=1
            # Independent binomial oracle checks the integer recurrence itself.
            for j in {0,len(large)//3,len(large)//2,len(large)-1}:
                assert large[j]==comb(3*n*p,j)*comb(4*n*p+j,3*n*p)
                direct_checks+=1
            scalar_rows.append(dict(n=n,p=p,exponent=exp,A_mod_p2=sum(large)%(p*p)))
    out['polynomial'] = dict(configurations=len(scalar_rows),coefficient_checks=poly_checks,
                             tail_lift_checks=tail_checks,direct_binomial_checks=direct_checks,
                             modular_weight_checks=modular_checks,
                             rows=scalar_rows)
    print('Polynomial and first tail lifts verified',flush=True)
    jets=[]
    configurations=[(4,1,11,3,3),(4,1,11,4,3),(8,1,19,2,2),(8,1,19,3,2),
                    (8,1,19,3,3),(10,1,23,3,3),(12,1,29,2,2),
                    (14,1,37,2,2),(16,1,37,2,2),(8,1,43,2,2),
                    (4,4,37,2,2),(8,4,67,2,2)]
    for M,k,p,s,alpha in configurations:
        C=Field(M);q=tuple((-1)**i*(i+1) for i in range(C.r))
        jet=stable_jet(C,q,k,p,alpha)
        full=full_scaled_oracle(C,q,k,p,s,alpha)
        twisted=twist(C,full['B'],p,s,alpha)
        assert jet==twisted,(M,k,p,s,alpha,jet,twisted)
        Akp=sum(weights_mod(k*p,p,2))%(p*p)
        if s>=1 and alpha>=2:
            assert full['A']%(p*p)==Akp
        c0=leading_coefficient(C,q,k)
        leading=coords_mod(C,c0,p,1)
        assert tuple(a%p for a in jet)==leading
        mat=C.mulmat(from_coords(C,leading))
        unit=int(mat.det())%p!=0
        row=dict(M=M,q=q,k=k,p=p,s=s,alpha=alpha,jet=jet,leading=leading,
                 leading_unit=unit,A_mod_p_alpha=full['A'],n=full['n'],
                 cutoff=full['cutoff'],contributing_terms=full['contributing_terms'])
        if unit and full['A']%p:
            row['exact_p_denominator_norm_exponent_from_unit_certificate']=2*C.r*s
        jets.append(row)
        print('Jet',M,k,p,s,alpha,'n=',full['n'],'unit',unit,flush=True)
    out['jets']=dict(configurations=len(jets),rows=jets)
    # Direct rational finite sums + independent SNF denominator computation.
    norms=[]
    for M,k,p,s in [(4,1,11,1),(8,1,19,1),(10,1,23,1),(12,1,29,1),
                    (14,1,37,1),(16,1,37,1),(8,1,43,1),(4,4,37,1),(8,4,67,1)]:
        C=Field(M);q=tuple((-1)**i*(i+1) for i in range(C.r))
        n=k*p**s
        b,A,T=rodrigues_exact(C,q,n)
        c0=leading_coefficient(C,q,k)
        normc=C.mulmat(c0).det()
        assert int(normc.p)%p and int(normc.q)%p
        expected=C.r*(2*s+vp(A,p))
        Nd=int(C.denominator(b)['ideal_denominator_norm'])
        actual=vp(Nd,p)
        assert actual==expected
        oracle=coords_mod(C,C.rat(p**(2*s)*A)*b,p,2)
        full=full_scaled_oracle(C,q,k,p,s,2)
        assert oracle==full['B']
        norms.append(dict(M=M,q=q,k=k,p=p,s=s,n=n,p_exponent=actual,A_valuation=vp(A,p),
                          ideal_denominator_norm_sha256=hashlib.sha256(str(Nd).encode()).hexdigest()))
        print('Exact norm',M,k,p,s,actual,flush=True)
    out['exact_norm']=dict(configurations=len(norms),rows=norms)
    # Rational bounds used in the all-k nondegeneracy proof.
    av1 = sum((Fraction(w,1)/Fraction(3*(1+j)-1,3) for j,w in enumerate(exact_weights(1))),Fraction(0))/129
    assert av1 == Fraction(411,946)
    delta = Fraction(20,9)*av1
    assert delta == Fraction(1370,1419) and delta < 1
    assert Fraction(49,57) < delta and Fraction(5,6) < delta
    out['spectral_bound_constants'] = dict(k1_average=str(av1),k1_ratio=str(delta),
            k2_ratio_upper='49/57',k_ge_3_ratio_upper='5/6',relative_gap='49/1419')
    matrices=[]
    for M in [4,6,8,10,12,14,16,18,20,24,30,32,36,40]:
        C=Field(M)
        for k in (1,2,4):
            columns=[C.cs(leading_coefficient(C,tuple(int(i==j) for i in range(C.r)),k))
                     for j in range(C.r)]
            mat=sp.Matrix(C.r,C.r,lambda i,j:sp.Rational(columns[j][i]))
            det=mat.det()
            assert det!=0
            matrices.append(dict(M=M,r=C.r,k=k,determinant_sha256=hashlib.sha256(str(det).encode()).hexdigest()))
    out['base_nondegeneracy']=dict(configurations=len(matrices),rows=matrices)
    shifted=[]
    for M,k,p,s in [(4,4,73,1),(4,4,73,2),(8,1,67,1),(8,1,67,2),
                    (8,4,113,1),(14,1,103,1),(16,4,211,1)]:
        C=Field(M);q=tuple((-1)**i*(i+1) for i in range(C.r))
        seed=leading_coefficient(C,q,k)/C.rat(sum(exact_weights(k)))
        a=pow(p,s,C.M)
        expected=coords_mod(C,C.u(a)*automorphism(C,seed,a),p,1)
        values=[shifted_pole_oracle(C,q,k,p,s,c) for c in (0,1,2)]
        assert all(v==expected for v in values)
        matrix=C.mulmat(from_coords(C,expected))
        assert int(matrix.det())%p
        affine=[[Fraction(3),Fraction(-3),Fraction(1)],
                [Fraction(1,2),Fraction(1,3),Fraction(1,6)],
                [Fraction(-1),Fraction(2),Fraction(0)]]
        for coeffs in affine:
            assert sum(coeffs)==1
            result=tuple(sum(rational_mod(c,p,1)*v[i] for c,v in zip(coeffs,values))%p
                         for i in range(C.r))
            assert result==expected
        shifted.append(dict(M=M,q=q,k=k,p=p,s=s,shifts=[0,1,2],
                            common_residue=expected,affine_combinations=3))
    out['fixed_shift']=dict(configurations=len(shifted),shifted_sums=3*len(shifted),
                           affine_combinations=3*len(shifted),rows=shifted)
    return out


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--out',type=Path,required=True)
    args=ap.parse_args()
    if args.out.exists():
        ap.error('output exists; choose a fresh path to preserve frozen evidence')
    started=time.monotonic();data=run()
    data['elapsed_seconds']=time.monotonic()-started
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print('Saved',args.out,'seconds',data['elapsed_seconds'],flush=True)

if __name__=='__main__':
    main()
