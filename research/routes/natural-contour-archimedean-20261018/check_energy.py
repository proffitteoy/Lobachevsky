"""Floating-point checks of the explicitly proved equilibrium formulas."""
import sys,json,argparse
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent/'deps'))
import mpmath as mp

def run():
    mp.mp.dps=55;out=[]
    for a in map(mp.mpf,['0.5','1','2','5']):
        c=2*a+1;A=1/mp.sqrt(c*c-1)
        def rd(th):
            if th==0:return mp.mpf(0)
            return (c*mp.log(mp.cot(th/2))-mp.atanh(mp.cos(th)/c))/mp.pi*A*mp.cos(th)
        def t(th):return A*mp.sin(th)
        def V(x):
            if not x:return mp.mpf(-2)
            return mp.log(1+x*x)-2+2*x*mp.atan(1/x)+2*mp.pi*a*x
        mass=2*mp.quad(rd,[0,mp.pi/4,mp.pi/2])
        first=2*mp.quad(lambda th:t(th)*rd(th),[0,mp.pi/4,mp.pi/2])
        U0=2*mp.quad(lambda th:(mp.log(t(th))*rd(th) if th else 0),[0,mp.pi/4,mp.pi/2])
        EV=2*mp.quad(lambda th:V(t(th))*rd(th),[0,mp.pi/4,mp.pi/2])
        energy=U0+1-EV/2
        exact=a*mp.log(a)-(a+1)*mp.log(a+1)+mp.mpf('1.5')-mp.log(4)
        err=max(abs(mass-1),abs(first-mp.log((a+1)/a)/(2*mp.pi)),abs(energy-exact))
        assert err<mp.mpf('1e-45')
        out.append({'a':str(a),'mass':mp.nstr(mass,45),'first_absolute_moment':mp.nstr(first,45),'energy':mp.nstr(energy,45),'closed_energy':mp.nstr(exact,45),'max_absolute_discrepancy':mp.nstr(err,5)})
    return {'scope':'High-precision floating point normalization diagnostics; not an interval certificate. The exact energy proof is in CONTINUATION_CONTOUR_ZH.md.','results':out}

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--output',required=True);args=p.parse_args();dest=Path(args.output)
    if dest.exists():raise SystemExit('output exists')
    dest.write_text(json.dumps(run(),indent=2)+'\n')
