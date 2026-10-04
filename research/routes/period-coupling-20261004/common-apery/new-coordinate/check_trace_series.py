from pathlib import Path
import sys,contextlib,io,json
sys.path.insert(0,str(Path(__file__).resolve().parent / '..'))
with contextlib.redirect_stdout(io.StringIO()):import check_c4_series as c
v=c.v;Q=v.Q;u=v.X;one=v.ONE
I=v.inv(v.add(one,v.scale(u,-3)))
a=v.mul(v.add(v.scale(u,5),v.scale(v.pw(u,2),-12)),I)
b=v.mul(v.add(v.scale(v.pw(u,2),8),v.scale(u,-1)),I)
d=v.mul(v.add(v.scale(v.pw(u,2),4),v.scale(u,-1)),I)
Ss=[v.scale(one,3),v.scale(a,-1),v.add(v.pw(a,2),v.scale(b,-2))]
for k in range(3,61):Ss.append(v.scale(v.add(v.add(v.mul(a,Ss[-1]),v.mul(b,Ss[-2])),v.mul(d,Ss[-3])),-1))
def trace(f):
 out=v.Z[:]
 for f0,S in zip(f,Ss):out=v.add(out,v.scale(S,f0))
 return out
D=v.add(v.add(v.add(v.add(one,v.scale(u,2)),v.scale(v.pw(u,2),2)),v.scale(v.pw(u,3),-2)),v.pw(u,4));uv=v.mul(u,v.inv(D))
res={}
for name,f in [('V',v.V),('U4',c.U4),('F',v.F),('R',v.R)]:
 tr=trace(f);tv=v.subst(tr,uv)
 res[name]={'u':list(map(str,tr[:21])),'v':list(map(str,tv[:21]))}
for name in ['V','U4']:
 for n,s0 in enumerate(res[name]['v']):assert (Q(s0)*v.lcm(*range(1,n+1))**2).denominator==1
print(json.dumps(res,indent=2));open(str(Path(__file__).resolve().parent / 'TRACE_SERIES_EXACT.json'),'w').write(json.dumps(res,indent=2)+'\n')
