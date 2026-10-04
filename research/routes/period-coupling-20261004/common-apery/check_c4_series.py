from pathlib import Path
import contextlib,io,json
with contextlib.redirect_stdout(io.StringIO()):import check_series as v
Q=v.Q;X=v.X;ONE=v.ONE
w=v.sqrt(v.mul(v.add(ONE,v.scale(v.pw(X,2),-1)),v.add(ONE,v.scale(v.pw(X,2),-9))))
z=v.scale(v.add(v.add(ONE,v.scale(v.pw(X,2),-3)),v.scale(w,-1)),Q(1,2))
h=v.scale(v.add(v.add(v.scale(ONE,5),v.scale(v.pw(X,2),-9)),v.scale(w,3)),Q(1,8))
hinv=v.scale(v.add(v.add(v.scale(ONE,5),v.scale(v.pw(X,2),-9)),v.scale(w,-3)),Q(1,2))
assert v.mul(h,hinv)==ONE
R4=v.mul(v.R,hinv);tc4=v.pw(z,2)
U4=v.mul(R4,v.subst(v.bc,tc4));F4=v.mul(R4,v.subst(v.c,tc4))
assert F4==v.F
assert all(a.denominator==1 for a in z+R4)
for n in range(v.N+1):assert (U4[n]*v.lcm(*range(1,n//4+1))**2).denominator==1
assert v.subst(z,v.xq)[:55]==v.dil(v.xq,2)[:55]
ac2=v.subst(v.c,v.dil(v.tc,2));ac4=v.subst(v.c,v.dil(v.tc,4))
assert v.mul(v.subst(h,v.xq),ac2)[:55]==ac4[:55]
U4q=v.subst(U4,v.xq);A_E3=v.subst(v.e,v.dil(v.te,3))
assert U4q[:55]==v.mul(A_E3,v.dil(v.g(3),4))[:55]
D0=v.add(U4,v.scale(v.U,-1))
out={'N':v.N,'PASS':True,'z':list(map(str,z[:16])),'h':list(map(str,h[:16])),'R4':list(map(str,R4[:16])),'U4':list(map(str,U4[:16])),'D0':list(map(str,D0[:16])),'new_H_type':["1/3","1/3"],'rank':5,'basic_tau':'32/75','averaged_type':['1/2','1/2'],'averaged_basic_tau':'16/25'}
print(json.dumps(out,indent=2));open(str(Path(__file__).resolve().parent / 'C4_EXACT_CHECKS.json'),'w').write(json.dumps(out,indent=2)+'\n')
