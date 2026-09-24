#!/usr/bin/env python3
"""Exact two-dimensional quotient metric and Gauss reduction.
Uses only rational Taylor coefficients; no target evaluation, CF oracle, or LLL.
"""
from fractions import Fraction as F
from pathlib import Path
import sys,math,json,subprocess,time,argparse
ROOT=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(ROOT/'input_scripts'))
from direct_type_i import matrix,reconstruct
sys.set_int_max_str_digits(200000)

def dot(v,w,G):return sum(F(v[i])*w[j]*G[i][j] for i in range(2) for j in range(2))
def gauss(G):
    a,b=[1,0],[0,1];steps=0
    while True:
        steps+=1;aa=dot(a,a,G);bb=dot(b,b,G)
        if bb<aa:a,b=b,a;aa,bb=bb,aa
        ab=dot(a,b,G)
        q=(ab/aa+F(1,2)).__floor__()
        if q==0:break
        b=[x-q*y for x,y in zip(b,a)]
        if steps>10000:raise RuntimeError('Gauss reduction did not terminate')
    assert abs(a[0]*b[1]-a[1]*b[0])==1
    assert dot(a,a,G)<=dot(b,b,G) and 2*abs(dot(a,b,G))<=dot(a,a,G)
    return [a,b],steps

def analyze(d):
    st=time.monotonic();rows=matrix(d,d);n=len(rows[0]);C=[r[:-2] for r in rows];T=[r[-2:] for r in rows]
    w=[6]*(d-1)+[246]*(d-1)+[92502]*(d-1)+[41,15417];L=math.lcm(*w)
    CT=[[v*(L//wi) for v,wi in zip(r,w[:-2])] for r in C]
    B=[[sum(x*y for x,y in zip(CT[i],CT[j])) for j in range(d)] for i in range(d)]
    aug=[B[i]+T[i] for i in range(d)];inp=f'{d} 2\n'+'\n'.join(' '.join(map(str,r)) for r in aug)+'\n'
    run=subprocess.run([str(ROOT/'scripts/solve_gmp')],input=inp,text=True,capture_output=True,check=True,timeout=30)
    Z=[[F(x) for x in r.split()] for r in run.stdout.strip().splitlines()];assert len(Z)==d
    assert all(sum(B[i][k]*Z[k][j] for k in range(d))==T[i][j] for i in range(d) for j in range(2))
    G=[[F(w[-2+i]**2 if i==j else 0)+L**2*sum(T[k][i]*Z[k][j] for k in range(d)) for j in range(2)] for i in range(2)]
    assert G[0][1]==G[1][0] and G[0][0]>0 and G[0][0]*G[1][1]>G[0][1]**2
    directions,steps=gauss(G);selected=[]
    den=10**80;slo=F(math.isqrt(3*den*den),den);tauhi=2-slo
    for q in directions:
        z=[sum(Z[k][i]*q[i] for i in range(2)) for k in range(d)]
        u=[-F(L**2,wi**2)*sum(C[k][j]*z[k] for k in range(d)) for j,wi in enumerate(w[:-2])]
        assert all(sum(x*y for x,y in zip(r,u))+sum(x*y for x,y in zip(t,q))==0 for r,t in zip(C,T))
        g=math.lcm(*(x.denominator for x in u));v=[int(g*x) for x in u]+[g*x for x in q]
        assert math.gcd(*v[-2:])==g and all(sum(x*y for x,y in zip(r,v))==0 for r in rows)
        assert sum((F(wi)*x)**2 for wi,x in zip(w,u+q))==dot(q,q,G)
        P=reconstruct(d,v);J=sum(F(wei)*sum(abs(x) for x in p) for wei,p in zip([1,41,15417],P))/g
        bound=J*tauhi**d
        selected.append({'target':q,'g':str(g),'integer_vector':list(map(str,v)),
                        'quotient_norm_squared':str(dot(q,q,G)),
                        'exact_R1_cost':str(J),'cauchy_bound_rational':str(bound),
                        'cauchy_bound_display':float(bound),'log_bound_over_d':(math.log(bound.numerator)-math.log(bound.denominator))/d})
    determinant=G[0][0]*G[1][1]-G[0][1]**2
    det_data=json.loads((ROOT/'results'/f'matrix_d{d}.json').read_text())
    ratio=F(int(det_data['weighted_integer_gram_determinant']),int(det_data['weighted_auxiliary_integer_gram_determinant']))*(41*15417)**2
    assert determinant==ratio
    out={'d':d,'G':[[str(x) for x in r] for r in G],'det_G':str(determinant),'steps':steps,'selected':selected,
         'target_determinant':directions[0][0]*directions[1][1]-directions[0][1]*directions[1][0],
         'weighted_quotient_log_covolume':.5*(math.log(determinant.numerator)-math.log(determinant.denominator)),
         'source':'rational Taylor coefficients only; no values S_i used', 'seconds':time.monotonic()-st}
    (ROOT/'results'/f'projected_metric_d{d}.json').write_text(json.dumps(out,indent=2))
    print(json.dumps({'d':d,'targets':directions,'bounds':[s['cauchy_bound_display'] for s in selected],'det':out['target_determinant'],'seconds':out['seconds']}),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--degrees',default='8,12,16,20,24,32,40');a=p.parse_args()
    for d in map(int,a.degrees.split(',')):analyze(d)
