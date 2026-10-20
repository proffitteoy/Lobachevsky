from fractions import Fraction
from math import comb
import json
import platform
from pathlib import Path

F_COEFFS = [25, 0, -117, 0, 309, 0, -502, 0, 570, 0, -438, 0, 229, 0, -69, 0, 9]

def bernstein_range(coeffs, left, right):
    n = len(coeffs) - 1
    width = right - left
    shifted = [sum(Fraction(coeffs[i]) * comb(i,j) * left**(i-j) * width**j
                   for i in range(j,n+1)) for j in range(n+1)]
    bernstein = [sum(shifted[j] * Fraction(comb(k,j),comb(n,j))
                     for j in range(k+1)) for k in range(n+1)]
    return min(bernstein), max(bernstein)

def poly_mul(a, b):
    c = [0] * (len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                if y:
                    c[i+j] += x*y
    return c

def scaled_decimal(x, digits=18, upper=False):
    scale=10**digits
    n=x.numerator*scale
    q=n//x.denominator
    if upper and n%x.denominator:
        q+=1
    sign='-' if q<0 else ''
    q=abs(q)
    return f'{sign}{q//scale}.{q%scale:0{digits}d}'

def main():
    # Reconstruct the norm from the original K=Q(sqrt(3)) polynomials.
    d_poly=[1,0,-1,0,1]
    wa=poly_mul(d_poly,[5,0,-4,0,3])
    wb=poly_mul(d_poly,[0,3,0,-3])
    aa=poly_mul(wa,wa)
    bb=poly_mul(wb,wb)
    norm=[aa[i]-(3*bb[i] if i<len(bb) else 0) for i in range(len(aa))]
    assert norm==F_COEFFS
    bounds=[bernstein_range(F_COEFFS,Fraction(k,64),Fraction(k+1,64)) for k in range(64)]
    assert all(lo>=6 and hi<=25 for lo,hi in bounds)
    # Q(u)=25-F(sqrt(u)); E[u^j]=binom(4j,2j)^2/256^j.
    q=[0,117,-309,502,-570,438,-229,69,-9]
    terms=128
    moments=[comb(4*j,2*j)**2 for j in range(8*terms+1)]
    power=[1]
    integral_series=Fraction(0)
    for k in range(1,terms+1):
        power=poly_mul(power,q)
        degree=len(power)-1
        num=sum(c*moments[j]*(256**(degree-j)) for j,c in enumerate(power) if c)
        moment=Fraction(num,25**k*256**degree)
        assert moment>=0 and moment<=Fraction(19,25)**k
        integral_series+=moment/k
    tail=Fraction(19,25)**(terms+1)/((terms+1)*(1-Fraction(19,25)))
    z=Fraction(2,3)
    log_terms=128
    log25_lo=4*sum((z**(2*k+1))/ (2*k+1) for k in range(log_terms))
    log25_hi=log25_lo+4*z**(2*log_terms+1)/((2*log_terms+1)*(1-z*z))
    lo=log25_lo-integral_series-tail
    hi=log25_hi-integral_series
    assert hi-lo<Fraction(1,10**16)
    def certified_log_from_atanh(z, count=128):
        low=2*sum(z**(2*k+1)/(2*k+1) for k in range(count))
        high=low+2*z**(2*count+1)/((2*count+1)*(1-z*z))
        return low,high
    log2_lo,log2_hi=certified_log_from_atanh(Fraction(1,3))
    log3_lo,log3_hi=certified_log_from_atanh(Fraction(1,2))
    # r=2, w=8, d=12n+O(1): the full negative mass is 9216*log(2).
    negative_lo=9216*log2_lo
    negative_hi=9216*log2_hi
    mass_lo=negative_lo+144*lo
    mass_hi=negative_hi+144*hi
    uniform_lo=8640*log2_lo+288*log3_lo
    uniform_hi=8640*log2_hi+288*log3_hi
    result={
        'scope':'N=12, q=(1,-2), S=S0+3D; this is the fixed old normalization only',
        'method':'exact rational Bernstein enclosures and arcsine moments, with explicit logarithm tails',
        'python':platform.python_version(),
        'norm_W_power_coefficients_ascending':F_COEFFS,
        'bernstein_subintervals':64,
        'norm_W_lower':6,
        'norm_W_upper':25,
        'power_series_terms':terms,
        'log25_series_terms':log_terms,
        'spectral_mean_lower':scaled_decimal(lo),
        'spectral_mean_upper':scaled_decimal(hi,upper=True),
        'full_negative_mass_coefficient_lower':scaled_decimal(negative_lo),
        'full_negative_mass_coefficient_upper':scaled_decimal(negative_hi,upper=True),
        'full_mass_coefficient_lower':scaled_decimal(mass_lo),
        'full_mass_coefficient_upper':scaled_decimal(mass_hi,upper=True),
        'uniform_N12_mass_using_Q_ge_3_lower':scaled_decimal(uniform_lo),
        'uniform_N12_mass_using_Q_ge_3_upper':scaled_decimal(uniform_hi,upper=True),
        'normalization_warning':'The certified integral and full mass use old q=(1,-2), S0+3D. The uniform N12 bound uses S0+4QD and only W_sigma>=Q/4, Q>=3.',
        'exact_interval_width_lt':'1/10^16',
        'all_checks_passed':True,
    }
    Path(__file__).with_name('spectral_mean_result.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(result,ensure_ascii=False,indent=2))

if __name__=='__main__':
    main()
