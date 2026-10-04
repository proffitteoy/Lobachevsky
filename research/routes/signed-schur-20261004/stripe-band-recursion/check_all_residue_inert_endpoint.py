"""One fixed inert-prime support regression; no prime scan and no full Gram inverse.

p=29, k=3 tests the narrowest noncentral head/tail gap, namely 3 for e=5.
Exact rational moments are reduced in F_29[z]/(z^2-3). Both conjugate sources
and both offsets are tested. Run pinned off reserved core 2.
"""
from fractions import Fraction as F
from pathlib import Path
import json

p, k, L, H = 29, 3, 36, 7
ZERO, ONE = (0, 0), (1, 0)
assert 3*p > 2*L+9 and H == L-p
assert pow(3, (p-1)//2, p) == p-1
V = [(j, a) for j in range(-k, k+1) for a in range(L-12*abs(j)+1)]
low = [(a, a) for a in range(H+1)]

def xy(v):
    j, a = v
    return (12*max(j, 0)+a, 12*max(-j, 0)+a)

B = [xy((j, 0)) for j in range(-k, k+1)]

def add(x, y): return ((x[0]+y[0]) % p, (x[1]+y[1]) % p)
def neg(x): return ((-x[0]) % p, (-x[1]) % p)
def mul(x, y): return ((x[0]*y[0]+3*x[1]*y[1]) % p, (x[0]*y[1]+x[1]*y[0]) % p)
def scale(c, x): return (c*x[0] % p, c*x[1] % p)
def inv(x):
    d = pow((x[0]*x[0]-3*x[1]*x[1]) % p, -1, p)
    return (x[0]*d % p, -x[1]*d % p)
def total(xs):
    ans = ZERO
    for x in xs: ans = add(ans, x)
    return ans
def rmod(x): return x.numerator*pow(x.denominator, -1, p) % p
def pairmod(x): return tuple(rmod(a) for a in x)
def radd(x, y): return (x[0]+y[0], x[1]+y[1])
def rscale(c, x): return (c*x[0], c*x[1])

def rank(rows):
    rows = [row[:] for row in rows]
    n = len(rows)
    if not n: return 0
    r = 0
    for c in range(len(rows[0])):
        pivot = next((i for i in range(r, n) if rows[i][c] != ZERO), None)
        if pivot is None: continue
        rows[r], rows[pivot] = rows[pivot], rows[r]
        rows[r] = [mul(inv(rows[r][c]), x) for x in rows[r]]
        for i in range(r+1, n):
            if rows[i][c] != ZERO:
                coef = rows[i][c]
                rows[i] = [add(a, neg(mul(coef, b))) for a, b in zip(rows[i], rows[r])]
        r += 1
        if r == n: break
    return r

def run(A, zsign):
    Q = [ONE, (0, -zsign % p), ONE]
    count = 0
    def D(v, w):
        a,b = v; c,d = w
        den = [(a+c+A+u)*(b+d+A+u) for u in range(3)]
        return (F(1,den[0])+F(1,den[2]), F(-zsign,den[1]))
    def E(v, w):
        a,b = v; c,d = w
        return F(1,(a+c+A)*(b+d+A))
    def a0(v, w): return pairmod(rscale(p*p, D(xy(v),xy(w))))
    def e0(v, b): return (rmod(p*p*E(xy(v),b)), 0)
    def isunit(j, a):
        d = 12*abs(j); n = L-d+1
        if not 0 <= a < n: return False
        if d <= H+1: return a < p
        return a <= p-d-A or a >= p-H-A-2
    def response(f):
        U,W = f; ans = {}
        for ell in range(-k,k+1):
            C,Dd = 12*max(ell,0),12*max(-ell,0)
            delta = U-W+C-Dd
            if delta == 0: continue
            iv = pow(delta,-1,p)
            for a,coef in ((W-C,1),(U-Dd,-1)):
                if a < 0: a += p; coef *= 4
                if isunit(-ell,a):
                    key = (-ell,a)
                    ans[key] = (ans.get(key,0)+coef*iv) % p
        return {v:c for v,c in ans.items() if c}

    # Original rational leading entries and all original boundary columns.
    for v in V:
        for w in V:
            expected = ZERO
            if v[0] == -w[0]:
                d = 12*abs(v[0])
                expected = total(scale(int(v[1]+w[1]+u == p-d-A)
                    + pow(4,-1,p)*int(v[1]+w[1]+u == 2*p-d-A), q)
                    for u,q in enumerate(Q))
            assert a0(v,w) == expected, (A,zsign,'leading',v,w)
            count += 1
        for j,b in zip(range(-k,k+1),B):
            assert e0(v,b) == (int(v[0] == -j and v[1] == p-12*abs(j)-A),0)
            count += 1

    chain_ranks = []
    for j in range(k+1):
        d = 12*j; n = L-d+1
        block = [[a0((j,a),(-j,b)) for b in range(n)] for a in range(n)]
        rr = rank(block)
        unit = [a for a in range(n) if isunit(j,a)]
        assert rr == len(unit)
        assert rank([[block[a][b] for b in unit] for a in unit]) == len(unit)
        yy = [ONE if a == p-d-A else ZERO for a in range(n)]
        assert rank([row+[y] for row,y in zip(block,yy)]) == rr
        count += 3
        chain_ranks.append({'j':j,'n':n,'rank':rr,'nullity':n-rr})

    X = [response(f) for f in low]
    for f,x in zip(low,X):
        fp = (f[0]+p,f[1]+p)
        for v in V:
            raw = pairmod(rscale(p,radd(rscale(4,D(fp,xy(v))),rscale(-1,D(f,xy(v))))))
            assert raw == total(scale(c,a0(v,w)) for w,c in x.items())
            count += 1
        for b in B:
            raw = (rmod(p*(4*E(fp,b)-E(f,b))),0)
            assert raw == total(scale(c,e0(w,b)) for w,c in x.items())
            count += 1

    for f,xf in zip(low,X):
        for h,xh in zip(low,X):
            fp=(f[0]+p,f[1]+p); hp=(h[0]+p,h[1]+p)
            raw = pairmod(radd(radd(rscale(16,D(fp,hp)),rscale(-4,D(fp,h))),
                                 radd(rscale(-4,D(f,hp)),D(f,h))))
            assert raw == pairmod(rscale(9,D(f,h)))
            corr = total(scale(cf*ch,a0(v,w)) for v,cf in xf.items() for w,ch in xh.items())
            expected = ZERO
            for u,q in enumerate(Q):
                aa=f[0]+h[0]+A+u; bb=f[1]+h[1]+A+u
                rho=9-8*int(aa%12==0)-2*int(aa%12==p%12)
                expected=add(expected,scale(rho*pow(aa*bb,-1,p),q))
            assert add(raw,neg(corr)) == expected
            count += 2
    return {'A':A,'z_sign':zsign,'assertions':count,'chain_ranks':chain_ranks,
            'largest_sparse_response_support':max(map(len,X)),'all_passed':True}

out={'parameters':{'p':p,'k':k,'L':L,'H':H,'e':p%12,'residue_degree':2},
     'original_dimension':len(V),'corner_dimension':len(low),
     'full_Gram_or_inverse_constructed':False,'prime_scan':False,
     'cases':[run(A,zsign) for A in (1,7) for zsign in (1,-1)]}
out['total_assertions']=sum(c['assertions'] for c in out['cases'])
Path(__file__).with_name('ALL_RESIDUE_INERT_ENDPOINT_CHECKS.json').write_text(json.dumps(out,indent=2))
print(json.dumps(out,indent=2))
