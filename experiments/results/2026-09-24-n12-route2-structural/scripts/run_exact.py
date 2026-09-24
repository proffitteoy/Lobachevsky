"""Run full exact checks; floating displays are never certificate premises."""
from pathlib import Path
from fractions import Fraction as F
import argparse,json,sys,subprocess,time
from series_exact import h_series
sys.set_int_max_str_digits(1000000)
ROOT=Path(__file__).resolve().parent.parent

def execute(N,model,directmax):
    if model=='target': h=h_series(N-1)
    elif model=='rational_control':
        h=[[F(0)]*N for _ in range(2)]
        # H1=-1-59t/12; H2=2H1+mu(2+107t/6), hence S2=2S1.
        h[0][0],h[0][1]=F(-1),F(-59,12)
        h[1][2],h[1][3]=F(-208,3),F(107,6)
    else: raise ValueError(model)
    inp=f'{N} {directmax}\n'+'\n'.join(' '.join(map(str,x)) for x in h)+'\n'
    (ROOT/'results'/f'{model}_input.txt').write_text(inp)
    t=time.monotonic()
    p=subprocess.run([str(ROOT/'scripts/schur_metric')],input=inp,text=True,capture_output=True,check=True,timeout=300)
    (ROOT/'results'/f'{model}_exact.jsonl').write_text(p.stdout)
    data=[json.loads(x) for x in p.stdout.splitlines()]
    eta=F(data[0]['eta']);R2=F(72)+(F(72)+246**2)/F(59,12)**2
    eps=1/R2
    for j in data:
        s=F(j['innovation_variance'])
        assert s-eta>=eps and s<=F(1,12)
    info={'model':model,'degrees':[x['d'] for x in data],
          'exact_rank_two_updates':max(0,N-2),'direct_inverse_checks':min(N,directmax)-1,
          'lifts_checked':2*(N-1),'Taylor_equations_checked':2*sum(range(2,N+1)),
          'uniform_schur_gap_checks':N-1,'uniform_gap_lower_bound':str(eps),
          'seconds':time.monotonic()-t,'N12_proved':False}
    (ROOT/'results'/f'{model}_verification.json').write_text(json.dumps(info,indent=2))
    print(json.dumps(info),flush=True)
    return data

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--degree',type=int,default=40);ap.add_argument('--direct-max',type=int,default=8);ap.add_argument('--control-degree',type=int,default=24);args=ap.parse_args()
    if args.control_degree<4: raise ValueError('control-degree must be >=4')
    execute(args.degree,'target',args.direct_max)
    execute(args.control_degree,'rational_control',args.direct_max)
