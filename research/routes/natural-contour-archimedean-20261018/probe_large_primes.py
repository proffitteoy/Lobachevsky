"""Exact first-layer local ranks for the unchanged N=12 natural determinant."""
import sys, json, math, argparse, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / 'deps'))
from flint import nmod_mat
from sympy import primerange, sqrt_mod

UA=[0,1,0,2,0,1,0,-1,0,-2,0,-1]
UB=[0,0,1,0,1,0,0,0,-1,0,-1,0]

def add(x,y,p): return ((x[0]+y[0])%p,(x[1]+y[1])%p)
def sub(x,y,p): return ((x[0]-y[0])%p,(x[1]-y[1])%p)
def mul(x,y,p): return ((x[0]*y[0]+3*x[1]*y[1])%p,(x[0]*y[1]+x[1]*y[0])%p)
def scale(x,t,p): return (x[0]*t%p,x[1]*t%p)
def inv(x,p):
    d=pow((x[0]*x[0]-3*x[1]*x[1])%p,-1,p)
    return (x[0]*d%p,-x[1]*d%p)

def cleared(n,p,a,b):
    h=(p+11)//12
    assert p>n and 12*(n-1)>=p and p*p>12*(n-1)
    seq=[(a*UA[k]%p,b*UB[k]%p) for k in range(12)]
    s1=[(0,0)]; s2=[(0,0)]
    for k in range(1,12*(h-1)+1):
        z=seq[k%12]; ik=pow(k,-1,p)
        s1.append(add(s1[-1],scale(z,ik,p),p))
        s2.append(add(s2[-1],scale(z,ik*ik%p,p),p))
    tp1=[(0,0)];tp2=[(0,0)]
    for k in range(1,12*(n-1)//p+1):
        z=seq[(p*k)%12]; ik=pow(k,-1,p)
        tp1.append(add(tp1[-1],scale(z,ik,p),p))
        tp2.append(add(tp2[-1],scale(z,ik*ik%p,p),p))
    mat=[[(0,0) for j in range(n)] for i in range(n)]
    for i in range(h):
        mat[i][i]=scale(s2[12*i],-1,p)
        for j in range(i+1,h):
            mat[i][j]=mat[j][i]=scale(sub(s1[12*j],s1[12*i],p),pow(12*(j-i),-1,p),p)
        for j in range(h,n):
            v=12*j//p
            mat[i][j]=mat[j][i]=scale(tp1[v],pow(12*(j-i),-1,p),p)
    for j in range(h,n): mat[j][j]=scale(tp2[12*j//p],-1,p)
    return h,mat

def ranks(mat,p):
    n=len(mat)
    if pow(3,(p-1)//2,p)==1:
        z=int(sqrt_mod(3,p))
        return [(1,nmod_mat([[int((x+y*z)%p) for x,y in row] for row in mat],p).rank()),
                (1,nmod_mat([[int((x-y*z)%p) for x,y in row] for row in mat],p).rank())]
    big=[[0]*(2*n) for _ in range(2*n)]
    for i in range(n):
        for j in range(n):
            x,y=mat[i][j]
            big[i][j]=big[n+i][n+j]=x
            big[i][n+j]=3*y%p
            big[n+i][j]=y
    rr=nmod_mat(big,p).rank()
    assert rr%2==0
    return [(2,rr//2)]

def run(n,a,b):
    out=[]; full=0.; improved=0.; units=0
    for p0 in primerange(n+1,12*(n-1)+1):
        p=int(p0); h,mat=cleared(n,p,a,b); rr=ranks(mat,p)
        cost=sum(f*max(0,2*(n-h)-(n-r)) for f,r in rr)
        full+=4*(n-h)*math.log(p); improved+=cost*math.log(p)
        if all(r==n for _,r in rr):units+=1
        out.append({'p':p,'head':h,'ranks':rr,'nullities':[n-r for f,r in rr],'max_cost_exponent':4*(n-h),'rank_improved_cost_exponent':cost})
    return {'n':n,'direction_ab':[a,b],'large_prime_upper_coefficient':full/n**2,'rank_improved_upper_coefficient':improved/n**2,'units':units,'primes':len(out),'rows':out}

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--orders',nargs='+',type=int,default=[20,40,80]);ap.add_argument('--a',type=int,default=10);ap.add_argument('--b',type=int,default=-24);ap.add_argument('--output',required=True);args=ap.parse_args()
    dest=Path(args.output)
    if dest.exists():raise SystemExit('output exists')
    allres=[]
    for n in args.orders:
        t=time.monotonic();r=run(n,args.a,args.b);r['seconds']=time.monotonic()-t;allres.append(r)
        print(json.dumps({k:v for k,v in r.items() if k!='rows'}),flush=True)
    dest.write_text(json.dumps({'scope':'Finite exact local residue-field ranks only; not a rational-period relation test.','results':allres},indent=2)+'\n')
