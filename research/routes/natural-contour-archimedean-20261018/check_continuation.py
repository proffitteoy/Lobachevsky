"""Independent finite checks for the route-four continuation."""
import sys, json, math, argparse
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent/'deps'))
from flint import arb,acb,arb_mat,fmpq,fmpq_mat,ctx
from sympy import primerange
from probe_large_primes import cleared,ranks,UA,UB

def valint(x,p):
    x=abs(int(x));v=0
    if x==0:return None
    while x%p==0:x//=p;v+=1
    return v

def original_parts(n,a,b):
    s1a=[fmpq(0)];s1b=[fmpq(0)];s2a=[fmpq(0)];s2b=[fmpq(0)]
    for k in range(1,12*(n-1)+1):
        s1a.append(s1a[-1]+fmpq(a*UA[k%12],k));s1b.append(s1b[-1]+fmpq(b*UB[k%12],k))
        s2a.append(s2a[-1]+fmpq(a*UA[k%12],k*k));s2b.append(s2b[-1]+fmpq(b*UB[k%12],k*k))
    A=[[fmpq(0)]*n for _ in range(n)];B=[[fmpq(0)]*n for _ in range(n)]
    for i in range(n):
        A[i][i]=-s2a[12*i];B[i][i]=-s2b[12*i]
        for j in range(i+1,n):
            A[i][j]=A[j][i]=(s1a[12*j]-s1a[12*i])/(12*(j-i))
            B[i][j]=B[j][i]=(s1b[12*j]-s1b[12*i])/(12*(j-i))
    return A,B

def rational_mod(x,p):
    assert int(x.q)%p
    return int(x.p)%p*pow(int(x.q),-1,p)%p

def local_checks():
    records=[];entries=0;unit_pairs=0
    for n in [4,5,6,8]:
        a,b=10,-24;A,B=original_parts(n,a,b)
        normmat=[A[i]+[3*x for x in B[i]] for i in range(n)]+[B[i]+A[i] for i in range(n)]
        norm=fmpq_mat(normmat).det();assert norm
        for pp in primerange(n+1,12*(n-1)+1):
            p=int(pp)
            if p<=3 or p*p<=12*(n-1):continue
            h,C=cleared(n,p,a,b)
            for i in range(n):
                for j in range(n):
                    fac=p**((i>=h)+(j>=h))
                    assert C[i][j]==(rational_mod(A[i][j]*fac,p),rational_mod(B[i][j]*fac,p))
                    entries+=1
            rr=ranks(C,p);unit=all(r==n for _,r in rr)
            if unit:
                vn=valint(norm.p,p)-valint(norm.q,p)
                assert vn==-4*(n-h)
                unit_pairs+=1
            records.append({'n':n,'p':p,'unit_at_all_places':unit})
    return {'exact_entry_comparisons':entries,'exact_norm_valuation_checks':unit_pairs,'records':records}

def total_gram(i,j):
    if i==j:return arb(2).zeta()-sum(arb(1)/(k*k) for k in range(1,i+1))
    lo,hi=sorted([i,j])
    return sum(arb(1)/k for k in range(lo+1,hi+1))/(hi-lo)

def tail_gram(i,j,n):
    if i==j:return arb(2).zeta(arb(n+i+1))
    lo,hi=sorted([i,j])
    return sum(arb(1)/k for k in range(n+lo+1,n+hi+1))/(hi-lo)

def singular_models():
    ctx.prec=350;out=[]
    for d in range(4):
        k=d+1;cc=[(-1)**i*math.comb(d,i) for i in range(k)]
        G=[[total_gram(i,j) for j in range(k)] for i in range(k)]
        vv=[sum(G[i][j]*cc[j] for j in range(k)) for i in range(k)]
        aa=[arb(cc[i])/vv[i] for i in range(k)]
        B=[[aa[i]*G[i][j] for j in range(k)] for i in range(k)]
        P=[[(arb(1) if i==j else arb(0))-B[i][j] for j in range(k)] for i in range(k)]
        derivative=arb(1) if k==1 else sum(arb_mat([[P[i][j] for j in range(k) if j!=r] for i in range(k) if i!=r]).det() for r in range(k))
        assert not derivative.contains(0)
        vnorm=sum(arb(cc[i])*vv[i] for i in range(k));power=2*d+1
        C=derivative*math.factorial(d)**2/(power*vnorm)
        values=[]
        for n in [40,160,640,2560]:
            Gn=[[G[i][j]-tail_gram(i,j,n) for j in range(k)] for i in range(k)]
            delta=arb_mat([[(arb(1) if i==j else arb(0))-aa[i]*Gn[i][j] for j in range(k)] for i in range(k)]).det()
            assert not delta.contains(0)
            normalized=delta*n**power/C
            values.append({'n':n,'ratio_to_predicted_asymptotic':str(normalized)})
        assert abs(float(normalized.mid())-1)<0.012
        out.append({'zero_order':d,'kappa':power,'simple_eigenvalue_derivative':str(derivative),'predicted_constant':str(C),'values':values})
    return out

def cheb_u(k,z):
    if k==0:return acb(1)
    u,v=acb(1),2*z
    for j in range(1,k):u,v=v,2*z*v-u
    return v

def contour_checks():
    ctx.prec=220;out=[]
    for N,q in [(3,[1]),(5,[1,-2]),(8,[1,-2]),(12,[-7,17])]:
        aa=[a for a in range(1,(N+1)//2) if math.gcd(a,N)==1]
        assert len(q)==len(aa)
        sn=(2*arb.pi()/N).sin();Q=sum(abs(x) for x in q)
        U=[sum(arb(qa)*(2*arb.pi()*a*k/N).sin()/sn for a,qa in zip(aa,q)) for k in range(N)]
        xi=sum(U[k]*arb(2).zeta(arb(k)/N) for k in range(1,N))/(N*N)
        cutoff=arb(20*N);theta=2*arb.pi()*min(a for a,qa in zip(aa,q) if qa)/N
        tail=Q/sn*(-theta*cutoff).exp()/(theta*cutoff*cutoff)
        def mu(z):
            c=(arb.pi()*z/N).cosh()
            return sum(qa*cheb_u(N-2*a-1,c) for a,qa in zip(aa,q))/cheb_u(N-1,c)/sn
        def mu_away(z):
            return sum(qa*(-2*arb.pi()*a*z/N).exp()*(1-(-2*arb.pi()*(1-arb(2)*a/N)*z).exp()) for a,qa in zip(aa,q))/(1-(-2*arb.pi()*z).exp())/sn
        for i,j in [(1,1),(1,2),(2,3)]:
            ai,aj=N*i,N*j
            def integrand(z,_):
                return mu(z)*(ai*aj-z*z)/((ai*ai+z*z)*(aj*aj+z*z))
            def integrand_away(z,_):
                return mu_away(z)*(ai*aj-z*z)/((ai*ai+z*z)*(aj*aj+z*z))
            value=acb.integral(integrand,0,1,rel_tol=arb('1e-42'),abs_tol=arb('1e-45'),eval_limit=50000)+acb.integral(integrand_away,1,cutoff,rel_tol=arb('1e-42'),abs_tol=arb('1e-45'),eval_limit=50000)
            if i==j:target=xi-sum(U[k%N]/(k*k) for k in range(1,N*i+1))
            else:target=sum(U[k%N]/k for k in range(N*i+1,N*j+1))/(N*(j-i))
            enclosed=value.real+arb(0,tail)
            if not (value.is_finite() and enclosed.overlaps(target)):
                print('CONTOUR DEBUG',N,i,j,'integral',value,'target',target,'tail',tail,flush=True)
                raise AssertionError('contour identity interval check failed')
            assert abs(float((enclosed-target).mid()))<1e-35
            out.append({'N':N,'q':q,'indices':[i,j],'contour_interval':str(enclosed),'finite_period_interval':str(target),'tail_upper':str(tail),'overlap':True})
    return out

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--output',required=True);args=p.parse_args();dest=Path(args.output)
    if dest.exists():raise SystemExit('output exists')
    results={'scope':'Finite checks; full statements are proved in the accompanying manuscripts.'}
    results['local']=local_checks();print('exact local checks complete',flush=True)
    results['singular_models']=singular_models();print('singular infinite-operator models complete',flush=True)
    results['contour']=contour_checks();print('contour identities complete',flush=True)
    results['passed']=True
    dest.write_text(json.dumps(results,indent=2,ensure_ascii=False)+'\n')
