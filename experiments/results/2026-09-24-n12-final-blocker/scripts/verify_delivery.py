#!/usr/bin/env python3
"""Read-only verification of saved projected certificates and theory constants.
The Taylor check here uses the separate original convolution implementation,
rather than the multinomial routine used by the generator.
"""
from fractions import Fraction as F
from pathlib import Path
import json,math,sys
from shared_parameter import series
from certify_restored import (root_interval,sup_bounds,target_intervals,
                              scaled_interval,mod_mu,h_coefficients)
if not __debug__: raise RuntimeError('Run without -O.')
if hasattr(sys,'set_int_max_str_digits'):sys.set_int_max_str_digits(0)
ROOT=Path(__file__).resolve().parent.parent

def dec(z):return F(int(z['numerator']),int(z['denominator']))

def main():
    r=F(21,20);xs=[12*r*(1+r*r),F(81,2)*r**3*(1+r*r)]
    assert xs==[F(52983,2000),F(630868581,6400000)]
    assert max(xs)<108
    dr=(r+1/r)/2
    hs=[]
    for x,a,b in [(xs[0],7+3*dr,2+dr),(xs[1],81+51*dr,27+16*dr)]:
        hs.append(a*x/(12*(1-x/108)**2)+b*x/(12*(1-x/108)))
    assert hs[0]<48 and hs[1]<146436 and max(hs)<200000
    assert F(1,r-F(27,100))*(F(1,F(37,10)-r)+F(3,10))<1
    assert 126*200000+15417<26000000
    assert 10+4*26000000<105000000
    Ss=target_intervals();assert -F(2064,1000)<Ss[0][0]<Ss[0][1]<-F(2063,1000)
    assert -F(1944,1000)<Ss[1][0]<Ss[1][1]<-F(1943,1000)
    rad2=root_interval(2,40);rad3=root_interval(3,40)
    H=sup_bounds(F(1),rad2)
    data=json.loads((ROOT/'results/projected_typei_certificates.json').read_text())
    n=0
    for case in data['cases']:
        m=case['m'];d=case['d'];s=series(m-1)
        assert s==h_coefficients(m)
        cs=case['candidates']
        assert int(cs[0]['a'])*int(cs[1]['b'])-int(cs[1]['a'])*int(cs[0]['b'])==case['determinant']
        assert abs(case['determinant'])==1
        for c in cs:
            a,b,g=int(c['a']),int(c['b']),int(c['g']);U=list(map(int,c['U0']))
            assert math.gcd(a,b)==1 and g>0 and len(U)==m and d==m+1
            P=[0]*(d+1)
            for k,x in enumerate(U):P[k]+=x;P[k+1]-=4*x;P[k+2]+=x
            assert mod_mu(P)==(0,0)
            assert all(F(P[k])+g*(a*s[0][k]+b*s[1][k])==0 for k in range(m))
            MW=F(sum(abs(x) for x in P),g)+H[0]*abs(a)+H[1]*abs(b)
            bound=MW*(2-rad3[0])**m
            assert bound==dec(c['bound_upper'])
            assert bound<F(c['bound_display_upper'])
            la,ua=scaled_interval(a,Ss[0]);lb,ub=scaled_interval(b,Ss[1]);lo,hi=la+lb,ua+ub
            assert (lo,hi)==(dec(c['form_lower']),dec(c['form_upper']))
            assert lo<hi and (lo>0 or hi<0)
            assert max(abs(lo),abs(hi))<bound
            # A stronger finite check than the large universal constant requires.
            assert m%2==0 and bound<105000000*(2-rad3[1])**(m//2)
            n+=1
    print('PASS: explicit analytic constants; two independent Taylor generators;',n,'saved projected forms; five unimodular pairs.')
    print('STATUS: no all-order real-nonvanishing proof and no N12 irrationality proof.')
if __name__=='__main__':main()
