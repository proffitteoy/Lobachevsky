import sys, json, time, argparse
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / 'deps'))
from flint import arb, arb_mat, fmpq, ctx

UA = [0,1,0,2,0,1,0,-1,0,-2,0,-1]
UB = [0,0,1,0,1,0,0,0,-1,0,-1,0]

def prefixes(u, n):
    s1=s2=fmpq(0)
    h1=[s1];h2=[s2]
    for k in range(1,12*(n-1)+1):
        s1 += fmpq(u[k%12],k)
        s2 += fmpq(u[k%12],k*k)
        if k%12==0:
            h1.append(s1); h2.append(s2)
    return h1,h2

def finite_parts(n):
    a1,a2=prefixes(UA,n);b1,b2=prefixes(UB,n)
    A=[[(-a2[i] if i==j else (a1[j]-a1[i])/fmpq(12*(j-i))) for j in range(n)] for i in range(n)]
    B=[[(-b2[i] if i==j else (b1[j]-b1[i])/fmpq(12*(j-i))) for j in range(n)] for i in range(n)]
    return A,B

def run(n):
    ctx.prec=1000+30*n
    start=time.monotonic()
    xiA=arb.const_catalan()*4/3
    L3=(arb(2).zeta(arb(1)/3)-arb(2).zeta(arb(2)/3))/9
    xiB=L3*3/8
    R=xiA/xiB
    a,b=finite_parts(n)
    ans={'n':n,'precision_bits':ctx.prec,'ratio_xiA_xiB':str(R)}
    for name in ['zero_period_real_direction','positive_A','positive_B']:
        if name=='zero_period_real_direction':
            T=arb_mat([[arb(a[i][j])-R*arb(b[i][j]) for j in range(n)] for i in range(n)])
        else:
            c,xi=(a,xiA) if name=='positive_A' else (b,xiB)
            T=arb_mat([[arb(c[i][j])+(xi if i==j else 0) for j in range(n)] for i in range(n)])
        det=T.det()
        ans[name]={'nonzero':not det.contains(0),'sign':1 if det>0 else -1 if det<0 else 0,'minus_log_abs_over_n2':str(-abs(det).log()/(n*n)), 'logabs':str(abs(det).log())}
    ans['seconds']=time.monotonic()-start
    return ans

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('orders',nargs='*',type=int,default=[5,10,20,40,60])
    parser.add_argument('--output',type=Path,default=Path(__file__).parent/'signed_probe_results.json')
    args=parser.parse_args()
    if args.output.exists():raise SystemExit('output exists')
    results=[]
    for n in args.orders:
        r=run(n);results.append(r)
        print(json.dumps({'n':n,'seconds':r['seconds'],**{name:{'nonzero':r[name]['nonzero'],'sign':r[name]['sign'],'minus_log_abs_over_n2':r[name]['minus_log_abs_over_n2'][:30]} for name in ['zero_period_real_direction','positive_A','positive_B']}}),flush=True)
    out=args.output
    out.write_text(json.dumps({'warning':'Diagnostic along an exactly defined real zero-period direction; it is not assumed to be rational. Arb enclosures are rigorous, asymptotic inference is not.','results':results},ensure_ascii=False,indent=2))
