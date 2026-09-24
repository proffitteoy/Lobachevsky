#!/usr/bin/env python3
"""Non-LLL search of exact unit-projection gcds; archimedean values are diagnostics.
The interval used includes every unit exponent improving the initial majorant,
up to numerical endpoint computation padded by 3 integers. No rigorous global
minimum certificate is claimed; the range theorem is proved in the report.
"""
from pathlib import Path
import json, math, sys
import mpmath as mp
import graft_experiments as g

def logadd(a,b):
    if a<b:a,b=b,a
    return a+mp.log1p(mp.exp(b-a))

def scan(row):
    n=row['n1'];w=[tuple(map(int,r)) for r in row['primitive_pair']]
    H=tuple(g.F(x) for x in row['H']);rs=[tuple(g.F(x) for x in r) for r in row['exact_R']]
    delta=int(row['primitive_delta']);D=abs(delta)
    with mp.workdps(max(250,row['diagnostic_dps']+80)):
        ss=g.constants(mp.mp.dps-30)
        eps=sum(abs(s-g.embed(r)) for s,r in zip(ss,rs));cp=sum(abs(g.embed(r,True)) for r in rs)
        M=max(abs(s) for s in ss);lc=mp.log(M/(2*mp.sqrt(3)));le=mp.log(2+mp.sqrt(3))
        la=mp.log(abs(g.embed(H))*eps);lb=mp.log(abs(g.embed(H,True))*cp)
        k0=int(row['balanced_unit_exponent'])
        base=logadd(la+k0*le,lb-k0*le)+lc
        lo=int(mp.floor((lc+lb-mp.log(D)-base)/le))-3
        hi=int(mp.ceil((mp.log(D)+base-lc-la)/le))+3
        unit=g.powk(g.k(2,1),lo)
        vv=[tuple(int(c) for c in g.mul(unit,x)) for x in w]
        best=[];last_gcd=None;max3=0
        laf,lbf,lef,lcf=map(float,(la,lb,le,lc))
        for j in range(lo,hi+1):
            d=math.gcd(vv[0][1],vv[1][1]);assert d and D%d==0
            if last_gcd is not None:assert math.gcd(last_gcd,d)==1
            last_gcd=d;max3=max(max3,g.vp(d))
            v1,v2=laf+j*lef,lbf-j*lef
            val=max(v1,v2)+math.log1p(math.exp(-abs(v1-v2)))+lcf-math.log(d)
            q=(vv[1][1]//d,-vv[0][1]//d)
            if len(best)<2 or val<best[-1][0]:
                best.append((val,j,d,q));best.sort(key=lambda x:x[0]);best=best[:2]
            vv=[(2*a+3*b,a+2*b) for a,b in vv]
        a,b=best;assert a[3][0]*b[3][1]-a[3][1]*b[3][0]!=0
        out={'family':row['family'],'n1':n,'n2':row['n2'],'scan_lo':lo,'scan_hi':hi,
             'max_v3_target_gcd_in_scan':max3,
             'best_two':[{'k':j,'gcd':str(d),'log_upper_over_n1':float(v/n),
                          'log_actual_over_n1':float(mp.log(abs(q[0]*ss[0]+q[1]*ss[1]))/n),
                          'primitive_target':list(map(str,q))} for v,j,d,q in best]}
        return out

def main():
    sys.set_int_max_str_digits(0)
    out=Path(__file__).resolve().parents[1]/'results'
    rows=json.loads((out/'structured_families.json').read_text());res=[]
    for r in rows:
        v=scan(r);res.append(v)
        print(v['family'],v['n1'],v['n2'],[round(x['log_upper_over_n1'],6) for x in v['best_two']],flush=True)
        (out/'primitive_projection_scan.json').write_text(json.dumps(res,indent=2))
    print('Done. All integer gcd/determinant assertions passed; real sizes are diagnostics.',flush=True)
if __name__=='__main__':main()
