from fractions import Fraction as F
from math import comb,gcd,lcm,prod,log
from pathlib import Path
import json
from verify import phi,primes,nearest_multiple,rodrigues,old_error_bound,logf


def euler_interval(h,v,N=192):
    B=F(1,v); H=F(1,v); S=F(0)
    for j in range(N):
        if j:B*=F(h*j,v+h*j);H+=F(1,v+h*j)
        S+=B*H/2**(j+1)
    return S,S+F(1,v*v*2**N)


def power_error(M,d,kappa,intervals):
    h=M//2;r=phi(M)//2;B=h*d+r;T=2*h*d+r
    cs=[comb(B+h*j,h*j) for j in range(d+1)]
    weights=[comb(d,j)*cs[j]**kappa for j in range(d+1)]
    A=sum(weights); P=prod(p for p in primes(T) if p>B)
    delta=(1-A)%P;weights[0]+=delta;Ap=A+delta
    W=[0]*(d+2)
    for j in range(d,-1,-1):W[j]=W[j+1]+weights[j]
    coords=[F(0)]*h
    for k in range(1,T+1):
        J=max(0,(k-r+h-1)//h-d)
        block,v=divmod(k-1,h)
        coords[v]+=(-1)**block*F(W[J],Ap*k*k)
    lower=F(0);upper=F(0)
    for c,(lo,hi) in zip(coords,intervals):
        lo-=c;hi-=c
        lower+=max(F(0),lo,-hi);upper+=max(abs(lo),abs(hi))
    return dict(M=M,d=d,kappa=kappa,T=T,
                last_weight_fraction=float(F(weights[-1],Ap)),
                logA_per_d=log(Ap)/d,
                operator_error_lower=float(lower),operator_error_upper=float(upper)),lower,upper


def full_projection(M,m,kappa):
    h=M//2;r=phi(M)//2;L=4*m;T=h*L+r
    a,W,A=rodrigues(m)
    C0=lcm(*range(1,r+1))**2
    Ap=((A+C0-1)//C0)*C0
    delta=Ap-A
    Wp=W.copy();Wp[0]=Ap
    corr=F(delta,r)
    numerators=[0]*M
    for k in range(1,r+1):
        assert Ap%(k*k)==0
        numerators[k%M]+=Ap//(k*k)
    for ell in range(1,L+1):
        ks=list(range(h*(ell-1)+r+1,h*ell+r+1))
        modulus=lcm(*ks)**kappa
        Wp[ell]=nearest_multiple(W[ell],modulus)
        corr+=abs(Wp[ell]-W[ell])*sum((F(1,k*k) for k in ks),F(0))
        for k in ks:
            assert Wp[ell]%(k*k)==0
            numerators[k%M]+=Wp[ell]//(k*k)
    corr/=Ap
    # The entire result, for any integer-valued M-periodic sequence, has denominator dividing Ap.
    assert all((F(z,Ap).denominator and Ap%F(z,Ap).denominator==0) for z in numerators)
    old=old_error_bound(M,m,A)
    new=F(A,Ap)*old+corr
    ap=[Wp[ell]-Wp[ell+1] for ell in range(L+1)]
    return dict(M=M,m=m,kappa=kappa,T=T,logA_per_m=log(Ap)/m,
                certified_error_decay_per_m=-logf(new)/m,
                all_residue_denominators_divide_A=True,
                nonnegative_weights=all(x>=0 for x in ap),
                note='The A^r denominator-norm bound is an upper bound; no actual ideal norm or nonzero conclusion is inferred.')


def main():
    power_rows=[]; monotonic=0
    for M in (14,18,22,30,42):
        h=M//2
        intervals=[euler_interval(h,v) for v in range(1,h+1)]
        for d in (16,32,64):
            prevupper=None
            for kappa in (2,3,4):
                row,lo,hi=power_error(M,d,kappa,intervals)
                if prevupper is not None:
                    assert lo>prevupper
                    monotonic+=1
                prevupper=hi;power_rows.append(row)
                if d==32: print('power',row,flush=True)
    full_rows=[]
    for M in (14,18,22,30,42):
        for kappa in (2,3,4):
            row=full_projection(M,64,kappa)
            full_rows.append(row);print('full',row,flush=True)
    out=dict(power_rows=power_rows,certified_strict_error_increases=monotonic,
             full_projection_rows=full_rows,euler_terms=192,
             evidence='Power-family errors enclose the exact operator norm over all h-antiperiodic real sequences of unit sup norm. This is a larger space than the cyclotomic sine subspace. Full-projection errors are upper bounds, not exact errors or lower bounds.')
    Path(__file__).with_name('extra_results.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf-8')

if __name__=='__main__':main()
