"""Finite-field checks of the *formal* quotient, never value independence.
No network access. Python >=3.10. Standard library only.
"""
from __future__ import annotations
from math import prod
from typing import Iterator
import json, time
from pathlib import Path

def prime_factors(n: int) -> list[int]:
    out = []; p = 2
    while p*p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0: n //= p
        p += 1 if p == 2 else 2
    if n > 1: out.append(n)
    return out

def phi(n: int) -> int:
    a = n
    for p in prime_factors(n): a = a//p*(p-1)
    return a

def add(row: dict[int,int], a: int, v: int, n: int, low: int = 0) -> None:
    a %= n
    if a == 0 or 2*a == n: return
    if 2*a > n: a = n-a; v = -v
    if a <= low: return
    value = row.get(a,0) + v
    if value: row[a] = value
    else: row.pop(a,None)

def relations(n: int, low: int = 0) -> Iterator[dict[int,int]]:
    for p in prime_factors(n):
        m = n//p
        # R(-a)=-R(a), R(0)=0, and R(m/2)=0 when m is even.
        for a in range(1,(m-1)//2+1):
            row = {}
            add(row,p*a,1,n,low)
            for j in range(p): add(row,a+j*m,-p,n,low)
            yield row

def rank_mod(rows: Iterator[dict[int,int]], modulus: int = 1000000007,
             target: int | None = None) -> int:
    pivots: dict[int,dict[int,int]] = {}
    for raw in rows:
        row = {j:x%modulus for j,x in raw.items() if x%modulus}
        while row:
            j = max(row)
            if j not in pivots:
                iv = pow(row[j],-1,modulus)
                pivots[j] = {k:v*iv%modulus for k,v in row.items()}
                break
            scale = row[j]
            for k,v in pivots[j].items():
                x = (row.get(k,0)-scale*v)%modulus
                if x: row[k] = x
                else: row.pop(k,None)
        if target is not None and len(pivots)==target: return target
    return len(pivots)

def prime_power_block(n: int) -> dict:
    ps = prime_factors(n)
    if len(ps) != 1 or n < 3: raise ValueError('n must be a prime power >=3')
    p = ps[0]; d = phi(n)//2; m = n//p
    residual_bounds = []
    for a in range(1,(m-1)//2+1):
        row = {}
        add(row,p*a,1,n,d)
        for j in range(p): add(row,a+j*m,-p,n,d)
        h = d+a if p != 2 else m-a
        # Odd p: -p I + E. p=2: +2 I + E.
        diag = -p if p != 2 else p
        row[h] = row.get(h,0)-diag
        if not row[h]: row.pop(h)
        residual_bounds.append(sum(abs(v) for v in row.values()))
    assert all(x <= 1 for x in residual_bounds)
    assert len(residual_bounds) == (n-1)//2-d
    return {'N':n,'prime':p,'high_block_size':len(residual_bounds),
            'max_residual_row_l1':max(residual_bounds,default=0)}

if __name__ == '__main__':
    out = Path(__file__).with_name('structural_results.json')
    prime_power = [prime_power_block(n) for n in range(3,1001) if len(prime_factors(n)) == 1]
    # Beyond the user's previous N<=400 range; selected highly composite levels.
    candidates = [420,450,462,480,510,546,630,660,690,770,780,840,900,990,1020,
                  1050,1155,1260,1386,1470,1650,1890,2100,2310,2730,3003]
    composite=[]
    for n in candidates:
        t=time.monotonic(); d=phi(n)//2; target=(n-1)//2-d
        rank=rank_mod(relations(n,d),target=target)
        item={'N':n,'high_columns':target,'rank_mod_1000000007':rank,
              'full_column_rank':rank==target,'seconds':round(time.monotonic()-t,4)}
        composite.append(item); print(item,flush=True)
    data={'scope':'Formal rational quotient only; no claim about real value independence.',
          'prime_power_diagonal_dominance':prime_power,
          'selected_composite_contiguous_spanning_checks':composite}
    out.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
    print('Wrote',out)
