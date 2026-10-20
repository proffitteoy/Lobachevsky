#!/usr/bin/env python3
"""Independent oracle for scan_first_band_t1.py on small exact input."""
import sys, math, json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from scan_first_band_t1 import tails, run, sieve, phi


def main():
    tests=0
    for m in range(1,26):
        W=tails(m)
        for j in range(3*m+2):
            direct=sum(math.comb(3*m,k)*math.comb(4*m+k,3*m) for k in range(j,3*m+1))
            assert W[j]==direct, (m,j)
            tests+=1
    small=run(8,20,20,0)
    assert small['cases']==3579
    assert small['p_divides']==18
    assert small['p2_divides']==0
    # Test strict bounds and original M=12,m=1 prime case from direct formula
    for M in (8,10,12,14,16,18,20):
        h=M//2;r=phi(M)//2
        for m in range(1,10):
            T=4*h*m+r;W=tails(m)
            for p in sieve(T):
                if 2*p<=T or p>T or M%p==0: continue
                j=max(0,(p-r+h-1)//h-m)
                direct=sum(math.comb(3*m,k)*math.comb(4*m+k,3*m) for k in range(j,3*m+1))
                assert W[j]%p**2 == direct%p**2
                tests+=1
    return {'status':'passed','independent_exact_checks':tests,
            'small_scan':{'cases':small['cases'],'p_divides':small['p_divides'],'p2_divides':small['p2_divides']},
            'scope':'m<=25 direct binomial exact tails; separate direct p² residue checks; small t=1 full scan M<=20 m<=20'}

if __name__=='__main__':
    result=main();Path(__file__).with_name('verify_t1_scan_results.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result))
