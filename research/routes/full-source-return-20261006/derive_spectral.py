import sympy as s, json
from pathlib import Path
K=6
a=s.symbols('a',nonzero=True)
def mul(f,g):
    return [s.expand(sum(f[j]*g[k-j] for j in range(k+1))) for k in range(K)]
def inv(f):
    g=[1/f[0]]
    for k in range(1,K):g.append(s.expand(-sum(f[j]*g[k-j] for j in range(1,k+1))/f[0]))
    return g
def power(f,n):
    if n<0:return power(inv(f),-n)
    g=[s.Integer(1)]+[s.Integer(0)]*(K-1)
    for _ in range(n):g=mul(g,f)
    return g
ch=[1/s.factorial(2*j) for j in range(K)]
ch2=[2**(2*j)/s.factorial(2*j) for j in range(K)]
chhalf=[s.Rational(1,2**(2*j))/s.factorial(2*j) for j in range(K)]
shc=[s.Rational(1,2**(2*j))/s.factorial(2*j+1) for j in range(K)]
u=ch[:];v=ch2[:];u[0]=v[0]=a
A=mul(mul(mul(chhalf,ch),power(u,6)),mul(power(shc,-11),inv(v)))
A=[s.factor(128*x) for x in A]
print(A)
Path(__file__).with_name('spectral_coefficients.json').write_text(json.dumps({'variable':'a=1-cos(2*pi*xi)','series':'y^11 f(exp(y))/g(exp(y))','even_coefficients':[str(x) for x in A]},indent=2)+'\n')
