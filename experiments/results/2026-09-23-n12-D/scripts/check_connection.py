import mpmath as mp
import json, platform
from pathlib import Path
mp.mp.dps=80
R=[mp.mpf(1)/3,mp.mpf(1)/2,mp.mpf(2)/3]

def phi(x):
    """Frobenius coefficient jets at infinity, coefficient convention /j!."""
    u=108/x
    term=mp.mpf(1); logs=[mp.log(-1/x),mp.mpf(0),mp.mpf(0)]
    out=[mp.mpf(1),logs[0],logs[0]**2/2,logs[0]**3/6]
    for n in range(1,3000):
        v=[n-1+r for r in R]
        term*=u*mp.fprod(v)/(mp.mpf(n)**3)
        logs[0]+=sum(1/a for a in v)-3/mp.mpf(n)
        logs[1]+=-sum(1/a**2 for a in v)+3/mp.mpf(n)**2
        logs[2]+=2*sum(1/a**3 for a in v)-6/mp.mpf(n)**3
        jets=[1,logs[0],(logs[0]**2+logs[1])/2,(logs[0]**3+3*logs[0]*logs[1]+logs[2])/6]
        ds=[term*j for j in jets]
        out=[a+b for a,b in zip(out,ds)]
        if max(abs(d) for d in ds)<mp.mpf('1e-90'):return out,n
    raise RuntimeError('series did not converge')

def D(r):
    other=[rr for rr in R if rr!=r]
    return mp.fprod(mp.gamma(1+r-rr) for rr in other)/(mp.gamma(r)**2*mp.fprod(mp.gamma(1-rr) for rr in other))

rows=[]
q=mp.pi/mp.sqrt(3)
C=mp.matrix([[q*q/2,-q,1,0],[-q*q/2,0,1,0],[q*q/2,q,1,0],[-10*mp.zeta(3),-mp.pi**2/2,0,1]])
for xx in [-216,-540,-2160,-10800]:
    x=mp.mpf(xx); z=x/108
    direct=[]
    for r in R:
        other=[rr for rr in R if rr!=r]
        direct.append((-z)**r*mp.hyper([r,r,r],[1+r-rr for rr in other],z)/D(r))
    direct.append(9*z*mp.hyper([1,1,1,1],[mp.mpf(3)/2,mp.mpf(4)/3,mp.mpf(5)/3],z))
    vals,n=phi(x)
    expect=C*mp.matrix(vals)
    errors=[abs(a-b)/max(1,abs(a)) for a,b in zip(direct,expect)]
    print(xx,n,[mp.nstr(e,5) for e in errors],flush=True)
    assert max(errors)<mp.mpf('1e-70')
    rows.append({'x':xx,'terms':n,'relative_errors':[mp.nstr(e,10) for e in errors], 'F':mp.nstr(direct[-1],60)})
Path(__file__).resolve().parent.parent.joinpath('results/connection_checks.json').write_text(json.dumps({'python':platform.python_version(),'mpmath':mp.__version__,'dps':mp.mp.dps,'tests':rows,'certification':'high-precision numerical checks, not interval arithmetic'},indent=2))
