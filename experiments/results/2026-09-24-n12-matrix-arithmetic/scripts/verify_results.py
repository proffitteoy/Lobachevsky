#!/usr/bin/env python3
"""Independent finite verification; Python standard library only.
The independent coefficient generator uses multinomial, not repeated convolution.
"""
from pathlib import Path
from fractions import Fraction as F
import sys,math,json,time
ROOT=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(ROOT/'input_scripts'))
from independent_coefficients import h_coefficients,reconstruct,mod_mu,target_intervals,scaled_interval,root_interval
sys.set_int_max_str_digits(200000)
if not __debug__:raise RuntimeError('Do not run with -O')

def verify_polys(P,d,q,hs):
    assert all(len(p)<=d+1 for p in P)
    assert [mod_mu(p) for p in P]==[(0,0),(q[0],0),(q[1],0)]
    for k in range(d):
        val=F(P[0][k]) if k<len(P[0]) else F(0)
        val+=sum(F(p[j])*h[k-j] for p,h in zip(P[1:],hs) for j in range(min(k+1,len(p))))
        assert val==0

def main():
    st=time.monotonic();hs=h_coefficients(40);Ss=target_intervals();tauhi=2-root_interval(3,80)[0]
    summary={'finite_metric_cases':[],'full_order_proofs_are_in_report':True,'N12_proved':False}
    for path in sorted((ROOT/'results').glob('projected_metric_d*.json'),key=lambda p:json.loads(p.read_text())['d']):
        x=json.loads(path.read_text());d=x['d'];G=[[F(y) for y in r] for r in x['G']];verified=[]
        for v0 in x['selected']:
            v=list(map(int,v0['integer_vector']));g=int(v0['g']);q=v0['target']
            assert g==math.gcd(*v[-2:]) and v[-2:]==[g*y for y in q]
            P=reconstruct(d,v);verify_polys(P,d,[g*y for y in q],hs)
            J=sum(F(w)*sum(abs(z) for z in p) for w,p in zip([1,41,15417],P))/g
            bound=J*tauhi**d
            assert J==F(v0['exact_R1_cost']) and bound==F(v0['cauchy_bound_rational'])
            lo0,hi0=scaled_interval(q[0],Ss[0]);lo1,hi1=scaled_interval(q[1],Ss[1]);lo,hi=lo0+lo1,hi0+hi1
            assert lo<hi and (hi<0 or lo>0) and max(abs(lo),abs(hi))<bound
            n=3*d-1;w=[6]*(d-1)+[246]*(d-1)+[92502]*(d-1)+[41,15417]
            qn=sum(q[i]*q[j]*G[i][j] for i in range(2) for j in range(2))
            assert qn==sum(F(wi*y,g)**2 for wi,y in zip(w,v))==F(v0['quotient_norm_squared'])
            verified.append({'target':q,'exact_Cauchy_bound':str(bound),'interval_lower':str(lo),'interval_upper':str(hi),
                             'form_display':float((lo+hi)/2),'strictly_nonzero':True,'all_constraints_exact':True})
        a,b=[z['target'] for z in verified];det=a[0]*b[1]-a[1]*b[0];assert abs(det)==1
        summary['finite_metric_cases'].append({'d':d,'determinant':det,'verified':verified})
        print('metric',d,'det',det,'forms',[z['form_display'] for z in verified],flush=True)
    # Compact integer lifts proving surjectivity via a recurrence.
    v3=[0,45,-1,41,-6,0,1,0]
    v4=[-31500,-160275,-21789,-31501,-5404,-21789,-1240,-36,0,1,0]
    q23=[0,0,0,0,-1,0,0,1]
    q24=[0,0,0,0,0,0,-1,-4,0,0,1]
    counts=0
    for target,b3,b4 in [([1,0],v3,v4),([0,1],q23,q24)]:
        Pprev=reconstruct(3,b3);Pcur=reconstruct(4,b4)
        verify_polys(Pprev,3,target,hs);verify_polys(Pcur,4,target,hs);counts+=7
        for d in range(5,41):
            Pnew=[]
            for p1,p0 in zip(Pcur,Pprev):
                p=[0]*(d+1)
                for k,y in enumerate(p1):p[k+1]+=4*y
                for k,y in enumerate(p0):p[k+2]-=y
                Pnew.append(p)
            verify_polys(Pnew,d,target,hs);counts+=d;Pprev,Pcur=Pcur,Pnew
    summary['recurrence_cases_verified']=76;summary['recurrence_vanishing_coefficients_verified']=counts
    # The exact d=m corrected Taylor lift, independent of integer-lift recurrence.
    lift_count=0
    for d in [3,8,16,40]:
        for q in [[1,0],[0,1],[503,-534]]:
            h=[q[0]*hs[0][k]+q[1]*hs[1][k] for k in range(d)];f=[]
            for k in range(d):f.append(h[k]+(4*f[k-1] if k else 0)-(f[k-2] if k>=2 else 0))
            z=-f[d-1]/hs[0][1]
            U0=[-y for y in f[:-1]];U0[-1]+=z
            U1=[F(0)]*(d-1);U1[-1]=z;U2=[F(0)]*(d-1)
            v=U0+U1+U2+q;P=reconstruct(d,v);verify_polys(P,d,q,hs);lift_count+=1
    summary['corrected_lifts_verified']=lift_count
    summary['finite_metric_forms_verified']=sum(len(x['verified']) for x in summary['finite_metric_cases'])
    summary['metric_vanishing_coefficients_verified']=sum(2*x['d'] for x in summary['finite_metric_cases'])
    summary['seconds']=time.monotonic()-st
    (ROOT/'results'/'independent_verification.json').write_text(json.dumps(summary,indent=2))
    print('ALL PASS',summary['finite_metric_forms_verified'],'forms',counts,'recurrence coefficients',round(summary['seconds'],3),'seconds',flush=True)
if __name__=='__main__':main()
