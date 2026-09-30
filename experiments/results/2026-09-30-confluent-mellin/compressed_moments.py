#!/usr/bin/env python3
"""Finite experiment for cyclotomic compression. Not an asymptotic height proof."""
from fractions import Fraction as F
from math import gcd,lcm
from functools import reduce
from pathlib import Path
import json,sys,argparse
import sympy as sp
import mpmath as mp
from verify import Field,POLYS,make_problem,denominator_norm
from mellin_filter import cheb_bound,mpf
if hasattr(sys,'set_int_max_str_digits'):sys.set_int_max_str_digits(200000)

def run(max_n=2):
    mp.mp.dps=160;out=[]
    for M,q in [(8,[1,-2]),(10,[1,-2]),(12,[1,-2]),(16,[1,-2,1,-1]),(30,[1,-2,1,-1])]:
        h=M//2;K=Field(POLYS[M],M);r=K.r
        u=[K.zero,K.one]
        for j in range(1,h-1):u.append(K.t*u[-1]-u[-2])
        for n in range(1,max_n+1):
            d=2*r*n
            mm={e:[sum((u[v]/(h*j+v)**e for v in range(1,h)),K.zero) for j in range(d+n)] for e in (1,2)}
            rows=[]
            for e in (1,2):
                for k in range(n):
                    for a in range(r):
                        row=[mm[e][i+k].c[a] for i in range(d+1)]
                        den=lcm(*(x.denominator for x in row));ints=[int(x*den) for x in row]
                        g=reduce(gcd,ints) or 1
                        rows.append([x//g for x in ints])
            T=sp.Matrix(rows);null=T.nullspace()
            assert null
            # Prefer a basis vector with nonzero evaluation at -1; if none exists,
            # mark that normalization fails rather than silently divide by zero.
            vec=next((v for v in null if sum((-1)**j*v[j] for j in range(d+1))!=0),None)
            if vec is None:
                out.append(dict(M=M,n=n,degree=d,status='all_nullspace_vectors_vanish_at_minus_one',nullity=len(null)));continue
            den=lcm(*(int(x.q) for x in vec));c=[int(x*den) for x in vec];g=reduce(gcd,c);c=[x//g for x in c]
            qm=sum((-1)**j*cj for j,cj in enumerate(c))
            if qm<0:c=[-x for x in c];qm=-qm
            assert T*sp.Matrix(c)==sp.zeros(T.rows,1)
            bound=cheb_bound(c)/qm
            K2,inds,R,b,xis=make_problem(M,q,2*d+r+2)
            for jstar in range(d+r+1):
                ell=sum((ci*b[i+jstar] for i,ci in enumerate(c)),K2.zero)
                aux=-ell/(((-1)**jstar)*qm)
                if aux:break
            assert aux
            Nd=denominator_norm(aux);C=M*sum(map(abs,q));delta=C*bound;cert=Nd*delta*(C+delta)**(r-1)
            err=abs(xis[0]-aux.values()[0]);assert err<=mpf(delta)*(1+mp.mpf('1e-120'))
            row=dict(M=M,q=q,n=n,degree=d,status='ok',nullity=len(null),integer_coefficients=[str(x) for x in c],p_minus_one=str(qm),
                chosen_auxiliary_shift=jstar,auxiliary=aux.serial(),denominator_norm=str(Nd),delta_certificate=str(delta),net_certificate=str(cert),
                log_den=float(mp.log(Nd)),log_delta=float(mp.log(mpf(delta))),log_net=float(mp.log(mpf(cert))),log_actual_error=float(mp.log(err)))
            out.append(row)
            print('M=%2d n=%d d=%2d logden=%9.3f logdelta=%8.3f logerr=%8.3f lognet=%9.3f'%(M,n,d,row['log_den'],row['log_delta'],row['log_actual_error'],row['log_net']),flush=True)
    return dict(note='Exact finite compressed moment systems. No all-order nonvanishing normalization, height or convergence theorem is claimed for these directly solved systems.',precision_decimal=mp.mp.dps,results=out)

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--max-n',type=int,default=2);ap.add_argument('--output',default='compressed_results.json');a=ap.parse_args()
    if not 1<=a.max_n<=4:ap.error('--max-n must be 1..4')
    Path(a.output).write_text(json.dumps(run(a.max_n),ensure_ascii=False,indent=2),encoding='utf-8')
