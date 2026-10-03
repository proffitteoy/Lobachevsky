#!/usr/bin/env python3
"""Selected original-matrix checks; no imports of source construction/checkers.
Contains independent exact quadratic-field arithmetic.
No prime scan. Split prime ideals are checked separately, inert ones via their
faithful two-dimensional integral representation.
"""
from pathlib import Path
from fractions import Fraction as F
from math import lcm
import sys,json,hashlib
import sympy as sp
class Q:
    rad=2
    def __init__(self,a=0,b=0):
        if isinstance(a,Q): self.a,self.b=a.a,a.b
        else:self.a,self.b=F(a),F(b)
    def __add__(self,y):
        y=Q(y);return Q(self.a+y.a,self.b+y.b)
    __radd__=__add__
    def __neg__(self):return Q(-self.a,-self.b)
    def __sub__(self,y):return self+-Q(y)
    def __rsub__(self,y):return Q(y)+-self
    def __mul__(self,y):
        y=Q(y);return Q(self.a*y.a+self.rad*self.b*y.b,self.a*y.b+self.b*y.a)
    __rmul__=__mul__
    def __truediv__(self,y):
        y=Q(y);norm=y.a*y.a-self.rad*y.b*y.b
        assert norm
        return self*Q(y.a/norm,-y.b/norm)
    def __rtruediv__(self,y):return Q(y)/self
    def __eq__(self,y):
        y=Q(y);return self.a==y.a and self.b==y.b
    def __bool__(self):return bool(self.a or self.b)
    def conj(self):return Q(self.a,-self.b)
    def sign(self):
        a,b=self.a,self.b
        s=lambda v:(v>0)-(v<0)
        if not a:return s(b)
        if not b:return s(a)
        if s(a)==s(b):return s(a)
        c=a*a-self.rad*b*b
        return s(a) if c>0 else (s(b) if c<0 else 0)
    def ser(self):return [str(self.a),str(self.b)]

ROOT=Path(__file__).resolve().parents[1]
INPUTS=['ACTUAL_UPPER_HALF_TWO_LAYER_RECURSION_ZH.md','check_upper_band.py','check_upper_second_layer.py','check_upper_remainder.py','upper-band-first-layer-results.json','upper-band-second-layer-diagnostic.json','upper-band-remainder-results.json','published/ARITHMETIC_INTEGRATION_REPORT_ZH.md','published/experiments/results/2026-09-30-arithmetic-integration/algorithms.py','published/experiments/results/2026-09-30-pascal-mellin/core.py','published/experiments/results/2026-09-30-pascal-mellin/verify_mellin.py','check_existing_quotient_split.py','existing-quotient-input-certificate.json','existing-quotient-prime-split.json']
def hashes():return {name:hashlib.sha256((ROOT/name).read_bytes()).hexdigest()for name in INPUTS}
PIN=hashes()

def reconstruct(M,q,n):
    Q.rad={8:2,12:3}[M];t=sp.Symbol('t');z=sp.sqrt(Q.rad)
    P=lambda x:sp.Poly(x,t,extension=z)
    dm=P(1-z*t+t*t);dp=P(1+z*t+t*t);R=q[0]*dp+q[1]*dm;D=dm*dp
    assert R.gcd(D).degree()==0
    def cs(p):
        out=[]
        for v in reversed(p.all_coeffs()):
            v=sp.expand(v);b=v.coeff(z);a=sp.simplify(v-b*z)
            assert a.is_Rational and b.is_Rational
            out.append(Q(F(a),F(b)))
        return out
    inv=sp.invert(R,D);lam=lcm(*(x.denominator for v in cs(inv)for x in (v.a,v.b)))
    S1=lam*inv;bound=sum(abs(v.a)+2*abs(v.b)for v in cs(S1));lower=F(16,M*M)**2;needed=(bound+1)/lower;shift=-(-needed.numerator//needed.denominator)
    S=S1+shift*D;H=(R*R*S-lam*R).exquo(D);W=((P(t**M)-1)**2*R*R*S).exquo(D)
    rr,dd,hc,wc=map(cs,[R,D,H,W]);sequence=[]
    for k in range(max(2*M*n,M)):
        v=(rr[k]if k<len(rr)else Q())-sum((dd[j]*sequence[k-j]for j in range(1,min(k,len(dd)-1)+1)),Q())
        sequence.append(v/dd[0])
    assert all(sequence[i]==sequence[i+M]for i in range(len(sequence)-M))
    partial1=[Q()];partial2=[Q()]
    for i,v in enumerate(sequence,1):partial1.append(partial1[-1]+v/i);partial2.append(partial2[-1]+v/(i*i))
    def polynomial_moment(poly,a,b):return sum((v/F((j+1+M*a)*(j+1+M*b))for j,v in enumerate(poly)),Q())
    def finite_source(a,b):return -partial2[M*a]if a==b else (partial1[M*b]-partial1[M*a])/(M*(b-a))
    def pair(order):
        ids=[(i,j)for i in range(order+1)for j in range(order+1)];ins=[(i,j)for i in range(order)for j in range(order)]
        A=[[lam*finite_source(i+k,j+l)+polynomial_moment(hc,i+k,j+l)for k,l in ids]for i,j in ids]
        Di=[[polynomial_moment(wc,i+k,j+l)for k,l in ins]for i,j in ins]
        return A,Di
    return {'pair':pair,'hc':hc,'wc':wc,'lam':lam,'sequence':sequence,'source':finite_source,'cutoff':max(2*M*n,2*M*n+H.degree()+1,2*M*(n-1)+W.degree()+1)}

def modf(v,p,m):
    v=F(v);assert v.denominator%p
    return v.numerator*pow(v.denominator,-1,m)%m

def integral(v,p):return v.a.denominator%p!=0 and v.b.denominator%p!=0

def rank(A,p):
    if not A:return 0
    a=[[v%p for v in row]for row in A];r=0
    for j in range(len(a[0])):
        i=next((i for i in range(r,len(a))if a[i][j]),None)
        if i is None:continue
        a[r],a[i]=a[i],a[r];u=pow(a[r][j],-1,p);a[r]=[v*u%p for v in a[r]]
        for i in range(r+1,len(a)):
            v=a[i][j];a[i]=[(x-v*y)%p for x,y in zip(a[i],a[r])]
        r+=1
        if r==len(a):break
    return r

def inverse(A,m,p):
    a=[[v%m for v in row]+[int(i==j)for j in range(len(A))]for i,row in enumerate(A)]
    for j in range(len(A)):
        pivot=next(i for i in range(j,len(A))if a[i][j]%p)
        a[j],a[pivot]=a[pivot],a[j];u=pow(a[j][j],-1,m);a[j]=[v*u%m for v in a[j]]
        for i in range(len(A)):
            if i!=j:
                v=a[i][j];a[i]=[(x-v*y)%m for x,y in zip(a[i],a[j])]
    return [r[len(A):]for r in a]

def multiply(A,B,m):
    if not A:return []
    if not B:return [[]for _ in A]
    return [[sum(x*y for x,y in zip(row,col))%m for col in zip(*B)]for row in A]

def complement(A,k,m,p):
    if not k:return [[v%m for v in row]for row in A]
    if k==len(A):return []
    I=inverse([r[:k]for r in A[:k]],m,p)
    correction=multiply(multiply([r[:k]for r in A[k:]],I,m),[r[k:]for r in A[:k]],m)
    return [[(v-w)%m for v,w in zip(row[k:],corr)]for row,corr in zip(A[k:],correction)]

def matrix_rep(A,p,precision,root=None,scale=0):
    m=p**precision;scale=p**scale
    if root is not None:return [[(modf(v.a*scale,p,m)+root*modf(v.b*scale,p,m))%m for v in row]for row in A]
    return [[modf(([v.a,Q.rad*v.b],[v.b,v.a])[i%2][j%2]*scale,p,m)for j in range(2*len(A))for v in [A[i//2][j//2]]]for i in range(2*len(A))]

def hensel(root,p,precision):
    for k in range(1,precision):root=(root-((root*root-Q.rad)//p**k)*pow(2*root,-1,p)*p**k)%(p**(k+1))
    assert (root*root-Q.rad)%p**precision==0
    return root

def check(M,q,n,p):
    o=reconstruct(M,q,n);A,D=o['pair'](n);hc,wc=o['hc'],o['wc'];c=(p-1)%M;k=(p-1-c)//M
    assert 2*p>o['cutoff'] and p>2*n and M%p
    Hc={j:hc[c+M*j]for j in range(max(0,(len(hc)-1-c)//M+1))if hc[c+M*j]}
    Wc={j:wc[c+M*j]for j in range(max(0,(len(wc)-1-c)//M+1))if wc[c+M*j]}
    u=o['sequence'][c];lam=o['lam']
    for j in range(max([2]+list(Wc)+[v+2 for v in Hc])+1):
        v=Hc.get(j,Q())-2*Hc.get(j-1,Q())+Hc.get(j-2,Q())+(lam*u if j==0 else (-lam*u if j==1 else Q()))
        assert Wc.get(j,Q())==v
    if not Wc:assert not Hc and not u;L=0;J=None
    else:
        J=max(Wc);lead=Wc[J];assert J>=1 and k>=n+J-1
        assert modf(lead.a*lead.a-Q.rad*lead.b*lead.b,p,p)!=0
        L=max(0,2*n-1-k+J)
    source_nonzero=0;pole_entry_checks=0
    for mat,d,internal in [(A,n+1,False),(D,n,True)]:
        ids=[(i,j)for i in range(d)for j in range(d)]
        for row,(i,j)in enumerate(ids):
            for col,(a,b)in enumerate(ids):
                ss=i+a;tt=j+b;actual=mat[row][col]
                if not Wc:assert integral(actual,p);continue
                js=range(0,J+1)if internal else range(k-2*n,J-1)
                model=Q()
                for z in js:
                    coefficient=Wc.get(z,Q())if internal else (Hc.get(z,Q())if z>=0 else -lam*u)
                    model+=coefficient/F((p+M*(ss-(k-z)))*(p+M*(tt-(k-z))))
                assert integral(actual-model,p),(M,q,n,p,internal,row,col)
                pole_entry_checks+=1
                if not internal and ss!=tt:
                    fs=Hc.get(k-ss,Q())-(lam*u if M*ss>=p else Q())
                    ft=Hc.get(k-tt,Q())-(lam*u if M*tt>=p else Q())
                    diff=p*actual-(fs-ft)/(M*(tt-ss))
                    assert integral(diff,p) and modf(diff.a,p,p)==modf(diff.b,p,p)==0
                    term=p*lam*o['source'](ss,tt)
                    if modf(term.a,p,p)or modf(term.b,p,p):source_nonzero+=1
    roots=[z for z in range(p)if (z*z-Q.rad)%p==0]
    branches=[('split_'+str(z),hensel(z,p,3),1)for z in roots]if roots else [('inert',None,2)]
    assert len(roots)in(0,2)
    smallA,smallD=reconstruct(M,q,n-L)['pair'](n-L);rows=[]
    for label,root,degree in branches:
        out={'prime_ideal':label,'residue_degree':degree};remainder_checks=0
        for key,mat,d,target in [('A',A,n+1,smallA),('D',D,n,smallD)]:
            scaled=matrix_rep(mat,p,3,root,2);lo=d-L
            ids=[(i,j)for i in range(d)for j in range(d)]
            hi=[v for v,(i,j)in enumerate(ids)if i>=lo and j>=lo]
            mid=[v for v,(i,j)in enumerate(ids)if (i>=lo)!=(j>=lo)]
            low=[v for v,(i,j)in enumerate(ids)if i<lo and j<lo]
            order=[v*degree+a for v in hi+mid+low for a in range(degree)]
            ordered=[[scaled[i][j]for j in order]for i in order]
            r0=rank(scaled,p);assert r0==degree*L*L
            first=complement(ordered,len(hi)*degree,p**3,p)
            assert all(v%p==0 for row in first for v in row)
            first=[[v//p for v in row]for row in first]
            r1=rank(first,p);assert r1==degree*2*L*lo
            second=complement(first,len(mid)*degree,p**2,p)
            assert all(v%p==0 for row in second for v in row)
            remainder=[[v//p%p for v in row]for row in second]
            small=matrix_rep(target,p,1,root,0)
            assert remainder==small,(M,q,n,p,label,key)
            remainder_checks+=sum(len(row)for row in remainder)
            out[key]={'minus_two_count':r0//degree,'minus_one_count':r1//degree,'remainder_dimension':len(remainder)//degree}
        assert out['A']['minus_one_count']-out['D']['minus_one_count']==2*L
        out['remainder_coordinate_checks']=remainder_checks;rows.append(out)
    return {'M':M,'q':q,'n':n,'p':p,'c':c,'J':J,'L':L,'reduced_order':n-L,'zero_residue_class':not bool(Wc),'actual_source_p_minus_one_nonzero_entries':source_nonzero,'laurent_integral_difference_entry_checks':pole_entry_checks,'prime_ideal_checks':rows}

def main():
    cases=[(8,[1,-2],3,31),(8,[1,-2],3,37),(8,[1,-2],3,41),(8,[1,-2],3,47),(8,[1,-1],3,29),(8,[1,-1],3,43)]
    rows=[]
    for args in cases:
        row=check(*args);rows.append(row);print('PASS',args,'L',row['L'],'source entries',row['actual_source_p_minus_one_nonzero_entries'],flush=True)
    first=json.loads((ROOT/'upper-band-first-layer-results.json').read_text())['rows']
    second=json.loads((ROOT/'upper-band-second-layer-diagnostic.json').read_text())['rows']
    remainder=json.loads((ROOT/'upper-band-remainder-results.json').read_text())['rows']
    assert sum(x['checked_primes']for x in first)==34
    assert sum(x['entry_identities']for x in first)==15266
    assert sum(x['reduced_regular_entry_checks']for x in remainder)==12232
    for x in second:
        L=sp.integer_nthroot(x['top_rank']//2,2)[0];n=x['n']
        assert x['top_rank']==2*L*L and x['minus_one_full']==4*L*(n+1-L) and x['minus_one_internal']==4*L*(n-L)
    assert hashes()==PIN
    result={'status':'PASS','scope':'Six selected cases already present in the supplied finite tests; no expanded scan. Original source and correction rebuilt from elementary quadratic densities. Every split prime ideal checked separately, inert ideals checked through degree-two integral representation.','input_sha256':PIN,'recorded_34_case_counts_verified':True,'independent_remainder_coordinate_checks':sum(b['remainder_coordinate_checks']for r in rows for b in r['prime_ideal_checks']),'rows':rows}
    (ROOT/'audit/independent_two_layer_results.json').write_text(json.dumps(result,indent=2)+'\n')
if __name__=='__main__':main()
