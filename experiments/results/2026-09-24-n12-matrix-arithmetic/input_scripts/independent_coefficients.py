#!/usr/bin/env python3
"""Independently certify the recovered finite type-I candidates.
Python standard library only. All pass/fail tests use exact integers/Fraction.
No asymptotic claim and no dependence on LLL correctness or floating-point values.
"""
from __future__ import annotations
from fractions import Fraction as F
from pathlib import Path
import json, math, sys

if hasattr(sys, 'set_int_max_str_digits'):
    sys.set_int_max_str_digits(0)
if not __debug__:
    raise RuntimeError('Run without -O: assertions are part of the exact certificate.')
ROOT = Path(__file__).resolve().parent.parent

def root_interval(n: int, digits: int) -> tuple[F,F]:
    den=10**digits; a=math.isqrt(n*den*den)
    assert a*a<n*den*den<(a+1)*(a+1)
    return F(a,den), F(a+1,den)

def qmul(a,b):
    return (a[0]*b[0]+3*a[1]*b[1], a[0]*b[1]+a[1]*b[0])

def qeval(v,rad):
    a,b=v;lo,hi=rad
    return (a+b*lo,a+b*hi) if b>=0 else (a+b*hi,a+b*lo)

def coeff_denom(k):
    return k**3*math.comb(2*k,k)**2*math.comb(3*k,k)

def target_intervals(N=80,digits=512):
    rad=root_interval(3,digits);out=[]
    specs=[((288,-168),(7,3),(2,1)),((14310,-8262),(81,51),(27,16))]
    for x,a,b in specs:
        # First term negative; weighted term magnitudes strictly decrease.
        xx=qeval(x,rad)
        assert -3<xx[0]<xx[1]<0
        assert qeval((a[0]-3*b[0],a[1]-3*b[1]),rad)[0]>0
        assert qeval(b,rad)[0]>0
        assert F(5,216)*(-xx[0])<1
        xp=(F(1),F(0));s=(F(0),F(0));ss={}
        for k in range(1,N+2):
            xp=qmul(xp,x);w=qmul((a[0]*k-b[0],a[1]*k-b[1]),xp);h=coeff_denom(k)
            s=(s[0]+w[0]/h,s[1]+w[1]/h)
            if k in (N,N+1):ss[k]=qeval(s,rad)
        assert N%2==0
        interval=(ss[N+1][0],ss[N][1])
        assert interval[0]<interval[1]<0
        out.append(interval)
    return out

def h_coefficients(m):
    """Independent multinomial expansions, not shared_parameter.series()."""
    results=[]
    for which in (0,1):
        y0=[F(0)]*(m+1);y1=[F(0)]*(m+1)
        for k in range(1,m+1):
            h=coeff_denom(k)
            if which==0:
                # X1^k=(-12)^k t^k (1-t^2)^k.
                for j in range(k+1):
                    degree=k+2*j
                    if degree>m:break
                    c=(-12)**k*(-1)**j*math.comb(k,j)
                    y0[degree]+=F(c,h);y1[degree]+=F(k*c,h)
            else:
                if 3*k>m:break
                # X2^k=(-27)^k t^(3k) (1-2t-t^2)^k.
                for j in range(k+1):
                    for ell in range(k-j+1):
                        degree=3*k+j+2*ell
                        if degree>m:break
                        c=(-27)**k*math.comb(k,j)*math.comb(k-j,ell)*(-2)**j*(-1)**ell
                        y0[degree]+=F(c,h);y1[degree]+=F(k*c,h)
        ca,da,cb,db=(7,F(3,2),2,F(1,2)) if which==0 else (81,F(51,2),27,F(8))
        hs=[]
        for j in range(m):
            v=ca*y1[j]-cb*y0[j]+da*y1[j+1]-db*y0[j+1]
            if j:v-=da*y1[j-1]-db*y0[j-1]
            hs.append(v)
        results.append(hs)
    return results

def reconstruct(d,v):
    ell=d-1;ps=[]
    assert len(v)==3*ell+2
    for i in range(3):
        p=[0]*(d+1)
        for j,c in enumerate(v[i*ell:(i+1)*ell]):
            p[j]+=c;p[j+1]-=4*c;p[j+2]+=c
        ps.append(p)
    ps[1][0]+=v[-2];ps[2][0]+=v[-1]
    return ps

def mod_mu(p):
    # Horner reduction modulo t^2-4t+1, returning constant/linear terms.
    a=b=0
    for c in reversed(p):a,b=c-b,a+4*b
    return a,b

def sup_bounds(R,rad2):
    x1=12*R*(1+R*R)
    x2=27*rad2[1]*R**3*(1+R*R)
    assert max(x1,x2)<108
    d=(R+1/R)/2
    hs=[]
    for x,a,b in [(x1,7+3*d,2+d),(x2,81+51*d,27+16*d)]:
        hs.append(a*x/(12*(1-x/108)**2)+b*x/(12*(1-x/108)))
    return hs

def scaled_interval(c,I):
    return (c*I[0],c*I[1]) if c>=0 else (c*I[1],c*I[0])

def decimal_floor(x,places=32):
    n=(x*10**places).__floor__()
    sign='-' if n<0 else '';n=abs(n)
    return f'{sign}{n//10**places}.{n%10**places:0{places}d}'

def decimal_ceil(x,places=32):
    n=(x*10**places).__ceil__()
    sign='-' if n<0 else '';n=abs(n)
    return f'{sign}{n//10**places}.{n%10**places:0{places}d}'

def enc(x):return {'numerator':str(x.numerator),'denominator':str(x.denominator)}

def main():
    Ss=target_intervals();rt3=root_interval(3,60);rt2=root_interval(2,60)
    tauupper=2-rt3[0]
    files=sorted((ROOT/'results').glob('typei_d*_m*_r*.json'),key=lambda p:json.loads(p.read_text())['d'])
    report={'arithmetic':'Python int and Fraction; independent multinomial coefficient generation',
            'root_digits_bounds':60,'root_digits_target_intervals':512,'target_partial_sum_lengths':[80,81],
            'source_commit':'f96e160fb88f95b5d63d1aa8bbaf8fe86e15c968',
            'S_intervals':[{'lower':enc(lo),'upper':enc(hi)} for lo,hi in Ss], 'cases':[]}
    for path in files:
        data=json.loads(path.read_text());d=data['d'];m=data['m'];hs=h_coefficients(m);verified=[]
        assert len(data['selected'])==2
        for candidate in data['selected']:
            v=list(map(int,candidate['vector']));p=reconstruct(d,v);a=int(candidate['a']);b=int(candidate['b']);g=int(candidate['divisor'])
            assert g==math.gcd(v[-2],v[-1]) and (v[-2]//g,v[-1]//g)==(a,b)
            assert math.gcd(a,b)==1 and g>0
            assert [mod_mu(x) for x in p]==[(0,0),(g*a,0),(g*b,0)]
            residual=[]
            for k in range(m):
                z=F(p[0][k]) if k<=d else F(0)
                for j in (0,1):z+=sum(p[j+1][ell]*hs[j][k-ell] for ell in range(min(d,k)+1))
                residual.append(z)
            assert not any(residual)
            R=F(candidate['radius']);H=sup_bounds(R,rt2)
            norms=[sum(abs(c)*R**j for j,c in enumerate(pp)) for pp in p]
            MW=norms[0]+H[0]*norms[1]+H[1]*norms[2]
            upper=MW*(tauupper/R)**m/g
            la,ua=scaled_interval(a,Ss[0]);lb,ub=scaled_interval(b,Ss[1]);lo,hi=la+lb,ua+ub
            assert lo<hi and (lo>0 or hi<0)
            assert max(abs(lo),abs(hi))<upper
            # Validate saved numerical displays as displays, never as certificates.
            saved=F(candidate['bound']);assert abs(saved-upper)<upper*F(1,10**22)
            sv=F(candidate['form']);assert lo-F(1,10**22)<sv<hi+F(1,10**22)
            verified.append({'a':str(a),'b':str(b),'g':str(g),'radius':str(R),
                'coefficients_integral':True,'first_m_coefficients_zero':True,'target_projection_verified':True,
                'bound_upper':enc(upper),'bound_upper_decimal':decimal_ceil(upper,18),'bound_lt_1':upper<1,
                'form_lower':enc(lo),'form_upper':enc(hi),
                'form_lower_decimal':decimal_floor(lo),'form_upper_decimal':decimal_ceil(hi),
                'strictly_nonzero':True,'auxiliary_polynomials':[[str(c) for c in pp] for pp in p]})
        det=int(verified[0]['a'])*int(verified[1]['b'])-int(verified[1]['a'])*int(verified[0]['b'])
        assert det
        report['cases'].append({'d':d,'m':m,'candidate_source':path.name,'determinant':str(det),'verified':verified})
        print(d,m,det,[(v['bound_upper_decimal'],v['form_lower_decimal'],v['form_upper_decimal']) for v in verified])
    report['finite_pairs_verified']=len(report['cases']);report['finite_forms_verified']=2*len(report['cases'])
    report['all_order_decay_proved']=False;report['N12_irrationality_proved']=False
    target=ROOT/'results'/'restored_exact_certificates.json';target.write_text(json.dumps(report,indent=2)+'\n')
    print('Wrote',target)

if __name__=='__main__':main()
