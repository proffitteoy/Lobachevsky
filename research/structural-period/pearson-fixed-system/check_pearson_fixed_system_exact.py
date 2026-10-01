#!/usr/bin/env python3
"""Original exact QA for sourced Pearson and fixed Christoffel/Geronimus state."""
from fractions import Fraction as F
from math import comb
from collections import Counter
import json

checks=Counter()
def trim(a):
    a=list(map(F,a))
    while len(a)>1 and not a[-1]:a.pop()
    return a
def add(a,b):
    out=[F(0)]*max(len(a),len(b))
    for i,v in enumerate(a):out[i]+=v
    for i,v in enumerate(b):out[i]+=v
    return trim(out)
def scale(a,s):return trim([s*v for v in a])
def mul(a,b):
    out=[F(0)]*(len(a)+len(b)-1)
    for i,v in enumerate(a):
        for j,w in enumerate(b):out[i+j]+=v*w
    return trim(out)
def power(a,n):
    out=[F(1)]
    for _ in range(n):out=mul(out,a)
    return out
def shift(a,s):
    out=[F(0)]*len(a)
    for i,v in enumerate(a):
        for j in range(i+1):out[j]+=v*comb(i,j)*s**(i-j)
    return trim(out)
def derivative(a):return trim([i*a[i] for i in range(1,len(a))] or [0])
def at(a,x):
    out=F(0)
    for v in reversed(a):out=out*x+v
    return out
def divrem(a,b):
    a=trim(a);b=trim(b);q=[F(0)]*max(1,len(a)-len(b)+1)
    while a!=[0] and len(a)>=len(b):
        k=len(a)-len(b);v=a[-1]/b[-1];q[k]=v
        a=add(a,[0]*k+scale(b,-v))
    return trim(q),a
def grid(M,n):
    out=[F(1)]
    for k in range(1,n+1):out=mul(out,[(M*k)**2,1])
    return out
def bernoulli(n):
    a=[F(1)]
    for j in range(1,n+1):a.append(-sum(comb(j+1,k)*a[k] for k in range(j))/F(j+1))
    return a
BN=bernoulli(150)
def bval(n,x):return sum(F(comb(n,k))*BN[n-k]*x**k for k in range(n+1))
def me(M,c,e):return (-1)**(e+1)*M**(2*e)*sum(c[k]*bval(2*e+1,F(k,M)) for k in range(1,M))
def harm(M,c,j):return sum(F(c[k%M],k*k) for k in range(1,M*j+1))
def actual(M,c,N,J,p,X):
    even=[F(p[2*e])*(-1)**e for e in range((len(p)+1)//2)]
    num=mul(even,power(grid(M,N),6));den=grid(M,J)
    q,_=divrem(num,den)
    out=sum(v*me(M,c,e) for e,v in enumerate(q))
    dp=derivative(den)
    for j in range(N+1,J+1):
        s=-(M*j)**2;out+=at(num,s)/at(dp,s)*(X-harm(M,c,j))
    return out
def ab(M,N,J):
    am=mul([0]*4+[1],mul(power([-M*(N+1),1],6),[M*J,1]))
    ap=mul([0]*4+[1],mul(power([M*(N+1),1],6),[-M*J,1]))
    return am,ap
def pearson(M,N,J,p):
    am,ap=ab(M,N,J)
    return add(mul(am,p),scale(mul(ap,shift(p,M)),-1))
def source_state(M,c,N,J):
    v=[];z=[]
    for k in range(1,M):
        r=F(1)
        for j in range(1,N+1):r*=F((M*j)**2-k*k)**6
        for j in range(1,J+1):r/=F((M*j)**2-k*k)
        logd=-12*k*sum(F(1,(M*j)**2-k*k) for j in range(1,N+1))+2*k*sum(F(1,(M*j)**2-k*k) for j in range(1,J+1))
        v.append(c[k]*r);z.append(c[k]*r*logd)
    return v,z
def source(M,N,J,p,v,z):
    am,_=ab(M,N,J);a=mul(am,p);da=derivative(a)
    return sum((at(a,k)+k*at(da,k))*v[k-1]+k*at(a,k)*z[k-1] for k in range(1,M))
def eval_even(p,u):return sum(p[2*e]*u[e] for e in range((len(p)+1)//2))
def extend(M,N,J,u,v,z,target):
    u=u[:]
    assert J<6*N+6
    while len(u)<=target:
        e=len(u);n=e-5;p=[0]*(2*n)+[1];lp=pearson(M,N,J,p)
        lead=F(-2*M*(6*N+6+n-J))
        assert len(lp)==2*e+1 and lp[-1]==lead
        known=sum(lp[2*j]*u[j] for j in range(e))
        u.append((source(M,N,J,p,v,z)-known)/lead)
    return u
def christoffel(M,N,J,u,v,z):
    assert J>=N+2
    full=extend(M,N,J,u,v,z,10);a=M*(N+1)
    multiplier=power([a*a,0,-1],6)
    un=[eval_even([0]*(2*e)+multiplier,full) for e in range(5)]
    vn=[];zn=[]
    for k in range(1,M):
        g=F(a*a-k*k)**6;dg=-12*k*F(a*a-k*k)**5
        vn.append(g*v[k-1]);zn.append(dg*v[k-1]+g*z[k-1])
    return un,vn,zn
def geronimus(M,N,J,u,v,z):
    assert J>N
    a=M*(J+1);b=M*(N+1);vn=[];zn=[]
    for k in range(1,M):
        g=F(a*a-k*k);vn.append(v[k-1]/g)
        zn.append(z[k-1]/g+2*k*v[k-1]/g**2)
    p0=pearson(M,N,J+1,[1]);value=2*F(a)**5*F(a-b)**6
    assert at(p0,a)==value and value
    q,rem=divrem(add(p0,[-value]),[a*a,0,-1]);assert rem==[0]
    assert len(q)<=9 and all(x.denominator==1 for x in q)
    un=[(source(M,N,J+1,[1],vn,zn)-eval_even(q,u))/value]
    for e in range(1,5):un.append(a*a*un[e-1]-u[e-1])
    return un,vn,zn
def exact_state(M,c,N,J,X):
    u=[actual(M,c,N,J,[0]*(2*e)+[1],X) for e in range(5)]
    return (u,)+source_state(M,c,N,J)
def falling(M,n):
    p=[F(1)]
    for k in range(n):p=mul(p,[-M*k,1])
    return p
def falling_expansion(M,p):
    p=trim(p);out=[F(0)]*len(p)
    while p!=[0]:
        j=len(p)-1;v=p[-1];out[j]=v;p=add(p,scale(falling(M,j),-v))
    return out
def det(a):
    a=[r[:] for r in a];out=F(1)
    for i in range(len(a)):
        k=next((k for k in range(i,len(a)) if a[k][i]),None)
        if k is None:return F(0)
        if k!=i:a[i],a[k]=a[k],a[i];out=-out
        p=a[i][i];out*=p
        for k in range(i+1,len(a)):
            v=a[k][i]/p
            for j in range(i+1,len(a)):a[k][j]-=v*a[i][j]
    return out

for M in range(3,8):
 for a0 in range(1,(M+1)//2):
  c=[0]*M;c[a0]=1;c[M-a0]=-1
  for N in range(3):
   for h in range(1,4):
    J=N+h;v,z=source_state(M,c,N,J)
    for n in range(7):
     p=[0]*n+[1];lp=pearson(M,N,J,p);rhs=source(M,N,J,p,v,z)
     for X in (F(0),F(1)):
      assert actual(M,c,N,J,lp,X)==rhs
      checks['sourced_pearson_direct_constant_and_period_coefficients']+=1
    for X in (F(0),F(1)):
     state=exact_state(M,c,N,J,X);u=state[0]
     ext=extend(M,N,J,u,v,z,10)
     for e in range(5,11):
      assert ext[e]==actual(M,c,N,J,[0]*(2*e)+[1],X)
      checks['five_even_moment_reconstruction']+=1
     if J+1<6*N+6:
      assert geronimus(M,N,J,*state)==exact_state(M,c,N,J+1,X)
      checks['geronimus_fixed_state_transfer']+=1
     if h>=2:
      assert christoffel(M,N,J,*state)==exact_state(M,c,N+1,J,X)
      checks['christoffel_fixed_state_transfer']+=1

for M in (3,4,5):
 c=[0]*M;c[1]=1;c[M-1]=-1
 chi=[F(1)]
 for k in range(1,M):chi=mul(chi,power([-k,1],2))
 for N,J in ((0,1),(1,3),(2,5)):
  for n in range(5):
   p=mul(chi,falling(M,n));lp=pearson(M,N,J,p);fe=falling_expansion(M,lp);s=2*M+9
   assert len(fe)==n+s
   assert all(v==0 for v in fe[:max(0,n-1)])
   assert fe[-1]==M*(2*J-12*N-2*M-10-n)
   for X in (F(0),F(1)):assert actual(M,c,N,J,lp,X)==0
   checks['homogeneous_fixed_width_falling_recurrence']+=1

for M in (3,4,5):
 c=[0]*M;c[1]=1;c[M-1]=-1
 for targetN in range(4):
  for targeth in range(1,5):
   targetJ=targetN+targeth
   for X in (F(0),F(1)):
    N,J=0,1;state=exact_state(M,c,N,J,X)
    while N<targetN:
     state=geronimus(M,N,J,*state);J+=1
     state=christoffel(M,N,J,*state);N+=1
    while J<targetJ:state=geronimus(M,N,J,*state);J+=1
    assert state==exact_state(M,c,N,J,X)
    checks['nonsingular_full_parameter_paths']+=1
    for d in (0,1,3):
     R=d+2*targeth-2;mom=extend(M,N,J,*state,R)
     mat=[[(-1)**(d+i+j)*mom[d+i+j] for j in range(targeth)] for i in range(targeth)]
     direct=[[(-1)**(d+i+j)*actual(M,c,N,J,[0]*(2*(d+i+j))+[1],X) for j in range(targeth)] for i in range(targeth)]
     assert mat==direct and det(mat)==det(direct)
     checks['actual_paid_degree_matrix_and_determinant_reconstructions']+=1

# Construct every column of each claimed rational transfer on a free state,
# independently checking the displayed whole-matrix denominator certificates.
for M in (3,4,5,6):
 D=2*M+3
 for N,J in ((0,2),(1,3),(2,5)):
  dn=1
  for n in range(6):dn*=2*M*(6*N+6+n-J)
  a=M*(J+1);b=M*(N+1);dj=2*a**5*(a-b)**6
  for k in range(1,M):dj*=(a*a-k*k)**2
  for col in range(D):
   vector=[F(int(j==col)) for j in range(D)]
   state=(vector[:5],vector[5:M+4],vector[M+4:])
   tn=christoffel(M,N,J,*state);tj=geronimus(M,N,J,*state)
   assert all((dn*x).denominator==1 for block in tn for x in block)
   assert all((dj*x).denominator==1 for block in tj for x in block)
   checks['whole_transfer_matrix_denominator_columns']+=2

for M in (3,4):
 c=[0]*M;c[1]=1;c[M-1]=-1
 for N in (0,1,2):
  for n0 in (0,1):
   J=6*N+6+n0;estar=J-6*N-1
   for e in range(estar+1):
    p=[0]*(2*e)+[1]
    coeff=actual(M,c,N,J,p,F(1))-actual(M,c,N,J,p,F(0))
    assert coeff==(F((-1)**e) if e==estar else 0)
    checks['first_period_mode_at_pearson_resonance']+=1
   assert -2*M*(6*N+6+n0-J)==0

result={'status':'passed','counts':dict(checks),'total_counted_checks':sum(checks.values()),
'scope':'Exact finite implementation checks; general contour, source, transfer, and denominator proofs are in the report.',
'period_numerics':False,'floating_proof_steps':False}
print(json.dumps(result,ensure_ascii=False,indent=2))
