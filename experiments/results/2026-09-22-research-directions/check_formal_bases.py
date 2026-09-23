"""Exact rational tests in the odd distribution quotient. No value independence is assumed."""
from math import gcd
from sympy import Matrix, factorint, totient
from sympy.polys.matrices import DomainMatrix

def relation_rows(N):
    m=(N-1)//2
    def add(row,a,v):
        a %= N
        if a==0 or 2*a==N:return
        if 2*a>N:a,v=N-a,-v
        row[a-1]+=v
    rows=[]
    for p in factorint(N):
        for a in range(N//p):
            r=[0]*m
            add(r,p*a,1)
            for j in range(p):add(r,a+j*(N//p),-p)
            if any(r): rows.append(r)
    return rows

def rank(rows,n):
    if not rows:return 0
    return len(DomainMatrix.from_Matrix(Matrix(rows)).rref()[1])

def check(N):
    m=(N-1)//2; d=int(totient(N))//2
    R=relation_rows(N)
    r=rank(R,m)
    U=[[int(j==a-1) for j in range(m)] for a in range(1,m+1) if gcd(a,N)==1]
    C=[[int(j==a-1) for j in range(m)] for a in range(1,d+1)]
    return N,m-r,rank(R+U,m)-r,rank(R+C,m)-r,d

if __name__=='__main__':
    import sys,json,time
    lo,hi=(map(int,sys.argv[1:3]) if len(sys.argv)>2 else (3,150))
    t=time.time();bad=[]
    for N in range(lo,hi+1):
        v=check(N)
        if len(set(v[1:]))>1:
            print('ANOMALY',v,flush=True);bad.append(v)
        if N%20==0: print('through',N,'seconds',round(time.time()-t,2),flush=True)
    print('bad',bad)
