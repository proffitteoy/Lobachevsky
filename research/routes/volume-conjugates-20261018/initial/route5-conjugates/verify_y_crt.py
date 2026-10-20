"""Exact finite-field checks for the square-root extension, section 8."""

from math import gcd
from pathlib import Path
import json
import platform
from verify_crt import (
    primality, primitive_root, weights, product, noncentral, node, orientation
)


def midpoint(N, n, m, a, root, modulus):
    conductor = 2*n*N*m
    phase = (conductor//4)*m - (n//2)*a*m*m
    out = pow(root, phase % conductor, modulus)
    for k in range(1, m+1):
        out = out * (1-pow(root, n*a*(2*k-1) % conductor, modulus)) % modulus
    return out


def square_root_base(N, n, q, w, epsilon, root, modulus):
    M = 2*n*N
    sqrt2 = (pow(root, M//8, modulus) + pow(root, -M//8, modulus)) % modulus
    S = sum(a*qa for a, qa in q.items())
    C = pow(sqrt2, -S, modulus)
    for a, qa in q.items():
        C = C * pow(midpoint(N, n, 1, a, root, modulus), a*qa, modulus) % modulus
    Y = pow(C, w[-1], modulus)
    for a, qa in q.items():
        for r in range(1, n):
            Y = Y * pow(node(N, n, 1, a, r, root, modulus),
                        a*qa*w[r-1]//2, modulus) % modulus
    return pow(Y, epsilon, modulus)


def run_case(N, n, p, q):
    M, conductor = 2*n*N, 2*n*N*p
    assert p % M == 1 and primality(p)
    w = weights(n)
    epsilon, _ = orientation(N, n, q, w)
    EM = {a: epsilon*a*qa*w[-1] for a, qa in q.items()}
    EF = {(a, r): epsilon*a*qa*w[r-1]//2
          for a, qa in q.items() for r in range(1,n)}
    exponent_sets = {r: noncentral(n,r,p) for r in range(1,n)}
    odd_set = [2*k-1 for k in range(1,p+1) if 2*k-1 != p]
    c = 1
    while not primality(c*conductor+1):
        c += 1
    ell = c*conductor+1
    root = pow(primitive_root(ell),c,ell)
    eta, rho = pow(root,p,ell), pow(root,M,ell)
    d = (1-p)//M
    Y0 = square_root_base(N,n,q,w,epsilon,eta,ell)
    mid_base = {a: midpoint(N,n,1,a,eta,ell) for a in q}
    sqrt2 = (pow(eta,M//8,ell)+pow(eta,-M//8,ell)) % ell
    S = sum(a*qa for a,qa in q.items())
    bvalues = [1+M*j for j in range(p) if (1+M*j)%p]
    norm_v = {a:1 for a in q}
    norm_Y = norm_B = 1
    norm_minus = norm_minus_num = norm_plus = norm_plus_num = 1
    midpoint_checks = crt_checks = 0
    for b in bvalues:
        rootb = pow(root,b,ell)
        A = B = 1
        Cdirect = pow(sqrt2,-S,ell)
        for a,exp in EM.items():
            vm = product((1-pow(rootb,n*a*t % conductor,ell) for t in odd_set),ell)
            pm = midpoint(N,n,p,a,rootb,ell)
            assert pm*pow(mid_base[a],-1,ell)%ell == vm
            Cdirect = Cdirect*pow(pm,a*q[a],ell)%ell
            norm_v[a] = norm_v[a]*vm%ell
            midpoint_checks += 1
            if b in bvalues[:3]:
                x = pow(rho,b%p,ell)
                hp = product((1-pow(eta,n*a*t % M,ell)*pow(x,(d*n*a*t)%p,ell)
                              for t in odd_set),ell)
                assert hp == vm
                crt_checks += 1
            if exp >= 0:
                A = A*pow(vm,exp,ell)%ell
            else:
                B = B*pow(vm,-exp,ell)%ell
        Ydirect = pow(Cdirect,w[-1],ell)
        for (a,r),exp in EF.items():
            unit = product((1-pow(rootb,a*t % conductor,ell)
                            for t in exponent_sets[r]),ell)
            Ydirect = Ydirect*pow(node(N,n,p,a,r,rootb,ell),
                                  a*q[a]*w[r-1]//2,ell)%ell
            if exp >= 0:
                A = A*pow(unit,exp,ell)%ell
            else:
                B = B*pow(unit,-exp,ell)%ell
        Ydirect = pow(Ydirect,epsilon,ell)
        Y = Y0*A*pow(B,-1,ell)%ell
        assert Y == Ydirect
        norm_Y = norm_Y*Y%ell
        norm_B = norm_B*B%ell
        norm_minus = norm_minus*(Y-1)%ell
        norm_plus = norm_plus*(Y+1)%ell
        norm_minus_num = norm_minus_num*(Y0*A-B)%ell
        norm_plus_num = norm_plus_num*(Y0*A+B)%ell
    assert all(v==1 for v in norm_v.values())
    assert norm_Y == pow(Y0,p-1,ell)
    assert norm_B == 1
    assert norm_minus == norm_minus_num and norm_plus == norm_plus_num
    eta_p = pow(primitive_root(p),(p-1)//M,p)
    H1_checks = admissible = excluded = 0
    for c in range(1,M):
        if gcd(c,M)!=1:
            continue
        etac = pow(eta_p,c,p)
        Y0c = square_root_base(N,n,q,w,epsilon,etac,p)
        A1 = B1 = 1
        for a,exp in EM.items():
            H1 = product((1-pow(etac,n*a*t % M,p) for t in odd_set),p)
            assert H1 == pow(2,(p-1)//N,p)
            H1_checks += 1
            if exp >= 0:
                A1 = A1*pow(H1,exp,p)%p
            else:
                B1 = B1*pow(H1,-exp,p)%p
        for (a,r),exp in EF.items():
            U1 = product((1-pow(etac,a*t % M,p) for t in exponent_sets[r]),p)
            if exp >= 0:
                A1 = A1*pow(U1,exp,p)%p
            else:
                B1 = B1*pow(U1,-exp,p)%p
        if pow(Y0c,N,p)!=1:
            assert pow((Y0c*A1-B1)%p,p-1,p)==1
            assert pow((Y0c*A1+B1)%p,p-1,p)==1
            admissible += 1
        else:
            excluded += 1
    return {"N":N,"n":n,"p":p,"q":q,"test_prime":ell,
            "relative_embeddings":len(bvalues),
            "exact_midpoint_phase_and_unit_checks":midpoint_checks,
            "exact_midpoint_CRT_checks":crt_checks,
            "exact_H_at_one_checks":H1_checks,
            "admissible_base_residues":admissible,
            "base_residues_outside_sufficient_condition":excluded,
            "signed_square_root_and_both_difference_norms":"passed",
            "absolute_integer_norm_computed":False}


def main():
    cases = [(4,2,17,{1:1}),(6,2,73,{1:-1}),
             (10,2,41,{1:1,3:-1}),(12,2,97,{1:1,5:-1}),
             (12,4,193,{1:1,5:-1})]
    result = {"python":platform.python_version(),"precision":"exact finite fields",
              "cases":[run_case(*case) for case in cases],
              "volume_zero_assumed_in_tests":False}
    path = Path(__file__).with_name("crt-square-root-results.json")
    if path.exists():
        raise FileExistsError(path)
    path.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps(result,ensure_ascii=False,indent=2))


if __name__=="__main__":
    main()
