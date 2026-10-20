from __future__ import annotations
import json, math
from pathlib import Path
import numpy as np

ROOT=Path(__file__).resolve().parent
P=3121
R0=2421

def conv(a,b,m):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]=(c[i+j]+x*y)%m
    return c

def rank_null(a,p):
    a=a.copy()%p
    piv=[]; rr=0
    for col in range(a.shape[1]):
        nz=np.flatnonzero(a[rr:,col])
        if not len(nz):continue
        k=rr+int(nz[0]);a[[rr,k]]=a[[k,rr]]
        a[rr]=a[rr]*pow(int(a[rr,col]),-1,p)%p
        fac=a[:,col].copy();fac[rr]=0
        a=(a-fac[:,None]*a[rr])%p
        piv.append(col);rr+=1
        if rr==a.shape[0]:break
    free=[x for x in range(a.shape[1]) if x not in piv]
    null=[]
    for f in free:
        z=np.zeros(a.shape[1],dtype=np.int64);z[f]=1
        for i,k in enumerate(piv):z[k]=-a[i,f]%p
        null.append(z)
    return rr,null

def solve_det(a,b,m):
    n=len(a);a=np.concatenate((a.copy()%m,b.copy()%m),axis=1)
    det=1
    for i in range(n):
        nz=[j for j in range(i,n) if math.gcd(int(a[j,i]),m)==1]
        assert nz
        j=nz[0]
        if j!=i:a[[i,j]]=a[[j,i]];det=-det
        v=int(a[i,i]);det=det*v%m
        a[i]=a[i]*pow(v,-1,m)%m
        f=a[:,i].copy();f[i]=0
        a=(a-f[:,None]*a[i])%m
    assert np.array_equal(a[:,:n],np.eye(n,dtype=np.int64))
    return a[:,n:],det%m

def moment(poly,a,b,m):
    return sum(int(c)*pow(a+j+1,-1,m)*pow(b+j+1,-1,m) for j,c in enumerate(poly))%m

def original(m,r):
    d=19
    rp=[-1,3*r,-1]; dp=[1,0,-1,0,1]
    sp=[5,3*r,-4,-3*r,3]
    wp=conv(dp,sp,m);zp=conv(rp,sp,m)
    hp=[29,-99*r,140,-21*r,3]
    ids=[(i,j) for i in range(d) for j in range(i,d)]
    inside=[[(i,j,1)] if i==j else [(i,j,1),(j,i,1)] for i,j in ids]
    border=[[(0,0,1)],[(12,0,1),(0,12,1)]]
    wmom=[[moment(wp,a,b,m) for b in range(2*d-1)] for a in range(2*d-1)]
    G=np.array([[sum(ci*cj*wmom[a+c][b+d0] for a,b,ci in x for c,d0,cj in y)%m for y in inside] for x in inside],dtype=np.int64)
    J=np.array([[sum(ci*cj*moment(zp,a+c,b+d0,m) for a,b,ci in x for c,d0,cj in y)%m for y in border] for x in inside],dtype=np.int64)
    # u_k=(zeta^k-zeta^-k)/(zeta-zeta^-1). For M=12, u_2=sqrt(3), u_3=2.
    u=[0,1,r,2,r,1,0,-1,-r,-2,-r,-1]
    def uq(k):return (u[k%12]-2*u[(5*k)%12])%m
    def g0(a,b):
        assert a%12==b%12==0
        if a==b:return -sum(uq(k)*pow(k,-1,m)**2 for k in range(1,a+1))%m
        if a>b:a,b=b,a
        return sum(uq(k)*pow(k,-1,m) for k in range(a+1,b+1))*pow(b-a,-1,m)%m
    def e0(a,b):return (24*g0(a,b)+moment(hp,a,b,m))%m
    E=np.array([[sum(ci*cj*e0(a+c,b+d0) for a,b,ci in x for c,d0,cj in y)%m for y in border] for x in border],dtype=np.int64)
    return G,J,E,ids

def run():
    p=P
    G,J,E,ids=original(p,R0)
    rank,ker=rank_null(G,p)
    assert rank==189 and len(ker)==1
    z=ker[0];assert not np.any(G@z%p)
    f0=z@J%p
    assert np.any(f0)
    j=int(np.flatnonzero(z)[-1]); keep=[i for i in range(190) if i!=j]
    m=p*p;r=(R0+(((3-R0*R0)//p)*pow(2*R0,-1,p)%p)*p)%m
    assert r*r%m==3
    G,J,E,ids=original(m,r)
    aa=G[np.ix_(keep,keep)];rhs=np.concatenate((G[keep,j,None],J[keep]),axis=1)
    sol,detA=solve_det(aa,rhs,m)
    assert np.array_equal(aa@sol%m,rhs%m)
    delta=int((G[j,j]-G[j,keep]@sol[:,0])%m)
    f=(J[j]-G[j,keep]@sol[:,1:])%m
    e=(E-J[keep].T@sol[:,1:])%m
    assert delta%p==0 and delta%m!=0
    f1,f2=map(int,f)
    coupling=(f1*f1*int(e[1,1])-f1*f2*(int(e[0,1])+int(e[1,0]))+f2*f2*int(e[0,0]))%m
    assert coupling%p!=0
    n,L,a,b=map(int,(ROOT/'plus.det').read_text().split())
    det_frozen=(a+r*b)%m*pow(pow(L%m,n,m),-1,m)%m
    det_actual=detA*delta%m
    assert det_frozen==det_actual
    lead=(-coupling*pow(delta//p,-1,p))%p
    out={
       'object':{'M':12,'q':[1,-2],'regularizer':'S=S0+3D','n':1,'d':19,'symmetry':'plus','internal_dimension':190,'boundary_dimension':2},
       'prime':p,'sqrt3_mod_p':R0,'sqrt3_mod_p2':r,
       'rank_G_mod_p':rank,'pivot_removed_index':j,'pivot_removed_monomial':ids[j],
       'kernel_J_mod_p':[int(x) for x in f0],
       'delta_mod_p2':delta,'delta_over_p_mod_p':delta//p,
       'F_effective_mod_p':[int(x%p) for x in f],
       'E_effective_mod_p':[[int(x%p) for x in row] for row in e],
       'coupling_F_adjE_F_mod_p':coupling%p,
       'det_regular_interior_mod_p':detA%p,
       'p_times_schur_determinant_mod_p':lead,
       'actual_denominator_valuation_at_prime_ideal':1,
       'determinant_matches_frozen_mod_p2':True,
       'all_assertions_passed':True,
       'scope':'One fixed actual prime ideal and n=1; no asymptotic frequency or whole-route failure claimed.'
    }
    (ROOT/'actual_local_certificate.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(out,ensure_ascii=False,indent=2))

if __name__=='__main__':run()
