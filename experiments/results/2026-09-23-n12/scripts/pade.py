from explore import *
import mpmath as mp
mp.mp.dps=400

def solve(a,b):
    a=[list(row)+[rhs] for row,rhs in zip(a,b)];n=len(b)
    for k in range(n):
        if not a[k][k]:
            ix=next(j for j in range(k+1,n) if a[j][k]);a[k],a[ix]=a[ix],a[k]
        piv=a[k][k]
        for j in range(k,n+1):a[k][j]/=piv
        for i in range(k+1,n):
            q=a[i][k]
            if q:
                for j in range(k,n+1):a[i][j]-=q*a[k][j]
    x=[Q(0)]*n
    for i in range(n-1,-1,-1):x[i]=a[i][-1]-sum(a[i][j]*x[j] for j in range(i+1,n))
    return x

def peval(p,z):
    a=(Q(0),Q(0))
    for c in p[::-1]:a=add(mul(a,z),(c,0))
    return a

def pd(p):return [i*p[i] for i in range(1,len(p))]

def pade(n):
    mu=[Q(12*108**k,bden(k+1)) for k in range(2*n+1)]
    p=solve([[mu[i+j] for j in range(n)] for i in range(n)],[-mu[i+n] for i in range(n)])+[Q(1)]
    q=p[::-1]
    u=[sum(q[j]*mu[k-j] for j in range(k+1)) for k in range(n)]
    for k in range(n,2*n):assert sum(q[j]*mu[k-j] for j in range(n+1))==0
    return u,q

def evalS(p,q,case):
    xx,A,B=CASES[case-1];z=scale(xx,Q(1,108))
    P=peval(p,z);Qv=peval(q,z);dP=peval(pd(p),z);dQ=peval(pd(q),z)
    ff=div(P,Qv);df=div(add(mul(dP,Qv),scale(mul(P,dQ),-1)),mul(Qv,Qv))
    return scale(mul(z,add(mul(add(A,scale(B,-1)),ff),mul(mul(A,z),df))),9)

def mreal(pair,sg=1):return mp.mpf(pair[0].numerator)/pair[0].denominator+sg*mp.sqrt(3)*mp.mpf(pair[1].numerator)/pair[1].denominator

def experiment(ns):
    K=(mp.polygamma(1,mp.mpf(1)/3)-mp.polygamma(1,mp.mpf(2)/3))/9
    SS=[mp.mpf(5)/6*(9*mp.sqrt(3)*K-16*mp.catalan),135*(mp.catalan-mp.mpf(11)/16*mp.sqrt(3)*K)]
    rows=[]; details=[]
    for n in ns:
        t0=time.time();p,q=pade(n);rv=[evalS(p,q,i) for i in (1,2)]
        errs=[abs(SS[i]-mreal(rv[i])) for i in (0,1)]
        D=lcm(*[denom(x) for x in rv]);cg=sum(abs(mreal(x,-1)) for x in rv)
        budget=2*mp.log(D)+mp.log(sum(errs))+mp.log(cg)
        r=dict(n=n,log_D_over_n=log(D)/n,log_err1_over_n=float(mp.log(errs[0])/n),log_err2_over_n=float(mp.log(errs[1])/n),log_conjugate_over_n=float(mp.log(cg)/n),log_norm_upper_budget_over_n=float(budget/n),seconds=time.time()-t0)
        rows.append(r);print(r,flush=True)
        if n<=10:
            details.append(dict(n=n,p=[str(a) for a in p],q=[str(a) for a in q],S_approx=[[str(a) for a in x] for x in rv]))
        with (O/'pade_results.csv').open('w') as f:
            w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
        (O/'pade_exact.json').write_text(json.dumps(details,indent=2))
    return rows

if __name__=='__main__':experiment([1,2,3,4,5,6,8,10,12,15,20])
