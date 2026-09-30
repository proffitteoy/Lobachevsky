#!/usr/bin/env python3
"""Finite automata for A_m modulo p. No result about b_m's full denominator.
A_m = CT L(x)^m, L=x^-3(1+x)^4(x+2)^3.
States are Laurent polynomials Q with exponents -3,...,4 modulo p.
T_d(Q)=Cartier_p(L^d Q). Digits are read least-significant first.
Python >=3.10; standard library only. Outputs are exact integers.
"""
from __future__ import annotations
import argparse, json, csv
from pathlib import Path
from math import comb, isqrt

LOW, HIGH = -3, 4
L = dict(zip(range(LOW,HIGH+1),(8,44,102,129,96,42,10,1)))

def mul(a: dict[int,int], b: dict[int,int], p: int) -> dict[int,int]:
    c: dict[int,int] = {}
    for i,x in a.items():
        for j,y in b.items(): c[i+j]=(c.get(i+j,0)+x*y)%p
    return {i:x for i,x in c.items() if x}

def state_dict(q: tuple[int,...]) -> dict[int,int]:
    return {LOW+i:x for i,x in enumerate(q) if x}

def transition(q: tuple[int,...], power: dict[int,int], p: int) -> tuple[int,...]:
    z=mul(state_dict(q),power,p)
    w={i//p:x for i,x in z.items() if i%p==0}
    assert all(LOW<=i<=HIGH for i in w)
    return tuple(w.get(i,0) for i in range(LOW,HIGH+1))

def build(p: int, max_states: int=200000) -> dict:
    if p<2 or any(p%d==0 for d in range(2,isqrt(p)+1)):
        raise ValueError('p must be prime')
    powers=[{0:1}]
    for _ in range(1,p): powers.append(mul(powers[-1],L,p))
    start=tuple(int(i==0) for i in range(LOW,HIGH+1))
    states=[start]; ids={start:0}; edges=[]
    index=0
    while index<len(states):
        out=[]
        for d in range(p):
            nxt=transition(states[index],powers[d],p)
            if nxt not in ids:
                if len(states)>=max_states:
                    raise RuntimeError(f'state cap exceeded at p={p}; no certificate emitted')
                ids[nxt]=len(states); states.append(nxt)
            out.append(ids[nxt])
        edges.append(out); index+=1
    outputs=[q[-LOW] for q in states]
    # Exact closure plus transition re-check: not a finite n extrapolation.
    for i,q in enumerate(states):
        for d in range(p):
            assert states[edges[i][d]]==transition(q,powers[d],p)
    return {'prime':p,'exponents':list(range(LOW,HIGH+1)),
            'initial_state':0,'states':[list(q) for q in states],
            'transitions_lsd_first':edges,'outputs':outputs,
            'all_transition_identities_checked':True}

def evaluate(machine: dict, n: int) -> int:
    if n<0: raise ValueError('n must be nonnegative')
    state=0; p=machine['prime']
    while n:
        n,d=divmod(n,p);state=machine['transitions_lsd_first'][state][d]
    return machine['outputs'][state]

def A(n: int) -> int:
    return sum(comb(3*n,j)*comb(4*n+j,3*n) for j in range(3*n+1))

def main() -> None:
    parser=argparse.ArgumentParser()
    parser.add_argument('--primes',type=int,nargs='+',default=[2,3,5,7,11])
    parser.add_argument('--check-through',type=int,default=120)
    parser.add_argument('--out',type=Path,default=Path('.'))
    args=parser.parse_args();args.out.mkdir(parents=True,exist_ok=True)
    exact=[A(n) for n in range(args.check_through+1)]
    summary=[]
    for p in args.primes:
        machine=build(p)
        assert all(evaluate(machine,n)==x%p for n,x in enumerate(exact))
        (args.out/f'normalizer_mod_{p}.json').write_text(json.dumps(machine,indent=2),encoding='utf-8')
        item={'p':p,'reachable_states':len(machine['states']),
              'transitions':p*len(machine['states']),
              'finite_check_n_min':0,'finite_check_n_max':args.check_through,
              'finite_checks_pass':True,'transition_closure_pass':True,
              'all_outputs_one':all(x==1 for x in machine['outputs'])}
        summary.append(item);print(json.dumps(item),flush=True)
    with (args.out/'automata_summary.csv').open('w',newline='',encoding='utf-8') as f:
        writer=csv.DictWriter(f,fieldnames=list(summary[0]));writer.writeheader();writer.writerows(summary)

if __name__=='__main__':main()
