"""Fixed symbolic and already-authorized regression checks; no prime scan."""
import json
from pathlib import Path
import sympy as s

x,t=s.symbols('x t')

def coefficients(k):
    return {j:(-1)**(k-j)*s.factorial(j+k-1)*s.factorial(k)*s.factorial(k-1)/(s.factorial(j)*s.factorial(j-1)*s.factorial(k-j)*s.factorial(2*k-1)) for j in range(1,k+1)}

def modq(q,p):
    a,b=s.fraction(s.cancel(q))
    return int(a)%p*pow(int(b)%p,-1,p)%p

out={'scope':'Fixed symbolic k=1,2 and existing regression (k,p)=(1,13),(3,37); no prime scan','symbolic':[],'pullbacks':[]}
for k in (1,2):
    c=coefficients(k)
    P=sum(v*t**j for j,v in c.items())
    S=sum(c[j]*c[l]/(x+j+l) for j in c for l in c)
    C=s.factorial(k)*s.factorial(k-1)/s.factorial(2*k-1)
    ode=s.expand(t*(1-t)*s.diff(P,t,2)-t*s.diff(P,t)+k*k*P)
    lhs=(x+1)*((x+1)**2-4*k*k)*S.subs(x,x+1)-(2*x+1)*(x*(x+1)-2*k*k)*S+x*(x*x-1)*S.subs(x,x-1)
    recurrence=s.cancel(lhs)
    assert ode==0 and recurrence==0
    assert s.cancel(S.subs(x,0)-C*C/(2*k))==0
    assert s.cancel(S.subs(x,1)-k*C*C/(4*k*k-1))==0
    out['symbolic'].append({'k':k,'jacobi_ode':True,'square_moment_recurrence':True,'norm_initial_values':True})
for k,p in ((1,13),(3,37)):
    c=coefficients(k)
    A=sum(modq(v,p)*t**(12*(k-j)) for j,v in c.items())
    f=t*A
    lhs=s.Poly(s.diff(t*(t**12-1)*s.diff(f,t),t)+A,t,modulus=p)
    assert lhs.is_zero
    out['pullbacks'].append({'k':k,'p':p,'twelfth_pullback_ode':True})
path=Path(__file__).with_name('SQUARE_RECURRENCE_FIXED_CHECKS.json')
path.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(out,ensure_ascii=False,indent=2))
