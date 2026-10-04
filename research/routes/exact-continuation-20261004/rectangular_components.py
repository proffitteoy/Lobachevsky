#!/usr/bin/env python3
"""Exact kernel of the two-channel rectangular stencil for every modulus."""
from __future__ import annotations
from fractions import Fraction as F
from math import gcd
import argparse, json


def components(m: int):
    if m < 1:
        raise ValueError('m must be positive')
    kinds = []
    for b in range(m):
        u = gcd(4*b+1, m) == 1
        v = gcd(4*b+3, m) == 1
        kinds.append('A' if u and v else ('1' if u else ('3' if v else 'D')))
    deleted = [b for b,c in enumerate(kinds) if c == 'D']
    # An anchored edge exists for every m, by CRT. With no deletion it kills all d.
    if not deleted:
        return kinds, []
    result = []
    for cut in deleted:
        nodes = [(cut+1) % m]
        edges = []
        u = (cut+1) % m
        while kinds[u] != 'D':
            edges.append(u)
            u = (u+1) % m
            nodes.append(u)
        if any(kinds[e] == 'A' for e in edges):
            continue
        vals = [F(1)]
        for e in edges:
            vals.append(vals[-1] * (-3 if kinds[e] == '1' else -F(1,3)))
        result.append({'nodes': nodes, 'weights': vals, 'sum': sum(vals, F(0))})
    return kinds, result


def dimension(m: int) -> int:
    _, free = components(m)
    return 1 + len(free) - int(any(c['sum'] for c in free))


def valid(q) -> bool:
    m = len(q)
    return all((gcd(4*b+1,m) != 1 or q[(b+1)%m]+2*q[b]-3*q[(b-1)%m] == 0)
               and (gcd(4*b+3,m) != 1 or -3*q[(b+1)%m]+2*q[b]+q[(b-1)%m] == 0)
               for b in range(m))


def kernel_basis(m: int):
    _, cs = components(m)
    result = [[F(1)]*m]
    pivot = next((j for j,c in enumerate(cs) if c['sum']), None)
    for j in range(len(cs)):
        if j == pivot:
            continue
        amplitudes = {j:F(1)}
        if pivot is not None:
            amplitudes[pivot] = -cs[j]['sum']/cs[pivot]['sum']
        d = [F(0)]*m
        for i, amplitude in amplitudes.items():
            for b,w in zip(cs[i]['nodes'], cs[i]['weights']):
                d[b] = amplitude*w
        if sum(d) != 0:
            raise ArithmeticError('periodic gradient constraint failed')
        q = [F(0)]*m
        for b in range(1,m):
            q[b] = q[b-1]+d[b]
        if q[0]-q[-1] != d[0] or not valid(q):
            raise ArithmeticError('reconstructed kernel vector failed')
        result.append(q)
    return result


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', default='rectangular_certificate.json')
    ap.add_argument('--check-max', type=int, default=180)
    args = ap.parse_args()
    import sympy as sp
    checks = []
    for m in range(1,args.check_max+1):
        rows=[]
        for b in range(m):
            for slot, coefficients in ((1,(1,2,-3)), (3,(-3,2,1))):
                if gcd(4*b+slot,m) == 1:
                    row=[0]*m
                    for offset, coefficient in zip((1,0,-1), coefficients):
                        row[(b+offset)%m] += coefficient
                    rows.append(row)
        # Independent direct rational row reduction of the original q equations.
        rank=sp.polys.matrices.DomainMatrix.from_Matrix(sp.Matrix(rows)).convert_to(sp.QQ).rank()
        expected=dimension(m)
        if m-rank != expected:
            raise ArithmeticError((m,rank,expected))
        basis=kernel_basis(m)
        if len(basis) != expected or not all(valid(q) for q in basis):
            raise ArithmeticError('kernel construction failed')
        checks.append({'m':m, 'rank':rank, 'nullity':expected})
    _,cs=components(105)
    step=[int(b in (51,52,53)) for b in range(105)]
    assert valid(step) and dimension(105)==9
    repetitions=[]
    for m in (105,210,315,420,525,630,735,945,1050,1575):
        assert dimension(m)==9*(m//105)
        assert valid([step[b%105] for b in range(m)])
        repetitions.append({'m':m,'nullity':dimension(m)})
    output={'scope':'Auxiliary rectangular stencil only; not the corrected cotangent map or Milnor conjecture.',
        'components_105':[{'nodes':c['nodes'],'weights':list(map(str,c['weights'])),'sum':str(c['sum'])} for c in cs],
        'counterexample_105_support':[51,52,53], 'direct_QQ_rank_checks':checks,
        'repetition_checks':repetitions}
    with open(args.out,'w',encoding='utf-8') as f:json.dump(output,f,ensure_ascii=False,indent=2)
    print(f'{len(checks)} exact QQ rank checks passed; nullity(105)=9; 10 repetition checks passed.')

if __name__=='__main__':main()
