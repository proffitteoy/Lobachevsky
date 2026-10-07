"""Re-evaluate saved integer directions; no floating-point solve is trusted."""
from __future__ import annotations
import json
from pathlib import Path
from fractions import Fraction
from rigorous_clausen import BITS, SCALE, Interval, clausen, smoke_test
from math import gcd


def main()->None:
    folder=Path(__file__).resolve().parent
    data=json.loads((folder/'regulator_direction_certificates.json').read_text())
    assert data['precision_bits']==BITS
    count=0
    for record in data['records']:
        N=record['N'];I=[a for a in range(1,N) if 2*a<N and gcd(a,N)==1]
        r=len(I);q=record['q'];target=record['target']
        assert len(q)==r and any(q) and all(isinstance(k,int) for k in q)
        vals=[]
        for b in I:
            v=sum((clausen(a*b,N)*k for a,k in zip(I,q)),Interval.rational(0))
            vals.append(v)
        assert [v.json() for v in vals]==record['volume_coordinates']
        for j,v in enumerate(vals):
            assert (v-target[j]).abs_upper_int()<r*SCALE
            count+=1
        if record['type']=='orthant':
            for s,v in zip(record['sign_pattern'],vals):
                assert (s*v).lo>0
                count+=1
        elif record['type']=='hyperplane_approach':
            T=record['T'];side=record['side']
            assert (side*vals[0]).lo>SCALE
            assert vals[0].abs_upper_int()<(2*r+1)*SCALE
            assert vals[1].lo>(T-r)*SCALE
            bound=Fraction(vals[0].abs_upper_int(),vals[1].lo)
            assert [str(bound.numerator),str(bound.denominator)]==record['ratio_upper_fraction']
            count+=3
        else:
            raise ValueError('unknown certificate type')
    assert count==data['strict_interval_checks']
    result={'status':'passed','saved_vectors_recomputed':len(data['records']),
            'strict_interval_checks':count,'integer_arithmetic_checks':smoke_test()['rational_operation_containment_checks'],
            'not_claimed':'general Milnor conjecture / single-coordinate lower bound'}
    (folder/'REPLAY.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))

if __name__=='__main__':
    main()
