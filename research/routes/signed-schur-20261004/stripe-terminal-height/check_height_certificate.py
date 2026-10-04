"""One fixed band point; scalar exact products only, no Smith/determinant or prime scan."""
from fractions import Fraction
from math import gcd,lcm,log
from pathlib import Path
import json
M,m,r,p=12,3,1,37
k=m+r;L=M*k;s=2*k+1
V=[(u,v) for u in range(L+1) for v in range(L+1) if (u-v)%M==0]
n=len(V)
assert n==M*k*k+2*k+1
assert sum(u+v for u,v in V)==n*L

def vp(x,p):
    e=0
    while x%p==0:e+=1;x//=p
    return e

def ln(q):return log(q.numerator)-log(q.denominator)

def floor_log(q,p):
    assert q>=1
    e=max(0,int(ln(q)/log(p)))
    while q.numerator<q.denominator*p**e:e-=1
    while q.numerator>=q.denominator*p**(e+1):e+=1
    assert q.denominator*p**e<=q.numerator<q.denominator*p**(e+1)
    return e

def det_cauchy(d,offset):
    num=1;den=1
    for i in range(d):
      for j in range(i+1,d):num*=12**2*(j-i)**2
      for j in range(d):den*=12*(i+j)+offset
    return Fraction(num,den)

out=[]
for A in (1,7):
    clear=[]
    for u in range(L+1):
        c=lcm(*range(u+A,u+L+A+3))
        assert vp(c,p)==1
        clear.append(c)
    prod=1
    for u,v in V:prod*=clear[u]*clear[v]
    assert vp(prod,p)==2*n
    # Each actual source entry cleared, checking only divisibility of its three denominators.
    assert all(clear[u]% (u+x+A+a)==0 for u in range(L+1) for x in range(L+1) for a in range(3))
    fisher=Fraction(1)
    for h in range(12):
        d=k+int(h==0)
        fisher*=det_cauchy(d,2*h+A)**(2*d)
    # Existing N12 conjugate compression bound multiplies detH^2 by (5/2)^s.
    B=prod*prod*fisher*fisher*Fraction(5,2)**s
    t=36*r*r+2*int(A==7)
    n1=2*r*(12*(m-2*r)-A)+12*(m-r-1)*int(A==7)
    baseline=n1+2*t
    reducedB=B/(p**(2*baseline))
    assert B>=p**(2*baseline)
    out.append({'A':A,'n':n,'terminal_count_each_embedding':t,'h1_count_each_embedding':n1,
                'known_baseline_each_embedding':baseline,
                'row_clearer_product_bits':prod.bit_length(),
                'exact_height_upper_numerator_bits':B.numerator.bit_length(),
                'exact_height_upper_denominator_bits':B.denominator.bit_length(),
                'log_height_upper':ln(B),'log_reduced_upper':ln(reducedB),
                'uniform_bound_hmax_each_embedding':2+floor_log(reducedB,p),
                'height_floor_certified_by_integer_comparison':True,
                'all_p_unit_clearers_verified':True})
# One exact higher-lift countermodel, independent of the actual moment family.
H=9
last=Fraction(p**H,1+p**H)
model_schur=2*p**4-Fraction(p**4)/last
assert model_schur>0
assert vp(model_schur.numerator,p)-vp(model_schur.denominator,p)==4-H
rec={'point':{'p':p,'m':m,'r':r,'k':k},'no_matrix_determinants_computed':True,
     'no_prime_scan':True,'source_results':out,
     'logical_countermodel':{'H':H,'positive_schur':True,'exact_schur_valuation':4-H}}
Path(__file__).with_name('FIXED_HEIGHT_CERTIFICATE_CHECK.json').write_text(json.dumps(rec,indent=2)+'\n')
print(json.dumps(rec,indent=2))
