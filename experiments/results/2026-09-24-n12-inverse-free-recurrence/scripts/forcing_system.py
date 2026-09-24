#!/usr/bin/env python3
"""Exact, inverse-free forcing Gram construction for the fixed N=12 functions.

The coefficient recurrence is derived from (108-x) theta^3 F
-162 theta^2 F+78 theta F-12F=x. No special-value oracle is used.
Python standard library only.
"""
from __future__ import annotations
from fractions import Fraction as Q
from math import comb
from typing import Sequence

D0, D1 = 41**2, 15417**2

def add(a,b):
    c=[Q(0)]*max(len(a),len(b))
    for i,x in enumerate(a): c[i]+=x
    for i,x in enumerate(b): c[i]+=x
    while len(c)>1 and not c[-1]: c.pop()
    return c

def mul(a,b):
    c=[Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]+=x*y
    while len(c)>1 and not c[-1]: c.pop()
    return c

def scale(a,c): return [c*x for x in a]

def data(which):
    if which==1:
        nu,Y,pars=1,[-12,0,12],(7,2,3,1)
    elif which==2:
        nu,Y,pars=3,[-27,54,27],(81,27,51,16)
    else: raise ValueError('which must be 1 or 2')
    X=[0]*nu+Y
    c=add([108],scale(X,-1))
    p=mul(Y,c)
    eta=[(nu+j)*a for j,a in enumerate(Y)]
    L=max(len(p),len(mul(eta,c)),len(mul(eta,X)))-1
    N=[[[Q(0) for _ in range(3)] for _ in range(3)] for _ in range(L+1)]
    for k,z in enumerate(mul(eta,c)):
        N[k][0][1]=N[k][1][2]=z
    for k,z in enumerate(eta):
        N[k][2][0]=12*z;N[k][2][1]=-78*z;N[k][2][2]=162*z
    b=mul(eta,X)
    p=p+[0]*(L+1-len(p)); b=b+[0]*(L+1-len(b))
    return {'nu':nu,'Y':Y,'X':X,'p':p,'N':N,'b':b,'L':L,'pars':pars}

def solve3(A,b):
    A=[list(map(Q,row))+[Q(x)] for row,x in zip(A,b)]
    for k in range(3):
        piv=next((i for i in range(k,3) if A[i][k]),None)
        if piv is None: raise ArithmeticError('singular coefficient matrix')
        A[k],A[piv]=A[piv],A[k]
        v=A[k][k]; A[k]=[x/v for x in A[k]]
        for i in range(3):
            if i!=k:
                v=A[i][k]
                A[i]=[x-v*y for x,y in zip(A[i],A[k])]
    return [A[i][3] for i in range(3)]

def coefficient_residual(s,n,vs,vn):
    p,N,b,L=s['p'],s['N'],s['b'],s['L']
    rhs=[Q(0),Q(0),Q(b[n]) if n<len(b) else Q(0)]
    for j in range(1,min(n,L)+1):
        for a in range(3):
            rhs[a]+=sum(N[j][a][z]*vs[n-j][z] for z in range(3))-(n-j)*p[j]*vs[n-j][a]
    return [n*p[0]*vn[a]-sum(N[0][a][z]*vn[z] for z in range(3))-rhs[a] for a in range(3)]

def v_series(which,degree):
    s=data(which);p,N=s['p'],s['N'];vs=[]
    for n in range(degree+1):
        if n<s['nu']: vn=[Q(0)]*3
        else:
            rhs=[-r for r in coefficient_residual(s,n,vs,[Q(0)]*3)]
            mat=[[n*p[0]*(a==z)-N[0][a][z] for z in range(3)] for a in range(3)]
            vn=solve3(mat,rhs)
        assert coefficient_residual(s,n,vs,vn)==[0,0,0]
        vs.append(vn)
    return vs

def series(degree):
    hs,fs,alls=[],[],[]
    for which in (1,2):
        vs=v_series(which,degree+1);alls.append(vs)
        A,B,C,D=data(which)['pars'];h=[];f=[]
        for n in range(degree+1):
            before=vs[n-1] if n else [0]*3
            hn=A*vs[n][1]-B*vs[n][0]+Q(C,2)*(vs[n+1][1]-before[1])-Q(D,2)*(vs[n+1][0]-before[0])
            h.append(hn)
            f.append(hn+(4*f[n-1] if n else 0)-(f[n-2] if n>=2 else 0))
        hs.append(h);fs.append(f)
    return hs,fs,alls

def dot(v,w,G):return sum(Q(v[i])*w[j]*G[i][j] for i in range(2) for j in range(2))

def gauss(G):
    a,b=[1,0],[0,1]
    for _ in range(10000):
        aa,bb=dot(a,a,G),dot(b,b,G)
        if bb<aa:a,b=b,a;aa,bb=bb,aa
        k=(dot(a,b,G)/aa+Q(1,2)).__floor__()
        if k==0:
            assert dot(a,a,G)<=dot(b,b,G)
            assert 2*abs(dot(a,b,G))<=dot(a,a,G)
            assert abs(a[0]*b[1]-a[1]*b[0])==1
            return a,b
        b=[x-k*y for x,y in zip(b,a)]
    raise ArithmeticError('Gauss iteration limit')

def gram_sequence(fs):
    A=[[Q(D0),Q(0)],[Q(0),Q(D1)]]
    for n,(f,g) in enumerate(zip(*fs)):
        r=[f,g]
        for i in range(2):
            for j in range(2): A[i][j]+=12*r[i]*r[j]
        if n>=1:
            basis=gauss(A)
            yield n+1,[row[:] for row in A],basis,dot(basis[0],basis[0],A)

# A forty-dimensional rational transition, valid for n >= 7.
# State: five 3-vectors V1[n+1],...,V1[n-3]; seven 3-vectors
# V2[n+1],...,V2[n-5]; f1[n],f1[n-1],f2[n],f2[n-1].
def make_state(n,vs,fs):
    if n<7:raise ValueError('the homogeneous state starts at n=7')
    out=[]
    for which,L in ((0,5),(1,7)):
        for j in range(L): out.extend(vs[which][n+1-j])
    out.extend([fs[0][n],fs[0][n-1],fs[1][n],fs[1][n-1]])
    assert len(out)==40
    return list(map(Q,out))

def transition(n,state):
    if n<7 or len(state)!=40:raise ValueError('invalid state')
    state=list(map(Q,state));out=[];offset=0;newh=[]
    for which in (1,2):
        s=data(which);L=s['L'];p,N=s['p'],s['N'];k=n+2
        blocks=[state[offset+3*j:offset+3*j+3] for j in range(L)]
        offset+=3*L
        rhs=[Q(0)]*3
        for j in range(1,L+1):
            for a in range(3):
                rhs[a]+=sum(N[j][a][z]*blocks[j-1][z] for z in range(3))-(k-j)*p[j]*blocks[j-1][a]
        mat=[[k*p[0]*(a==z)-N[0][a][z] for z in range(3)] for a in range(3)]
        vn=solve3(mat,rhs)
        out.extend(vn)
        for old in blocks[:-1]:out.extend(old)
        A,B,C,D=s['pars']
        hn=A*blocks[0][1]-B*blocks[0][0]+Q(C,2)*(vn[1]-blocks[1][1])-Q(D,2)*(vn[0]-blocks[1][0])
        newh.append(hn)
    for i in range(2):
        f,prev=state[36+2*i:38+2*i]
        out.extend([newh[i]+4*f-prev,f])
    assert len(out)==40
    return out

if __name__=='__main__':
    import argparse,json
    p=argparse.ArgumentParser();p.add_argument('--degree',type=int,default=40);p.add_argument('--output');args=p.parse_args()
    h,f,v=series(args.degree)
    for n in range(7,args.degree):assert transition(n,make_state(n,v,f))==make_state(n+1,v,f)
    rows=[]
    for d,A,b,m in gram_sequence([ff[:args.degree] for ff in f]):
        rows.append({'d':d,'A':[[str(x) for x in r] for r in A],'basis':b,'minimum_squared':str(m)})
    result={'degree':args.degree,'recurrence_lags':[5,7],'linear_state_dimension':40,'symmetric_square_plus_Gram_dimension':823,'state_transition_checks':max(0,args.degree-7),'N12_proved':False,'rows':rows}
    if args.output:
        with open(args.output,'w') as w:json.dump(result,w,indent=2)
    print(json.dumps({k:val for k,val in result.items() if k!='rows'},indent=2))
    for row in rows:
        if row['d'] in [8,12,16,20,24,32,40,48,64,80]:print(row['d'],row['basis'])
