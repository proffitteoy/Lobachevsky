import sympy as s,json
from pathlib import Path
G,L,k,t,F,U2,U4,V=s.symbols('G L k t F U2 U4 V');a=9*s.sqrt(3)/32
vp=-V+F*(G+(6*G+3*s.I*s.pi**2/4)*t)
u2p=U2+6*L*t*F
u4p=-U4-4*U2+F*(3*L+(6*L+8*s.I*s.sqrt(3)*s.pi**2/9)*t)
H=V-a*U4-(k-a)*U2;Hp=vp-a*u4p-(k-a)*u2p
expect=2*(3*a-k)*U2+(G-3*a*L)*F+6*(G-k*L)*t*F
assert s.expand(Hp+H-expect)==0
assert s.expand((Hp+H).subs(G,k*L)-2*(3*a-k)*(U2-L*F/2))==0
rho=s.symbols('rho');target=s.simplify(-s.pi**2/16+a*s.pi**2/(9*s.sqrt(3))+(rho*s.sqrt(3)-a)*s.pi**2/(18*s.sqrt(3)))
assert s.simplify(target-s.pi**2*(rho/s.Integer(18)-s.Rational(3,64)))==0
T=s.Matrix([[1,1],[0,1]]);P=s.Matrix([[1,0],[12,1]]);Q=P*T*P.inv()
assert P**2==s.Matrix([[1,0],[24,1]]) and Q==s.Matrix([[-11,1],[-144,13]])
# Original cusp divisors in order c=1,2,3,4,6,8,12,24.
p4=[0,0,2,-1,2,-4,1,0];p6=[0,0,-3,1,-3,8,-3,0];d=[3*a+b for a,b in zip(p4,p6)]
assert d[0]==d[6]==d[7]==0
res={'PASS':True,'full_transport':str(expect),'only_log_coefficient':str(6*(G-k*L)),'return_value':str(G-3*a*L),'original_target_value':str(target),'Q_matrix':list(Q),'P4_cubed_P6_cusp_orders':d,'group_claim':'Schreier kernel T->0,P->1 in the free rank2 group G12; proof in manuscript','no_positive_budget_claim':True}
p=Path(__file__).resolve().parent;(p/'RETURN_HOLOMORPHY_EXACT.json').write_text(json.dumps(res,indent=2,default=str)+'\n');print(json.dumps(res,indent=2,default=str))
