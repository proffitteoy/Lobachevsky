#!/usr/bin/env python3
"""Rigorous, cancellation-preserving local Bernstein integral bounds.
Logs at rational endpoints are enclosed by an exact atanh series.
"""
from fractions import Fraction as F
from pathlib import Path
from functools import lru_cache
import math,json,argparse
import sympy as sp
import cancellation_refinement as cr
HERE=Path(__file__).resolve().parent

def iadd(a,b):return(a[0]+b[0],a[1]+b[1])
def iscale(a,c):return (a[0]*c,a[1]*c) if c>=0 else (a[1]*c,a[0]*c)

@lru_cache(None)
def log_between_one_two(x):
    assert 1<=x<=2
    z=(x-1)/(x+1);z2=z*z;p=z;total=F(0);terms=200
    for j in range(terms):total+=2*p/(2*j+1);p*=z2
    err=2*p/((2*terms+1)*(1-z2))
    return total,total+err

@lru_cache(None)
def log_interval(x):
    if x<=0:raise ValueError('log input must be positive')
    e=0;y=x
    while y<1:y*=2;e-=1
    while y>2:y/=2;e+=1
    return iadd(log_between_one_two(y),iscale(log_between_one_two(F(2)),e))

def pmul(a,b):
    c=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    return c

def linear_power(a,b,n):return [F(math.comb(n,j))*a**(n-j)*b**j for j in range(n+1)]

def anti_eval(poly,t):
    if not t:return (F(0),F(0))
    A=sum((c*t**(j+1)/(j+1) for j,c in enumerate(poly)),F(0))
    B=sum((c*t**(j+1)/((j+1)**2) for j,c in enumerate(poly)),F(0))
    return iadd((B,B),iscale(log_interval(t),-A))

@lru_cache(None)
def positive_moments(k,m,d,a,b):
    out=[];h=b-a
    common=[F(0)]*(k-1)+linear_power(F(1),F(-1),m)
    for j in range(d+1):
        p=pmul(pmul(common,linear_power(-a,F(1),j)),linear_power(b,F(-1),d-j))
        p=[x*math.comb(d,j)/h**d for x in p]
        vb=anti_eval(p,b);va=anti_eval(p,a)
        lo,hi=vb[0]-va[1],vb[1]-va[0]
        assert hi>0
        assert lo>0, 'Moment enclosure lost precision'
        out.append(hi)
    return tuple(out)

def half_split(rows):
    left=[rows[0]];right=[rows[-1]];cur=rows
    while len(cur)>1:
        cur=[[((x[0]+y[0])/2,(x[1]+y[1])/2) for x,y in zip(a,b)] for a,b in zip(cur,cur[1:])]
        left.append(cur[0]);right.append(cur[-1])
    return left,list(reversed(right))

def subdivided(field,data,level):
    model=cr.combine(field,data);parts=[model['iv']]
    for _ in range(level):
        nxt=[]
        for rows in parts:nxt.extend(half_split(rows))
        parts=nxt
    phi=[F(c) for c in reversed(field.phi.all_coeffs())];K=2**level
    iv=[];ws=[];lowers=[]
    for index,rows in enumerate(parts):
        a=F(index,K);b=F(index+1,K)
        lower=min(cr.bernstein_coeffs(cr.affine_poly(phi,a,b)))
        assert lower>0
        moments=positive_moments(model['k'],data['model']['m'],model['degree'],a,b)
        lowers.append(str(lower));iv.extend(rows);ws.extend(model['sin_upper']/(2*lower)*x for x in moments)
    return {'iv':iv,'weights':ws,'phi_piece_lower':lowers,'level':level,'piece_count':K,
            'degree':model['degree'],'log_terms':200}

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--level',type=int,default=3);ap.add_argument('--extended',action='store_true');args=ap.parse_args()
    mainrecs=json.loads((HERE/'CANCELLATION_CERTIFICATES.json').read_text())
    if args.extended: mainrecs+=json.loads((HERE/'EXTENDED_CERTIFICATES.json').read_text())
    outpath=HERE/f'SUBDIVIDED_LEVEL_{args.level}.json';records=json.loads(outpath.read_text()) if outpath.exists() else [];cache={}
    for rec in mainrecs:
        N,n,m=rec['N'],rec['n'],rec['m'];key=(N,n,m)
        if any((x['N'],x['n'],x['m'])==key for x in records):continue
        p=(HERE/'extension_inputs'/rec['source_file']) if 'source_file' in rec else (cr.BASE/'results'/f'N{N}_n{n}_m{m}.json')
        data=json.loads(p.read_text());field=cache.setdefault(N,cr.RealCyclotomic(N));model=subdivided(field,data,args.level)
        baseline=cr.score(rec['best_combined']['rows'],model)
        fresh,trials=cr.choose_lattice(model,sp.eye(field.r).tolist())
        best=min([baseline,fresh],key=lambda c:F(c['score']))
        item={'N':N,'n':n,'m':m,'r':field.r,'level':args.level,'piece_count':model['piece_count'],
              'log_atanh_terms':200,'phi_piece_lower':model['phi_piece_lower'],
              'pre_subdivision_score':rec['best_combined']['score'],'same_rows':baseline,
              'best_certificate':best,'selection_trials':trials,'source_file':str(p.name),
              'status':'exact rational enclosures; lattice selection heuristic; no limiting assertion'}
        records.append(item);outpath.write_text(json.dumps(records,indent=2),encoding='utf-8')
        print(N,n,m,'old',float(F(rec['best_combined']['score'])),'split',baseline['score_diagnostic'],'best',best['score_diagnostic'],flush=True)
if __name__=='__main__':main()
