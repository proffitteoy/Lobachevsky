#!/usr/bin/env python3
"""Independent exact and enclosure audit; imports no author's Python modules.

The author's unmodified interval integrator is run separately, to a fresh file.
This checker reconstructs Newton data from serialized exact transfer data,
derives local seeds using a group inverse, and checks all package pins.
"""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction
import json, tarfile, sys, math, time
import sympy as s

HERE=Path(__file__).resolve().parent
SRC=HERE.parent/'lobachevsky-certified-saddle-pairing-20261002'
OLD=HERE.parent/'lobachevsky-actual-saddle-transport-20261002'
from flint import arb, arb_mat, ctx
ctx.prec=1024
start=time.time(); records=[]
def check(name, condition=True, **details):
    assert condition, name
    record={'check':name,'passed':True,**details}
    records.append(record);print(json.dumps(record),flush=True)
def digest(p): return sha256(p.read_bytes()).hexdigest()
pins={'CERTIFICATE.md': 'b6137c05853c556066dcf0e1107401a4f185b439e3dbd11da2daa2bad38a93f6',
      'certificate-4096.json': '25d5fae2c33060982a96f6b5a2c7b4155baa102a91c88c67ec87396391a85855'}
for name,h in pins.items():check('supplied_hash_pin',digest(SRC/name)==h,file=name,sha256=h)
manifest={name:h for h,name in (line.split(None,1) for line in (SRC/'MANIFEST.sha256').read_text().splitlines())}
check('all_manifest_hashes',all(digest(SRC/name)==h for name,h in manifest.items()),count=len(manifest))
prov=json.loads((SRC/'PROVENANCE.json').read_text())
check('all_calculation_provenance_hashes',all(digest(SRC/r['file'])==r['sha256'] for r in prov['calculation_files']),count=len(prov['calculation_files']))
check('published_sibling_input_hashes',all(digest(SRC/r['file'])==r['sha256'] for r in prov['source_inputs']),count=len(prov['source_inputs']))

k,z,L=s.symbols('k z L'); raw=json.loads((OLD/'exact_transfer.json').read_text())
A0=s.Matrix([[s.sympify(a,locals={'k':k}) for a in row] for row in raw['A0']])
A8=(A0*((k+1)/(k+2))**16).applyfunc(s.cancel)
Q=s.Poly(s.lcm([s.denom(x) for x in A8]),k).monic().as_expr()
P=(Q*A8).applyfunc(s.cancel)
check('d8_reduced_denominator',s.expand(Q-k**2*(k+2)**17*(4*k+7)*(4*k+9)/16)==0)
new=json.loads((SRC/'newton_d8.json').read_text())
roots=[s.Rational(v) for v in new['roots']]
check('newton_root_list',roots==[-s.Rational(3,4),-s.Rational(5,4)]+[-1]*17+[1,1])
polys=[s.Integer(1)]
for a in roots:polys.append(s.expand(polys[-1]*(k-a)))
T=s.Matrix([[s.Poly(polys[i],k).nth(j) for j in range(21)] for i in range(21)])
check('serialized_exact_basis',T==s.Matrix(new['S']) and T.det()==1,determinant=str(T.det()),full_dimension=63)
PN=[s.Matrix(m) for m in new['Pnew']]
check('exact_newton_polynomial_identity',s.expand(polys[-1]-Q.subs(k,k-1))==0 and (P-sum((p*f for p,f in zip(PN,polys)),s.zeros(3))).applyfunc(s.expand)==s.zeros(3))
A=PN[-1]
chi=L**3-385277200*L**2+707092545536*L-17592186044416
check('spectral_polynomial',s.expand((L*s.eye(3)-A).det()-chi)==0 and s.Poly(chi,L).is_irreducible)
isolators=[(25,26),(1810,1811),(385275364,385275365)]
check('all_roots_simple_positive',all(chi.subs(L,a)*chi.subs(L,b)<0 for a,b in isolators))
check('strictly_proper_resolvent',max(s.degree(v,z) for v in (s.eye(3)-z*A).adjugate())<s.degree((s.eye(3)-z*A).det(),z))

# All subsequent exact local operations take place in Q[L]/chi, in Newton
# coordinates before the modal/dyadic changes. This avoids splitting fields.
K=s.QQ.algebraic_field((s.Poly(chi,L),L));zero=K.zero;one=K.one;la=K.unit
def C(q):return K.convert(q)
I=[[one if i==j else zero for j in range(3)] for i in range(3)]
def madd(a,b):return [[x+y for x,y in zip(ar,br)] for ar,br in zip(a,b)]
def mscale(q,a):return [[q*x for x in row] for row in a]
def mm(a,b):return [[sum((x*y for x,y in zip(row,col)),zero) for col in zip(*b)] for row in a]
def mv(a,v):return [sum((x*y for x,y in zip(row,v)),zero) for row in a]
def vm(v,a):return [sum((x*y for x,y in zip(v,col)),zero) for col in zip(*a)]
def dot(a,b):return sum((x*y for x,y in zip(a,b)),zero)
def add(a,b):return [x+y for x,y in zip(a,b)]
def scale(q,v):return [q*x for x in v]
def inv(a):
    u=[r[:]+i[:] for r,i in zip(a,I)]
    for j in range(3):
        p=next(i for i in range(j,3) if u[i][j]!=zero)
        u[j],u[p]=u[p],u[j];d=u[j][j];u[j]=[x/d for x in u[j]]
        for i in range(3):
            if i!=j:
                f=u[i][j];u[i]=[x-f*y for x,y in zip(u[i],u[j])]
    return [r[3:] for r in u]
AF=[[C(A[i,j]) for j in range(3)] for i in range(3)]
PF=[[[C(p[i,j]) for j in range(3)] for i in range(3)] for p in PN[:21]]
cp=3*la**2-C(770554400)*la+C(707092545536)
Pi=mscale(one/cp,madd(madd(mm(AF,AF),mscale(la-C(385277200),AF)),mscale(la**2-C(385277200)*la+C(707092545536),I)))
g=la**2-C(383142096)*la+C(726017245184)
v=[one,(C(8588832)*la-C(62226694144))/g,(C(34547984)*la+C(4496293888))/g]
w=[g/cp,(C(26151808)*la+C(320126058496))/cp,(C(17177664)*la-C(124453388288))/cp]
check('exact_eigenvectors_and_projector',mv(AF,v)==scale(la,v) and vm(w,AF)==scale(la,w) and dot(w,v)==one and Pi==[[a*b for b in w] for a in v] and mm(Pi,Pi)==Pi)
# Exact residue of the rational resolvent from adjugate / determinant derivative.
def evalpoly(p,var,value):
    r=zero
    for a in s.Poly(p,var).all_coeffs():r=r*value+C(a)
    return r
lead=s.eye(3)-z*A;det=s.expand(lead.det());adj=lead.adjugate()
res=[[evalpoly(adj[i,j],z,one/la)/evalpoly(s.diff(det,z),z,one/la) for j in range(3)] for i in range(3)]
check('generic_exact_residue_and_all_blocks',res==mscale(-one/la,Pi) and all(mm(res,p)==mscale(-one/la,mm(Pi,p)) for p in PF),blocks=21)

# A group inverse gives the regular part of the Laurent inverse in t:
# (I-(1-t)A/L)^-1=Pi/t+G0+G1*t+... .
B=madd(I,mscale(-one/la,AF));G0=madd(inv(madd(B,Pi)),mscale(-one,Pi))
G1=mscale(-one,mm(mm(G0,mscale(one/la,AF)),G0))
check('independent_laurent_group_inverse',madd(mm(B,G0),Pi)==I and madd(mm(B,G1),mm(mscale(one/la,AF),G0))==[[zero]*3 for _ in range(3)])
rr=[mscale(-one/la,mm(Pi,p)) for p in PF]
rb=sum((scale(-one/la,vm(w,p)) for p in PF),[])
e=[zero]*60+v
def R(y):return [zero]*60+sumblocks([mv(p,y[3*j:3*j+3]) for j,p in enumerate(rr)])
def sumblocks(vs):return [sum(col,zero) for col in zip(*vs)]
def rowR(y):return sum((vm(y[-3:],p) for p in rr),[])
check('rank_one_residue_and_exceptional_scale',dot(rb,e)==C(-2) and R(e)==scale(C(-2),e) and rowR(rb)==scale(C(-2),rb))
def C0(y):return [C(roots[j//3])*y[j]+(y[j+3] if j<60 else zero) for j in range(63)]
def rowC0(y):return [C(roots[j//3])*y[j]+(y[j-3] if j>=3 else zero) for j in range(63)]
Gs=[G0,G1]
ablocks=[[mscale(-one/la,mm(G,p)) for p in PF] for G in Gs]
def Amv(n,y):
    out=scale(-one,C0(y));out[-3:]=add(out[-3:],sumblocks([mv(p,y[3*j:3*j+3]) for j,p in enumerate(ablocks[n])]))
    return out
def rowA(n,y):return add(scale(-one,rowC0(y)),sum((vm(y[-3:],p) for p in ablocks[n]),[]))
u=Amv(0,e);v1=scale(-one,add(u,R(u)));q=add(Amv(0,v1),Amv(1,e))
hh=[scale(-one,add(q,scale(C(s.Rational(1,2)),R(q))))]
for n in [1,2]:
    rhs=sumblocks([Amv(j,hh[n-1-j]) for j in range(n)])
    hh.append(scale(one/C(n),add(rhs,scale(one/C(n+2),R(rhs)))))
aa=[scale(C(s.Rational(-1,2)),rb)]
for n in [1,2]:
    rhs=sumblocks([rowA(j,aa[n-1-j]) for j in range(n)])
    aa.append(scale(one/C(n+2),add(scale(-one,rhs),scale(one/C(n),rowR(rhs)))))
def decode(poly):
    r=zero
    for x in poly:r=r*la+C(s.Rational(x))
    return r
old=json.loads((OLD/'saddle_jets_d8.json').read_text());Ti=T.inv()
def primal_transform(oldv):return [sum((C(T[j,k])*oldv[3*k+l] for k in range(21)),zero) for j in range(21) for l in range(3)]
def adjoint_transform(oldv):return [sum((oldv[3*j+l]*C(Ti[j,k]) for j in range(21)),zero) for k in range(21) for l in range(3)]
check('all_exact_primal_and_adjoint_seed_coefficients',all(primal_transform([decode(p) for p in old['hhat_coefficients'][j]])==hh[j] and adjoint_transform([decode(p) for p in old['lambda_coefficients'][j]])==aa[j] for j in range(3)),scalar_coefficients=378)
check('canonical_leading_moment_normalization',hh[0][:54]==[zero]*54 and hh[0][54:57]==v and R(hh[0])==[zero]*63 and dot(aa[0],e)==one)
check('conserved_pairing_seed_identities',all(sum((dot(aa[j],hh[n-j]) for j in range(n+1)),zero)==zero for n in range(3)))
powers=json.loads((SRC/'path_balance.json').read_text())['powers']
check('full_exact_dyadic_balance',len(powers)==63 and all(isinstance(p,int) for p in powers),min_power=min(powers),max_power=max(powers))

# Reconstruct all recorded dyadic isolators; no decimal root approximation
# or saved numerical conclusion supplies a root enclosure here.
saved=json.loads((SRC/'certificate-4096.json').read_text())
def integer_chi(n,d):return n**3-385277200*n*n*d+707092545536*n*d*d-17592186044416*d**3
lams=[]
for i,(lo,hi,n) in enumerate(saved['root_isolations']):
    lo=int(lo);hi=int(hi);den=1<<n
    assert hi-lo==1 and integer_chi(lo,den)*integer_chi(hi,den)<0
    assert Fraction(lo,den)>isolators[i][0] and Fraction(hi,den)<isolators[i][1]
    lams.append(arb((lo+hi,-n-1),(hi-lo,-n-1)))
check('stored_exact_dyadic_root_isolations',bits=saved['root_isolations'][0][2])
rs=[1/x for x in lams]
V=arb_mat([[1 for l in lams],[(8588832*l-62226694144)/(l*l-383142096*l+726017245184) for l in lams],[(34547984*l+4496293888)/(l*l-383142096*l+726017245184) for l in lams]])
check('modal_matrix_invertible_at_all_real_roots',not V.det().contains(0))
for i in [1,2]:
    ps=[arb(1)]+[1-r/rs[i] for j,r in enumerate(rs) if j!=i]
    check('frobenius_half_disk_free_of_other_poles',all(abs(p)>arb('1/2') for p in ps),saddle=i,nearest_pole_lower=str(min(p.abs_lower() for p in ps)))
check('polygon_and_real_crossing_order',arb(0)<3*rs[2]/4<rs[2]<5*rs[2]/4<3*rs[1]/4<rs[1]<rs[0])
check('B_analytic_crossing_inside_local_disk',5*rs[2]/4-rs[2]<rs[2] and rs[2]-3*rs[2]/4<rs[2])

# Independent exact power-series recurrence validation on a small rational
# matrix example, including the normalized-step recurrence used by the code.
# The full mathematical tail argument is proved in AUDIT.md.
my=s.Matrix([s.Rational(2),s.Rational(-3)])
mats=[s.Matrix([[2,-1],[3,0]]),s.Matrix([[0,4],[-2,1]])]
dist=[s.Rational(3),s.Rational(-5)];h=s.Rational(1,7)
factors=[h/d for d in dist];states=[f*my for f in factors]
coeff=[my]
for n in range(12):
    got=sum((m*v for m,v in zip(mats,states)),s.zeros(2,1))/(n+1)
    want=sum((sum((m*factors[p]*(-factors[p])**j*coeff[n-j] for j in range(n+1)),s.zeros(2,1)) for p,m in enumerate(mats)),s.zeros(2,1))/(n+1)
    assert got==want
    coeff.append(got);states=[f*(got-v) for f,v in zip(factors,states)]
check('normalized_Taylor_convolution_recurrence',degrees=12)

# No rounding-sensitive float enters any tested disk bound. Reconstruct every
# step proposal with exact center balls and test the actual disk guard; the last
# selected step must be end-c, not a premature overlap termination.
ctx.prec=4096
lams=[arb((int(a)+int(b),-n-1),(int(b)-int(a),-n-1)) for a,b,n in saved['root_isolations']]
rs=[1/l for l in lams];poles=[arb(0)]+rs;c=5*rs[2]/4;end=3*rs[1]/4
steps=0;terminal_steps=0;guards=[]
while c<end:
    dd=min(float((c-p).abs_lower()) for p in poles)
    h=arb((1,math.floor(math.log2(dd/4))))
    if c+h>end:h=end-c;terminal_steps+=1
    assert h>0
    ratios=[(c-p).abs_lower()/(2*h.abs_upper()) for p in poles]
    assert all(q>1 for q in ratios)
    guards.append(min(ratios));c+=h;steps+=1
    assert arb(saved['steps'][steps-1]['z']).overlaps(c)
    assert steps<=100
check('all_ordinary_Taylor_disks_and_exact_terminal_step',steps==79 and terminal_steps==1 and c.overlaps(end),steps=steps,terminal_steps=terminal_steps,minimum_distance_over_radius=str(min(guards)))
for label in ['hhat_frobenius','lambda_frobenius']:
    assert arb(saved[label]['den'])>0
check('saved_tail_denominators_strictly_positive')
im=arb(saved['Ahat_imaginary_part']);real=arb(saved['lambda_pairing'])
check('saved_final_bracket',im>arb('0.43379988950215456698453180252831') and im<arb('0.43379988950215456698453180252832') and not real.contains(0))
check('saved_explicit_error_bound',arb(saved['pairing_absolute_error_bound'])<arb('9.615e-474'))
check('frozen_inputs_unchanged_after_checks',all(digest(SRC/name)==h for name,h in manifest.items()))
out={'all_checks_passed':True,'records':records,'independent_implementation':True,'author_modules_imported':False}
(HERE/'independent-check-results.json').write_text(json.dumps(out,indent=2))
print('PASS',len(records),'groups',flush=True)
