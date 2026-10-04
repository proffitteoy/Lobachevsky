"""Fixed p61 diagnostic of the exact regular bordered block, no parameter scans."""
import contextlib,io,json,time
from pathlib import Path
with contextlib.redirect_stdout(io.StringIO()):
    import check_native_lift_absorption as f
s=f.s;X=f.X;Y=f.Y;z=f.z;p=f.p

def alph(j,zz):
    aa,bb=s.Integer(0),s.Integer(1)
    for _ in range(j):aa,bb=bb,s.expand(zz*bb-aa)
    return aa
def harmonic(N,e,zz):return s.expand(sum(alph(j,zz)/s.Integer(j)**e for j in range(1,N+1)))
def finite(A,B,shift,zz):
    eps=1 if shift==0 else -1
    return -eps*harmonic(A+shift,2,zz) if A==B else eps*(harmonic(B+shift,1,zz)-harmonic(A+shift,1,zz))/(B-A)
def basebb(F):
    return s.expand(sum(cc*(finite(6*i,6*j,0,z)+2*finite(6*i,6*j,6,-z)) for (i,j),cc in s.Poly(F,X,Y).terms()))
boundaries=[s.Integer(1),X**2+Y**2]
B=[[f.ringmod(basebb(s.expand(b*c))) for c in boundaries] for b in boundaries]
W=[[f.ringmod(f.moment(s.expand(q*b),f.W1)) for b in boundaries] for q in f.qbar]
G=f.G

def ev(pair,root):return (pair[0]+root*pair[1])%p
results=[]
for root in [8,-8]:
    gg=[[ev(e,root) for e in row] for row in G];ww=[[ev(e,root) for e in row] for row in W];bb=[[ev(e,root) for e in row] for row in B]
    pivot=(gg[0][0]*gg[1][1]-gg[0][1]*gg[1][0])%p;assert pivot
    gi=[[gg[1][1]*pow(pivot,-1,p)%p,-gg[0][1]*pow(pivot,-1,p)%p],[-gg[1][0]*pow(pivot,-1,p)%p,gg[0][0]*pow(pivot,-1,p)%p]]
    assert all(sum(gg[i][a]*gi[a][j] for a in range(2))%p==(i==j) for i in range(2) for j in range(2))
    residual=[[(bb[i][j]-sum(ww[a][i]*gi[a][b]*ww[b][j] for a in range(2) for b in range(2)))%p for j in range(2)] for i in range(2)]
    # Certify the finite inverse as a named check, not a rank search.
    witness=(residual[0][0]*residual[1][1]-residual[0][1]*residual[1][0])%p
    assert witness
    ri=[[residual[1][1]*pow(witness,-1,p)%p,-residual[0][1]*pow(witness,-1,p)%p],[-residual[1][0]*pow(witness,-1,p)%p,residual[0][0]*pow(witness,-1,p)%p]]
    assert all(sum(residual[i][a]*ri[a][j] for a in range(2))%p==(i==j) for i in range(2) for j in range(2))
    results.append({'sqrt3_root':root,'G_inverse':gi,'regular_boundary_Schur_residual':residual,'residual_inverse':ri})
out={'fixture':{'k':3,'r':2,'p':61,'source_q':[1,-2]},'B_II_pairs':B,'W_pairs':W,'two_named_embedding_inverse_checks':results,'conclusion':'At this one existing proof fixture, the whole plus next-layer regular bordered block is invertible at both places. It supplies no additional factor beyond p^(2L). This is not a positive-length band theorem.','no_prime_or_rank_scan':True,'largest_inverse_size':2}
Path(__file__).with_name('REGULAR_JOINT_RESIDUAL_CHECKS.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
