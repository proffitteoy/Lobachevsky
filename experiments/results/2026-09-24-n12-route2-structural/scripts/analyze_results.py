"""Exact certificate extraction and explicitly non-certifying asymptotic diagnostics."""
from fractions import Fraction as F
from pathlib import Path
import json,sys,math
import mpmath as mp
import numpy as np
from series_exact import h_series
sys.set_int_max_str_digits(1000000)
ROOT=Path(__file__).resolve().parent.parent
mp.mp.dps=120
def m(q):
    q=F(q);return mp.mpf(q.numerator)/q.denominator

def sigma_data():
    # This target evaluation is only for AFTER-THE-FACT diagnostics.
    G=mp.catalan
    K=mp.nsum(lambda k:1/(3*k+1)**2-1/(3*k+2)**2,[0,mp.inf])
    return mp.matrix([mp.mpf(5)/6*(9*mp.sqrt(3)*K-16*G),135*(G-mp.mpf(11)/16*mp.sqrt(3)*K)])

svec=sigma_data();tau=2-mp.sqrt(3)
den=10**100;tlo=F(2)-F(math.isqrt(3*den*den)+1,den);thi=F(2)-F(math.isqrt(3*den*den),den)
all_data={}
for model in ['target','rational_control']:
    rows=[json.loads(s) for s in (ROOT/'results'/f'{model}_exact.jsonl').read_text().splitlines()]
    info=[];cert=[]
    for row in rows:
        d=row['d'];gg=[[F(x) for x in r] for r in row['G']]
        lengths=[mp.sqrt(m(x)) for x in row['norms_squared']]
        squared_bounds=[5*thi**(2*d)*F(x)/(1-thi**2) for x in row['norms_squared']]
        bounds=[mp.sqrt(m(x)) for x in squared_bounds]
        gm=mp.matrix([[m(x) for x in r] for r in gg]);ratio=gm[0,1]/gm[0,0]
        item={'d':d,'basis':row['basis'],'hardy_bounds_display':[float(x) for x in bounds],
              'r1_display':float(lengths[0]),'tau_d_r2_display':float(tau**d*lengths[1]),
              'schur_variance_display':float(m(row['innovation_variance'])),
              'terminal_gap_display':float(m(row['innovation_variance'])-m(row['eta']))}
        if model=='target':
            item.update({'c_from_G00_display':float(tau**(2*d)*gm[0,0]/svec[0]**2),
                         'slope_error_display':float(abs(ratio-svec[1]/svec[0])),
                         'scaled_covolume_display':float(tau**d*mp.sqrt(m(row['det_G']))),
                         'actual_forms_diagnostic':[float(int(q[0])*svec[0]+int(q[1])*svec[1]) for q in row['basis']]})
        if model=='target' and d in [8,12,16,20,24,32,40]:
            cert.append({'d':d,'basis':row['basis'],'hardy_bound_squares':[str(x) for x in squared_bounds],
                         'norms_squared':row['norms_squared'],'tau_enclosure':[str(tlo),str(thi)]})
        info.append(item)
    # exact sign checks of the rank-two updates
    indefinite=0;semidef=0
    for a,b in zip(rows,rows[1:]):
        D=[[F(b['G'][i][j])-F(a['G'][i][j]) for j in range(2)] for i in range(2)]
        det=D[0][0]*D[1][1]-D[0][1]*D[1][0]
        assert det<=0
        indefinite+=int(det<0);semidef+=int(det==0)
        r=[F(x) for x in a['innovation']];rr=[F(x) for x in b['innovation']]
        v=F(a['innovation_variance']);vv=F(b['innovation_variance']);eta=F(a['eta'])
        assert det==-eta*(r[0]*rr[1]-r[1]*rr[0])**2/(v*(v-eta)*(vv-eta))
    all_data[model]={'diagnostics':info,'strictly_indefinite_increments':indefinite,'zero_determinant_increments':semidef}
    (ROOT/'results'/f'{model}_diagnostics.json').write_text(json.dumps(all_data[model],indent=2))
    if cert:(ROOT/'results'/'hardy_certificates.json').write_text(json.dumps(cert,indent=2))

# Exact match with G_8 read from the fixed repository.
fden='1242615411235142993999447532496576170826077544754980156568828956176352488736474420396544912264944683182031753199049922578930251307149792529458369'
nums=['680974528935256184494734021660213888350738366386530568676163324533330187458650667395718121797753579728670939360520571883801024712853916481235420054899412825',
'642322959924676288256979659096694716663138017706616497610595284398126343923888733594224702693480479848230931859726674190947035875175939299370303474987206200',
'606161015132644700523661628936329771491502062212312587998409457444026736180959086724946272652135656135840464643848258648372159261920396991969744408755688441']
r8=next(json.loads(x) for x in (ROOT/'results/target_exact.jsonl').read_text().splitlines() if json.loads(x)['d']==8)
assert [F(r8['G'][i][j]) for i,j in [(0,0),(0,1),(1,1)]]==[F(int(x),int(fden)) for x in nums]
fixture={'repository_commit':'9a95fea7ecbd854b19ec5f6fa97b6d69e9b812da','repository_blob':'6d51ff0fdc9a3560e5504a7fc6912025943496be','G8_exact_match':True}
expected={12:[[65,-69],[-81,86]],16:[[503,-534],[-1655,1757]],20:[[-3164,3359],[-46957,49851]],24:[[-129221,137185],[255278,-271011]],32:[[27252472,-28932065],[31494617,-33435657]],40:[[144746650,-153667509],[9467279339,-10050755807]]}
for r in all_data['target']['diagnostics']:
    if r['d'] in expected:assert [[int(x) for x in y] for y in r['basis']]==expected[r['d']]
fixture['previous_basis_matches']=list(expected)
(ROOT/'results'/'repository_crosscheck.json').write_text(json.dumps(fixture,indent=2))

# Outer-factor constant. FFT truncation is an unvalidated diagnostic, not an interval proof.
h=h_series(100);h=[[float(x) for x in a] for a in h];N=16384
z=np.exp(2j*np.pi*np.arange(N)/N)
hvals=[np.polynomial.polynomial.polyval(z,a) for a in h]
w=1/36+abs(hvals[0])**2/246**2+abs(hvals[1])**2/92502**2
ls=np.fft.fft(np.log(w))/N
A0sq=float(np.exp(ls[0].real));Atau2=float(np.exp(ls[0].real+2*sum(ls[k].real*float(tau)**k for k in range(1,200))))
eta=float(F(1,36)+F(1,246**2))
cinf=(1/(1-float(tau)**2)+eta/(A0sq-eta))/(12*Atau2)
outer={'status':'floating diagnostic only','polynomial_truncation':100,'FFT_points':N,
       'a0_squared':A0sq,'a_tau_squared':Atau2,'eta':eta,'c_infinity':cinf}
(ROOT/'results'/'outer_factor_diagnostic.json').write_text(json.dumps(outer,indent=2))
print(json.dumps(outer,indent=2))
print('target')
for r in all_data['target']['diagnostics']:
    if r['d'] in [8,12,16,20,24,32,40]:print(json.dumps(r))
print('control')
for r in all_data['rational_control']['diagnostics']:
    if r['d'] in [8,12,16,20,24]:print(json.dumps(r))
print('Indefinite increments:',all_data['target']['strictly_indefinite_increments'])
