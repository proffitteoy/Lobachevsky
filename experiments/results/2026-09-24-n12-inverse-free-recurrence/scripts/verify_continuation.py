#!/usr/bin/env python3
"""Independent defining-series checks for the inverse-free N=12 continuation.

Python standard library only. Run without -O: assertions are checks.
The defining series below uses binomial factorial denominators and polynomial
powers, not the differential coefficient recurrence in forcing_system.py.
"""
from fractions import Fraction as F
from math import comb, gcd, lcm, isqrt
from pathlib import Path
import hashlib,json,sys
from forcing_system import series,make_state,transition,dot

sys.set_int_max_str_digits(1000000)
ROOT=Path(__file__).resolve().parent.parent

def conv(a,b,N):
    out=[F(0)]*(N+1)
    for i,x in enumerate(a):
        if not x:continue
        for j,y in enumerate(b[:max(0,N+1-i)]):
            out[i+j]+=x*y
    return out

def independent_h(N):
    out=[]
    for X,A,B,C,D in [([0,-12,0,12],7,2,3,1),([0,0,0,-27,54,27],81,27,51,16)]:
        power=[F(1)]+[F(0)]*(N+1);hh=[F(0)]*(N+1)
        for k in range(1,N+3):
            power=conv(power,X,N+1)
            if not any(power):break
            a=F(1,k**3*comb(2*k,k)**2*comb(3*k,k))
            for j in range(N+1):
                hh[j]+=a*((A*k-B)*power[j]+F(C*k-D,2)*(power[j+1]-(power[j-1] if j else 0)))
        out.append(hh)
    return out

def inverse_mu(N):
    return [sum((-1)**j*comb(n-j,j)*4**(n-2*j) for j in range(n//2+1)) for n in range(N+1)]

def psd(M):
    return M[0][0]>=0 and M[1][1]>=0 and M[0][0]*M[1][1]>=M[0][1]*M[1][0]

def subtract(A,B,c=1):return [[A[i][j]-c*B[i][j] for j in range(2)] for i in range(2)]
def check_reduced(bs,A):
    a,b=bs
    assert abs(a[0]*b[1]-a[1]*b[0])==1
    assert 0<dot(a,a,A)<=dot(b,b,A)
    assert 2*abs(dot(a,b,A))<=dot(a,a,A)

def main():
    h=independent_h(81);invmu=inverse_mu(81)
    fs=[conv(hh,invmu,81) for hh in h]
    hr,fr,vs=series(81)
    assert hr==h and fr==fs
    counts={'independent_H_coefficients':164,'independent_forcing_coefficients':164,
            'state_transitions':0,'scalar_ODE_coefficient_checks':0,
            'metric_order_checks':0,'Gauss_basis_checks':0,'canonical_lifts':0,
            'Taylor_vanishing_coefficients':0,'monotone_minimum_checks':0}
    for n in range(7,81):
        assert transition(n,make_state(n,vs,fs))==make_state(n+1,vs,fs)
        counts['state_transitions']+=1
    # Validate the scalar ODEs against the independently generated series.
    for i in (1,2):
        ode=json.loads((ROOT/'results'/f'scalar_ode_f{i}.json').read_text())
        polys=[{int(k):int(v) for k,v in p.items()} for p in ode['p']]
        for n in range(82):
            r=sum(c*(n-k)**j*fs[i-1][n-k] for j,p in enumerate(polys) for k,c in p.items() if k<=n)
            assert r==0
            counts['scalar_ODE_coefficient_checks']+=1
    rows=json.loads((ROOT/'results'/'forcing_gram.json').read_text())['rows']
    prior={r['d']:r for r in json.loads((ROOT/'input'/'prior_metrics.json').read_text())['rows']}
    D=[[F(41**2),F(0)],[F(0),F(15417**2)]]
    raw=[r[:] for r in D];by_d={r['d']:r for r in rows}
    delta=F(3481,8975304);kap=1/(12*delta);last_min=F(0);certs=[]
    den=10**100;slo=F(isqrt(3*den**2),den);shi=slo+F(1,den);tl,tu=2-shi,2-slo
    for k in range(40):
        ff=[fs[i][k] for i in (0,1)]
        raw=[[raw[i][j]+12*ff[i]*ff[j] for j in (0,1)] for i in (0,1)]
        d=k+1
        if d<2:continue
        row=by_d[d];A=[[F(x) for x in r] for r in row['A']]
        assert A==raw
        bs=row['basis'];check_reduced(bs,A);counts['Gauss_basis_checks']+=1
        mn=dot(bs[0],bs[0],A);assert mn==F(row['minimum_squared']) and mn>=last_min
        last_min=mn;counts['monotone_minimum_checks']+=1
        G=[[F(x) for x in r] for r in prior[d]['G']]
        Gh=[[F(x) for x in r] for r in prior[d]['Ghat']]
        assert psd(subtract(G,A)) and psd(subtract([[kap*x for x in r] for r in A],G))
        assert psd(subtract(Gh,A)) and psd(subtract([[3*x for x in r] for r in A],Gh))
        counts['metric_order_checks']+=1
        selected=[]
        for q in bs:
            y=[sum(q[i]*fs[i][j] for i in (0,1)) for j in range(d)]
            z=F(12,59)*y[-1]
            U0=[-x for x in y[:-1]];U0[-1]+=z
            U1=[F(0)]*(d-1);U1[-1]=z
            U2=[F(0)]*(d-1)
            # Check in the original, undivided Type-I equations.
            Ps=[conv([1,-4,1],u,d) for u in (U0,U1,U2)]
            Ps[1][0]+=q[0];Ps[2][0]+=q[1]
            W=conv(Ps[1],h[0],d-1);WH2=conv(Ps[2],h[1],d-1)
            assert all(Ps[0][j]+W[j]+WH2[j]==0 for j in range(d))
            E=q[0]**2*41**2+q[1]**2*15417**2+sum(w*w*sum(x*x for x in u) for w,u in zip([6,246,92502],[U0,U1,U2]))
            normA=dot(q,q,A);normG=dot(q,q,G)
            assert normA<=normG<=E<=kap*normA
            g=lcm(*(x.denominator for u in (U0,U1,U2) for x in u))
            target=[g*q[0],g*q[1]]
            assert gcd(*target)==g
            iv=[int(g*x) for u in (U0,U1,U2) for x in u]+target
            assert all(F(x).denominator==1 for x in iv)
            bound2=F(5)*tu**(2*d)/(1-tu**2)*E
            selected.append({'q':q,'auxiliary_divisor':str(g),'integer_vector':list(map(str,iv)),
                             'canonical_energy':str(E),'bound_squared':str(bound2)})
            counts['canonical_lifts']+=1;counts['Taylor_vanishing_coefficients']+=d
        certs.append({'d':d,'selected':selected})
    # An independent rational-target control, retaining polynomial (hence holonomic) H.
    # Its q=(2,-1) forcing series is the polynomial -(2+107t/6).
    ht1=[F(-1),-F(59,12),F(0),F(0)]
    ht2=[F(0),F(0),-F(208,3),F(107,6)]
    ft1=conv(ht1,invmu,81);ft2=conv(ht2,invmu,81)
    q=[2,-1];forced=[2*ft1[k]-ft2[k] for k in range(82)]
    assert forced[:2]==[-2,-F(107,6)] and not any(forced[2:])
    locked_energy=4*41**2+15417**2+12*(4+F(107,6)**2)
    counts.update({'control_fixed_direction':[2,-1],'control_exact_bounded_energy':str(locked_energy),
                   'base_commit':'9a95fea7ecbd854b19ec5f6fa97b6d69e9b812da',
                   'N12_proved':False,'construction_uses_target_values':False,'standard_library_only':True})
    (ROOT/'results'/'canonical_lifts.json').write_text(json.dumps({'tau_interval':[str(tl),str(tu)],'rows':certs},indent=2))
    (ROOT/'results'/'independent_verification.json').write_text(json.dumps(counts,indent=2))
    print(json.dumps(counts,indent=2))

if __name__=='__main__':main()
