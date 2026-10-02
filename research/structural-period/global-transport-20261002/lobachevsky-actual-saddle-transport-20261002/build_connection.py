#!/usr/bin/env python3
"""Exact actual homogeneous ray companion and saddle Frobenius data.
No replacement/toy system. d is an input, never silently replaced by 2.
"""
from pathlib import Path
import sympy as s, json, argparse
ROOT=Path(__file__).resolve().parent
k,z,t=s.symbols('k z t')
Ainf=s.Matrix([[2135104,26151808,17177664],[8588832,105201088,69095968],[34547984,423164640,277941008]])
A1zero=s.Matrix([[1544048,-36063968,-60998544],[5902104,-148866608,-247840360],[22304208,-616399968,-1008509040]])
char=s.Symbol('lam')**3-385277200*s.Symbol('lam')**2+707092545536*s.Symbol('lam')-17592186044416

def exact_transfer(d):
    assert isinstance(d,int) and d>=2
    dat=json.loads((ROOT/'exact_transfer.json').read_text())
    A0=s.Matrix([[s.sympify(e,locals={'k':k}) for e in row] for row in dat['A0']])
    A=(A0*((k+1)/(k+2))**(2*d)).applyfunc(s.cancel)
    Q=s.lcm([s.denom(e) for e in A]);Q=s.Poly(Q,k).monic().as_expr()
    H=s.degree(Q,k)
    P=(Q*A).applyfunc(s.cancel)
    assert all(s.denom(e)==1 for e in P)
    assert H==max(21,2*d+5)
    return Q,P,int(H)

def theta_coefficients(d):
    Q,P,H=exact_transfer(d)
    qs=s.Poly(Q.subs(k,k-1),k)
    Cp=[qs.nth(j)*s.eye(3) for j in range(H+1)]
    Pp=[P.applyfunc(lambda e:s.Poly(e,k).nth(j)) for j in range(H+1)]
    assert Cp[H]==s.eye(3) and Pp[H]==Ainf
    return Cp,Pp,H

def first_order_matrix(d):
    """W=(U,theta U,...,theta^(H-1)U), dW/dz=D(z)W."""
    Cp,Pp,H=theta_coefficients(d)
    C=[Cp[j]-z*Pp[j] for j in range(H+1)]
    D=s.zeros(3*H)
    for j in range(H-1):D[3*j:3*j+3,3*j+3:3*j+6]=s.eye(3)/z
    leadinv=(s.eye(3)-z*Ainf).inv()
    for j in range(H):D[-3:,3*j:3*j+3]=(-leadinv*C[j]/z).applyfunc(s.cancel)
    return D

def export(d):
    Cp,Pp,H=theta_coefficients(d)
    out={'d':d,'dimension':3*H,'order':H,'residue_eigenvalue':2*d+3-H,
         'state':'(U,theta U,...,theta^(H-1) U)',
         'equation':'dW/dz=D(z)W; superdiagonal blocks I3/z; bottom block j = -(I3-z*Ainf)^(-1)*(q_j*I3-z*P_j)/z',
         'q_coefficients':[str(C[0,0]) for C in Cp],
         'P_coefficients':[[[str(v) for v in C.row(i)] for i in range(3)] for C in Pp],
         'Ainf':[[int(v) for v in Ainf.row(i)] for i in range(3)]}
    (ROOT/f'companion_d{d}.json').write_text(json.dumps(out,indent=2))
    return out
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--d',type=int,required=True);args=p.parse_args()
    out=export(args.d)
    print(json.dumps({k:out[k] for k in ('d','dimension','order','residue_eigenvalue')},indent=2))
