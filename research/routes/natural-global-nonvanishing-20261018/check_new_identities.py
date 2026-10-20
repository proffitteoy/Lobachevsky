#!/usr/bin/env python3
"""Finite checks for the general nonvanishing proof.

These tests check identities, including singular Schur updates and odd N.
They do not prove the quantified theorem or Milnor's conjecture.
"""
import argparse
import json
import math
import sys
from pathlib import Path

for candidate in (Path(__file__).resolve().parent/"deps",
                  Path(__file__).resolve().parents[2]/"deps"):
    if candidate.is_dir():
        sys.path.insert(0, str(candidate))
import sympy as sp
import flint
from flint import fmpq, fmpq_poly, arb, acb, ctx


def cyclotomic_period(N, qs):
    z = sp.Symbol("z")
    coeffs = list(reversed(sp.Poly(sp.cyclotomic_poly(N,z), z).all_coeffs()))
    modulus = fmpq_poly([int(c) for c in coeffs])
    x = fmpq_poly([0,1])
    c = (x+x**(N-1)) % modulus
    nus = [fmpq_poly([]), fmpq_poly([1])]
    for k in range(1,N+1):
        nus.append((c*nus[-1]-nus[-2])%modulus)
    assert nus[N] == 0 and nus[N+1] == 1
    inds = [a for a in range(1,(N+1)//2) if math.gcd(a,N)==1]
    assert len(qs) == len(inds)
    U = [sum((nus[(a*k)%N]*q for a,q in zip(inds,qs)), fmpq_poly([]))
         for k in range(N)]
    assert sum(U,fmpq_poly([])) == 0
    assert any(u != 0 for u in U)
    return inds, modulus, nus, U


def subs_power(p,b,modulus):
    xb=fmpq_poly([0,1])**b % modulus
    value=fmpq_poly([])
    for i in range(len(p)-1,-1,-1):
        value=(value*xb+p[i])%modulus
    return value


def finite_identity_checks():
    cases=[(3,[1]),(5,[1,-2]),(7,[1,-3,2]),(8,[1,-2]),
           (12,[1,-2]),(15,[1,-2,3,-1]),(16,[1,-2,3,-1])]
    counts={"periods":0,"frobenius":0,"finite_moment_entries":0}
    for N,qs in cases:
        inds,mod,nus,U=cyclotomic_period(N,qs)
        counts["periods"]+=1
        for b in inds:
            for k in range(N):
                assert (nus[b]*subs_power(U[k],b,mod))%mod==U[(b*k)%N]
                counts["frobenius"]+=1
        T=2*N
        s1=[fmpq_poly([])]
        s2=[fmpq_poly([])]
        for k in range(1,T+3*N+1):
            s1.append(s1[-1]+U[k%N]*fmpq(1,k))
            s2.append(s2[-1]+U[k%N]*fmpq(1,k*k))
        for i in range(4):
            for j in range(4):
                lhs=sum((U[k%N]*fmpq(1,(k+N*i)*(k+N*j))
                         for k in range(1,T+1)), fmpq_poly([]))
                if i==j:
                    rhs=s2[T+N*i]-s2[N*i]
                else:
                    rhs=(s1[N*j]-s1[N*i]-(s1[T+N*j]-s1[T+N*i]))*fmpq(1,N*(j-i))
                assert lhs == rhs
                counts["finite_moment_entries"]+=1
    return {"cases":[{"N":N,"q":q} for N,q in cases],"counts":counts}


def inertia2(S):
    det=sp.factor(S.det())
    tr=sp.trace(S)
    if det<0:
        return (1,1,0)
    if det>0:
        return (2,0,0) if tr>0 else (0,2,0)
    if tr>0:
        return (1,0,1)
    if tr<0:
        return (0,1,1)
    assert S==sp.zeros(2)
    return (0,0,2)


def schur_checks():
    """A starts singular: the next step must not invert that Schur block."""
    v=sp.Matrix([1,2,-1,1,3])
    H=-sp.eye(5)-v*v.T
    C=sp.Matrix([[1,2,-1,0,1],[2,-1,1,3,0]])
    H1=H[:1,:1]
    C1=C[:,:1]
    D=C1*H1.inv()*C1.T+sp.diag(0,-1)
    B=D.row_join(C).col_join(C.T.row_join(H))
    snapshots=[]
    previous=None
    for n in range(3,8):
        h=B[2:n,2:n]
        c=B[:2,2:n]
        S=D-c*h.inv()*c.T
        inertia=inertia2(S)
        snapshots.append({"n":n,"inertia":inertia,"det":str(S.det())})
        if previous is not None:
            nold=n-1
            ho=B[2:nold,2:nold]
            co=B[:2,2:nold]
            x=B[:2,nold]
            y=B[2:nold,nold]
            d=sp.factor(B[nold,nold]-(y.T*ho.inv()*y)[0])
            w=x-co*ho.inv()*y
            inc=-w*w.T/d
            assert d<0
            assert sp.simplify(S-previous-inc)==sp.zeros(2)
            assert inertia[0]>=snapshots[-2]["inertia"][0]
            assert inertia[1]<=snapshots[-2]["inertia"][1]
            if inertia==snapshots[-2]["inertia"]:
                for z in previous.nullspace():
                    assert (w.T*z)[0]==0
                    assert S*z==sp.zeros(2,1)
        previous=S
    assert snapshots[0]["inertia"][2]==1
    assert snapshots[1]["inertia"][0]>snapshots[0]["inertia"][0]

    # Necessity of excluding finite support: this example stays singular.
    A=sp.diag(0,-1)
    w=sp.Matrix([0,sp.Rational(1,2)])
    Anew=A+w*w.T
    z=sp.Matrix([1,0])
    assert inertia2(A)==inertia2(Anew)==(0,1,1)
    assert A*z==Anew*z==sp.zeros(2,1)
    return {"rank_one_updates":4,"starts_singular":True,"snapshots":snapshots,
            "finite_support_necessity_example":True}


def residue_checks():
    z=sp.Symbol("z")
    F=(sp.Rational(2,1)/(z+sp.Rational(1,3))
       +sp.Rational(3,1)/(z-sp.Rational(2,3))**2
       -sp.Rational(5,1)/(z-sp.Rational(5,3))
       +sp.Rational(7,1)/(z+sp.Rational(1,2)))
    df=sp.cancel(F.subs(z,z+1)-F)
    sums=[]
    for alpha in [-sp.Rational(1,3),-sp.Rational(1,2)]:
        s=sum(sp.residue(df,z,alpha+k) for k in range(-5,6))
        assert s==0
        sums.append(str(s))
    N=3
    U=[0,1,-1]
    g=sum(sp.Rational(U[k%N],N)/(z+sp.Rational(k,N)) for k in range(1,N+1))
    residues=[sp.residue(g,z,-sp.Rational(k,N)) for k in range(1,N)]
    assert residues==[sp.Rational(1,3),-sp.Rational(1,3)]
    # A finite-support trial has the exact divided-difference identity used
    # in the proof, including the case where the first sum vanishes.
    vec=[sp.Integer(1),sp.Integer(-2),sp.Integer(1)]
    s=lambda j:sum(sp.Rational(U[k%N],k) for k in range(1,N*j+1))
    R=sum(vec[i]/(z-i) for i in range(3))
    T=sum(vec[i]*s(i)/(z-i) for i in range(3))
    trial=sp.cancel(T/R)
    assert sp.cancel(trial.subs(z,z+1)-trial-g)!=0
    return {"integer_orbit_sums":sums,
            "forcing_nonzero_residues":[str(x) for x in residues],
            "finite_support_trial_difference_nonzero":True}


def interval_normalizations():
    ctx.prec=320
    records=[]
    for N,qs in [(3,[1]),(5,[1,-2]),(7,[1,-3,2]),(8,[1,-2]),
                 (12,[-7,17]),(15,[1,-2,3,-1]),(16,[1,-2,3,-1])]:
        inds=[a for a in range(1,(N+1)//2) if math.gcd(a,N)==1]
        r=len(inds)
        periods=[]
        for b in inds:
            theta=arb.pi()*2*b/N
            sinb=theta.sin()
            # The Fourier basis for the periodic coefficients.
            coeff=[sum((theta*a*k).sin()*q/sinb for a,q in zip(inds,qs))
                   for k in range(N)]
            xi=sum(coeff[k]*arb(2).zeta(arb(k)/N)/(N*N) for k in range(1,N))
            # Independent evaluation through Li_2 at the actual roots.
            rq=arb(0)
            for a,q in zip(inds,qs):
                root=acb(0,arb.pi()*2*a*b/N).exp()
                rq+=q*root.polylog(2).imag
            comparison=rq/sinb
            diff=xi-comparison
            assert diff.contains(0)
            assert abs(diff)<arb(2)**(-250)
            periods.append((b,xi))
        b,xi=max(periods,key=lambda t:float(abs(t[1]).mid()))
        norm=arb(sum(q*q for q in qs)).sqrt()
        lower=arb.pi()**2*arb(3).sqrt()*norm/(10*N*arb(r).sqrt())
        assert abs(xi)>=lower
        L=N*r
        Q=sum(abs(q) for q in qs)
        tail_bound=arb(Q)/L
        assert abs(xi)>tail_bound
        records.append({"N":N,"q":qs,"L":L,"selected_b":b,
                        "xi_interval":xi.str(25),
                        "tail_upper":tail_bound.str(25),
                        "strict_tail_margin":(abs(xi)-tail_bound).str(25),
                        "normalization_embeddings_checked":r})
    return records


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--output",type=Path,required=True)
    args=parser.parse_args()
    if args.output.exists():
        raise SystemExit("Output already exists; choose a new path.")
    result={
        "scope":"Finite identity checks only; the general proof is in REPORT_ZH.md.",
        "environment":{"python":sys.version,"sympy":sp.__version__,"python_flint":flint.__version__},
        "finite_moments":finite_identity_checks(),
        "schur":schur_checks(),
        "discrete_residues":residue_checks(),
        "interval_normalizations":interval_normalizations(),
        "passed":True,
    }
    args.output.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps({"passed":True,
        "finite_moments":result["finite_moments"]["counts"],
        "schur_updates":result["schur"]["rank_one_updates"],
        "normalization_embeddings":sum(x["normalization_embeddings_checked"]
                                     for x in result["interval_normalizations"])},ensure_ascii=False))
if __name__=="__main__":
    main()

