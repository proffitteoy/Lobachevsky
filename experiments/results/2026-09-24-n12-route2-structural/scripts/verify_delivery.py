"""Standard-library independent verifier for the saved exact rational evidence.
It does not run the C++ generator or import its coefficient implementation.
Run without -O: assertions are certificate checks.
"""
from pathlib import Path
from fractions import Fraction as F
from math import comb,isqrt
import json,sys
sys.set_int_max_str_digits(1000000)
ROOT=Path(__file__).resolve().parent.parent

def independent_h(N):
    out=[[F(0)]*N for _ in range(2)]
    ak=F(1,12)
    for k in range(1,N+2):
        p1={k+2*j:(-12)**k*(-1)**j*comb(k,j) for j in range(k+1) if k+2*j<=N}
        p2={}
        for u in range(k+1):
            for v in range(k-u+1):
                j=3*k+u+2*v
                if j<=N:p2[j]=p2.get(j,0)+(-27)**k*(-2)**u*(-1)**v*comb(k,u)*comb(k-u,v)
        for row,p,A,B,C,D in [(0,p1,7,2,3,1),(1,p2,81,27,51,16)]:
            for j in range(N):out[row][j]+=ak*((A*k-B)*p.get(j,0)+F(C*k-D,2)*(p.get(j+1,0)-p.get(j-1,0)))
        ak*=F(k**3,6*(2*k+1)*(3*k+1)*(3*k+2))
    return out

def inv(A):
    N=len(A);B=[r[:]+[F(i==j) for j in range(N)] for i,r in enumerate(A)]
    for k in range(N):
        p=B[k][k];assert p
        B[k]=[x/p for x in B[k]]
        for i in range(N):
            if i!=k:
                a=B[i][k];B[i]=[x-a*y for x,y in zip(B[i],B[k])]
    return [r[N:] for r in B]

def norm(q,G):return sum(F(q[i])*q[j]*G[i][j] for i in range(2) for j in range(2))
def dot(q,r,G):return sum(F(q[i])*r[j]*G[i][j] for i in range(2) for j in range(2))
def psd(M):return M[0][0]>=0 and M[1][1]>=0 and M[0][0]*M[1][1]>=M[0][1]**2

target=[json.loads(s) for s in (ROOT/'results/target_exact.jsonl').read_text().splitlines()]
N=target[-1]['d'];h=independent_h(N)
raw=(ROOT/'results/target_input.txt').read_text().splitlines()
assert h==[[F(x) for x in raw[i+1].split()] for i in range(2)]
f=[]
for hh in h:
    ff=[]
    for k,x in enumerate(hh):ff.append(x+(4*ff[-1] if ff else 0)-(ff[-2] if len(ff)>1 else 0))
    f.append(ff)
eta=F(1,36)+F(1,246**2);delta=F(3481,8975304);equivalence=1+eta/delta
counts={'independent_Taylor_coefficients':2*N,'direct_metric_checks':0,'Gauss_basis_checks':0,'monotone_updates':0,'uniform_equivalence_checks':0}
lastH=None;lastm=F(0)
for row in target:
    d=row['d'];G=[[F(x) for x in r] for r in row['G']];H=[[F(x) for x in r] for r in row['Ghat']]
    assert psd([[G[i][j]-H[i][j] for j in range(2)] for i in range(2)])
    assert psd([[equivalence*H[i][j]-G[i][j] for j in range(2)] for i in range(2)])
    counts['uniform_equivalence_checks']+=1
    for key,metric in [('basis',G),('Ghat_basis',H)]:
        q,r=([[int(x) for x in z] for z in row[key]])
        assert abs(q[0]*r[1]-q[1]*r[0])==1
        assert 0<norm(q,metric)<=norm(r,metric) and 2*abs(dot(q,r,metric))<=norm(q,metric)
        counts['Gauss_basis_checks']+=1
    assert norm([int(x) for x in row['Ghat_basis'][0]],H)==F(row['Ghat_minimum_squared'])
    mm=F(row['Ghat_minimum_squared']);assert mm>=lastm;lastm=mm
    if lastH is not None:
        e=[F(x) for x in row['innovation']];v=F(row['innovation_variance'])
        assert [[H[i][j]-lastH[i][j] for j in range(2)] for i in range(2)]==[[e[i]*e[j]/v for j in range(2)] for i in range(2)]
        counts['monotone_updates']+=1
    lastH=H
    if d<=8:
        cs=[[F(i==0) for i in range(d)],h[0][:d],h[1][:d]];w=[6,246,92502]
        B=[[sum(cs[a][i-k]*cs[a][j-k]/w[a]**2 for a in range(3) for k in range(min(i,j,d-2)+1)) for j in range(d)] for i in range(d)]
        Bi=inv(B)
        out=[[sum(f[a][i]*Bi[i][j]*f[b][j] for i in range(d) for j in range(d))+F((41**2 if a==0 else 15417**2) if a==b else 0) for b in range(2)] for a in range(2)]
        assert out==G
        counts['direct_metric_checks']+=1

# Analytic multiplier bounds at rho=21/20, all rational and outward-safe.
rho=F(21,20);dt=(rho+1/rho)/2
X=[12*rho*(1+rho**2),F(81,2)*rho**3*(1+rho**2)]
Mb=[]
for x,a,b in [(X[0],7+3*dt,2+dt),(X[1],81+51*dt,27+16*dt)]:
    assert x<108
    val=a*x/(12*(1-x/108)**2)+b*x/(12*(1-x/108))
    assert val<200000;Mb.append(str(val))
# Enclose S_i directly by the t-Taylor series, independently of original L-values.
den=10**100;rootlo=F(isqrt(3*den**2),den);rootup=rootlo+F(1,den)
tl,tu=2-rootup,2-rootlo
K=30;intervals=[]
for hh in h:
    lo=hi=F(0)
    for k,c in enumerate(hh[:K+1]):
        a,b=c*tl**k,c*tu**k;lo+=min(a,b);hi+=max(a,b)
    tail=F(200000)*(tu/rho)**(K+1)/(1-tu/rho)
    lo-=tail;hi+=tail
    assert -3<lo<hi<0
    intervals.append([str(lo),str(hi)])
# Uniform-in-d >=40 tail theorem. Requires only the saved minimum of Ghat_40.
assert N>=40
r40=next(r for r in target if r['d']==40);m40=F(r40['Ghat_minimum_squared'])
A=4*36000000**2
bound2=F(20,3)/(1-tu**2)*(A*A*tu**80+A*512*18)/m40
assert bound2<F(7,10000)**2
cert={'base_degree':40,'Ghat_minimum_squared':str(m40),'target_intervals':intervals,
      'rho':str(rho),'H_rho_bounds':Mb,'tau_interval':[str(tl),str(tu)],
      'common_tail_bound_squared':str(bound2),'advertised_common_tail_bound':'7/10000',
      'meaning':'For every d>=40 the G_d Gauss basis has two independent integer targets, both with rigorous Hardy H^2 bounds <7/10000. This is a fixed bound, not a limit-zero theorem.',
      'N12_proved':False}
(ROOT/'results'/'uniform_tail_certificate.json').write_text(json.dumps(cert,indent=2))
counts.update({'uniform_tail_bound_all_d_ge_40':'<7/10000','N12_proved':False,'standard_library_only':True})
(ROOT/'results'/'independent_verification.json').write_text(json.dumps(counts,indent=2))
print(json.dumps(counts,indent=2))
