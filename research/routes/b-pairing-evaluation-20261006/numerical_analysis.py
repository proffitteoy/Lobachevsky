"""Re-read stored diagnostic outputs; precision agreement is NOT a proof bound."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import mpmath as mp

ROOT=Path(__file__).resolve().parent
mp.mp.dps=220

def parse(file: Path,label: str,count: int) -> list[mp.mpc]:
    text=file.read_text().splitlines()
    hits=[i for i,line in enumerate(text)if line==label]
    if len(hits)!=1:raise ValueError(f'{file.name}: expected exactly one {label}')
    n=hits[0]
    return [mp.mpc(*[mp.mpf(v)for v in line.split()])for line in text[n+1:n+1+count]]

def real(x: mp.mpf,digits: int=95) -> str:return mp.nstr(x,digits)
def complex_data(x: mp.mpc) -> dict:return {'real':real(x.real),'imag':real(x.imag)}
def sha(p: Path) -> str:return hashlib.sha256(p.read_bytes()).hexdigest()

def main() -> dict:
    u=mp.findroot(lambda x:2*x**3-5*x*x-12*x-1,mp.mpf('4.02'))
    lam=256*(u-1)**6/(u-4)**2
    C=(u-1)**mp.mpf('3.5')/(8*mp.pi**6*mp.sqrt(11-2*u))
    out={'status':'NON_INTERVAL_NUMERICAL_DIAGNOSTICS',
         'general_conjecture_proved':False,'nonzero_theorem_proved':False,
         'independent_finite_part_quadrature_performed':False,
         'u_B':real(u),'lambda_B':real(lam),'x_B':real(16/lam),
         'C_B':real(C),'canonical_reference_pairing':complex_data(2*mp.pi*mp.j*C),
         'configuration':{'low':{'bits':1280,'additional_Taylor_coefficients':128,'local_terms':300},
                          'high':{'bits':1792,'additional_Taylor_coefficients':176,'local_terms':400},
                          'period_reference_terms':1000,'input_kappa_mpmath_digits':500},
         'cases':{}}
    for case in ['raw','paired']:
        low=ROOT/'results'/f'{case}_low.txt';high=ROOT/'results'/f'{case}_high.txt'
        lo=parse(low,'NORMALIZED_PAIRING',3);hi=parse(high,'NORMALIZED_PAIRING',3)
        sv=parse(high,'SOURCE_VARIATION',2);ref=parse(high,'REFERENCE_VARIATION',3)
        relative=abs(lo[0]-hi[0])/abs(hi[0]);spread=max(abs(v-hi[0])for v in hi)/abs(hi[0])
        # These are regression gates on stored runs, not interval error estimates.
        if not (relative < mp.mpf('1e-30') and spread < mp.mpf('1e-100')):
            raise AssertionError(f'{case} regression agreement failed')
        for path in [low,high]:
            if 'STEPS 267' not in path.read_text():raise AssertionError('incomplete run')
        out['cases'][case]={
            'definition': 'single raw source at xi=1/3 (not an original odd source family)' if case=='raw' else 'actual xi=1/3,2/3 reflected source pair, weights +1,-1',
            'eta_low':complex_data(lo[0]),'eta_high':complex_data(hi[0]),
            'eta_coordinate_relative_spread_high':real(spread),
            'between_settings_relative_difference':real(relative),
            'canonical_full_pairing_high':complex_data(2*mp.pi*mp.j*C*hi[0]),
            'finite_part_integral_d8_high':complex_data(-C*hi[0]),
            'source_loop_residual_absolute_max':real(max(map(abs,sv))),
            'reference_variation_coordinate_1':complex_data(ref[0]),
            'low_output_sha256':sha(low),'high_output_sha256':sha(high),
            'source_loop_exact_zero_certified_numerically':False,
            'normalization_and_integral_conversion':'Theorem in REPORT_ZH.md; values are numerical, not interval enclosures.'}
    # Numeric initial constants actually read by the C++ model are independently checked.
    beta=mp.mpf(29)/2;xx=mp.mpf(1)/3
    kap=4*mp.gamma(-beta)/mp.sqrt(2*mp.pi)*(mp.sin(mp.pi*xx)/(mp.pi*xx))**5
    kp=kap*5*(mp.pi/mp.tan(mp.pi*xx)-1/xx)
    for stem in ['xi_1_3_d8','xi_1_3_d8_paired']:
        path=ROOT/'models'/f'{stem}.ode';words=path.read_text().splitlines()[1].split()
        for a,b in zip(map(mp.mpf,words),[beta,kap,kp]):
            if abs(a-b)>mp.mpf('1e-210')*max(1,abs(b)):raise AssertionError('source seed constant mismatch')
    return out

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');args=ap.parse_args()
    out=main();name='numerical_results.json'if args.write else'numerical_results.recomputed.json'
    (ROOT/name).write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
    if not args.write:
        saved=json.loads((ROOT/'numerical_results.json').read_text())
        if saved!=out:raise AssertionError('stored diagnostic analysis mismatch')
    for k,v in out['cases'].items():
        print(k,'between-settings relative difference:',v['between_settings_relative_difference'])
    print('These differences are NOT certified error bounds.')
