#!/usr/bin/env python3
"""Exact normalised saddle row and logarithmic image over the actual cubic field.
Exports finite Frobenius jets; analytic convergence follows from regular singularity.
"""
from pathlib import Path
import sympy as s,json,argparse,time
from build_connection import ROOT,theta_coefficients,Ainf
L=s.Symbol('L');chi=L**3-385277200*L**2+707092545536*L-17592186044416
K=s.QQ.algebraic_field((s.Poly(chi,L),L));zero=K.zero;one=K.one;la=K.unit

def c(v):return K.convert(v)
def ident():return [[one if i==j else zero for j in range(3)] for i in range(3)]
def madd(A,B):return [[a+b for a,b in zip(r,t)] for r,t in zip(A,B)]
def mscale(A,v):return [[a*v for a in r] for r in A]
def mmul(A,B):return [[sum((A[i][h]*B[h][j] for h in range(3)),zero) for j in range(3)] for i in range(3)]
def mv(A,v):return [sum((a*b for a,b in zip(r,v)),zero) for r in A]
def dot(u,v):return sum((a*b for a,b in zip(u,v)),zero)
def plus(u,v):return [a+b for a,b in zip(u,v)]
def scale(u,v):return [a*v for a in u]
def rowmat(v,A):return [sum((v[i]*A[i][j] for i in range(3)),zero) for j in range(3)]
def serial(a):return [str(x) for x in a.to_list()]
def svec(v):return [serial(a) for a in v]

def data(d,jet_order=2):
    cp,pp,H=theta_coefficients(d);rho=2*d+3-H;m=-rho;D=3*H
    q=[c(M[0,0]) for M in cp];P=[[[c(M[i,j]) for j in range(3)]for i in range(3)]for M in pp]
    a=[[c(Ainf[i,j])for j in range(3)]for i in range(3)];I=ident()
    # Pi = adj(la I-A)/chi'(la); v_1=1, Pi=v*w and w*v=1.
    chi1=3*la**2-770554400*la+c(707092545536)
    aa=mmul(a,a);tr=c(385277200)
    adj=madd(madd(mscale(I,la**2-tr*la+c(707092545536)),mscale(a,la-tr)),aa)
    Pi=mscale(adj,one/chi1)
    v=[Pi[i][0]/Pi[0][0] for i in range(3)];w=Pi[0]
    assert dot(w,v)==one
    assert v[2]==v[1]**2
    Dj=[madd(mscale(I,qj),mscale(Pj,-one/la))for qj,Pj in zip(q,P)]
    Ej=[mscale(Pj,one/la)for Pj in P]
    r=sum((rowmat(w,Dj[j])for j in range(H)),[])
    e=[zero]*(D-3)+v
    assert dot(r,e)==c(rho)
    def Rmv(u):return scale(e,dot(r,u))
    def rowR(u):return scale(r,dot(u,e))
    # Polynomial inverse of C_H(t): Pi/t + G0 + G1*t+... .
    # adj(la I-(1-t)A) has coefficients adj, adj1, adj2; determinant/t has d0,d1,d2.
    # adj1=(tr*la-2*s2)I + (-la+2*tr)A -2*A^2; adj2=s2 I-tr A+A^2.
    s2=c(707092545536);s3=c(17592186044416)
    adj1=madd(madd(mscale(I,tr*la-2*s2),mscale(a,-la+2*tr)),mscale(aa,c(-2)))
    adj2=madd(madd(mscale(I,s2),mscale(a,-tr)),aa)
    # det(la I-(1-t)A)=chi(la)+t*(tr*la^2-2s2*la+3s3)+t^2*(s2*la-3s3)+t^3*s3.
    d0=tr*la**2-2*s2*la+3*s3;d1=s2*la-3*s3;d2=s3
    assert d0==la*chi1
    inv={-1:Pi};maxn=max(m-1,jet_order)
    for n in range(maxn+1):
        num=mscale(adj1,la) if n==0 else (mscale(adj2,la)if n==1 else [[zero]*3 for _ in range(3)])
        num=madd(num,mscale(inv[n-1],-d1))
        if n-2>=-1:num=madd(num,mscale(inv[n-2],-d2))
        inv[n]=mscale(num,one/d0)
    # C_H inverse identity checked through each computed coefficient.
    B=madd(I,mscale(a,-one/la));C=mscale(a,one/la)
    assert mmul(B,Pi)==[[zero]*3 for _ in range(3)]
    for n in range(maxn+1):
        test=madd(mmul(B,inv[n]),mmul(C,inv[n-1]))
        assert test==(I if n==0 else [[zero]*3 for _ in range(3)])
    blocks=[];X=[[zero]*3 for _ in range(3)]
    for n in range(maxn+1):
        old=X;X=madd(X,inv[n])
        blocks.append([madd(madd(mscale(Pi,q[j]),mmul(X,Dj[j])),mmul(old,Ej[j]))for j in range(H)])
    def Amv(n,u):
        bot=[zero]*3
        for j in range(H):bot=plus(bot,mv(blocks[n][j],u[3*j:3*j+3]))
        return scale(u[3:],c(-1))+bot
    def rowA(n,u):
        ans=[zero]*D;bottom=u[-3:]
        for j in range(H):
            row=rowmat(bottom,blocks[n][j])
            if j>0:row=plus(row,scale(u[3*j-3:3*j],c(-1)))
            ans[3*j:3*j+3]=row
        return ans
    # Exceptional column and the genuine logarithmic coefficient.
    vv=[e]
    for n in range(1,m):
        rhs=[zero]*D
        for j in range(n):rhs=plus(rhs,Amv(j,vv[n-1-j]))
        vv.append(scale(plus(rhs,scale(Rmv(rhs),c(s.Rational(1,n)))),c(s.Rational(1,rho+n))))
    obs=[zero]*D
    for j in range(m):obs=plus(obs,Amv(j,vv[m-1-j]))
    h0=plus(obs,scale(Rmv(obs),c(s.Rational(-1,rho))))
    assert Rmv(h0)==[zero]*D
    exponent=2*d+2
    assert h0[:3*exponent]==[zero]*(3*exponent)
    assert h0[3*exponent:3*exponent+3]==scale(v,c(-1/s.factorial(m-1)))
    # Canonical hhat=-(m-1)! H has U-leading v*t^(2d+2)/(2d+2)!.
    hh=[scale(h0,c(-s.factorial(m-1)))]
    for n in range(1,jet_order+1):
        rhs=[zero]*D
        for j in range(n):rhs=plus(rhs,Amv(j,hh[n-1-j]))
        hh.append(scale(plus(rhs,scale(Rmv(rhs),c(s.Rational(1,n-rho)))),c(s.Rational(1,n))))
    # lambda=t^m(a0+a1*t+...), lambda(v_exception)=1.
    ar=[scale(r,c(s.Rational(1,rho)))]
    for n in range(1,jet_order+1):
        rhs=[zero]*D
        for j in range(n):rhs=plus(rhs,rowA(j,ar[n-1-j]))
        ar.append(scale(plus(scale(rhs,c(-1)),scale(rowR(rhs),c(s.Rational(1,n)))),c(s.Rational(1,m+n))))
    # Exact conserved-pairing identities, including lambda*hhat=0.
    for n in range(jet_order+1):
        assert sum((dot(ar[j],hh[n-j])for j in range(n+1)),zero)==zero
    return {'d':d,'H':H,'dimension':D,'rho':rho,'m':m,'cubic':str(chi),'field_encoding':'Each entry is descending rational coefficients in L modulo cubic; [] means zero.',
       'normalization':'v[0]=1; hhat_U=t^(2d+2)*v/(2d+2)!+...; N=hhat*ellhat; ellhat=-2*pi*i*lambda/(m-1)!; lambda=t^m*sum a_n*t^n.',
       'v':svec(v),'w':svec(w),'lambda_coefficients':[svec(vv)for vv in ar],
       'hhat_coefficients':[svec(vv)for vv in hh],
       'all_exact_checks_passed':True}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--d',required=True,type=int);p.add_argument('--jet-order',type=int,default=2);args=p.parse_args()
    start=time.time();out=data(args.d,args.jet_order)
    path=ROOT/f'saddle_jets_d{args.d}.json';path.write_text(json.dumps(out,indent=2))
    print(json.dumps({'path':str(path),'d':args.d,'dimension':out['dimension'],'rho':out['rho'],'exact_checks':True,'elapsed':time.time()-start}))
