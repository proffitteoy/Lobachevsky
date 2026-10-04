import sympy as s
p,k=s.symbols('p k')
X=[s.eye(7).row(i) for i in range(7)]
for t in range(7,48):X.append(-X[t-3]-X[t-4]-X[t-7])
assert all(X[t+24]==X[t] for t in range(24))
def g(d,n):return 0 if n%d else -((-1)**((n//d)%(2)))
def periodic_sum(fn,n,r):
    rem=n.subs(p,r)%24
    return ((n-rem)/24)*sum((fn(t) for t in range(24)),s.zeros(1,7))+sum((fn(t) for t in range(rem)),s.zeros(1,7))
def kern(r,kap=1):
    c=1 if r%4==1 else -1;d=1 if r%3==1 else -1
    def h(n):return c*g(3,n)-kap*d*g(4,n)
    G=s.zeros(7)
    for j in range(7):
      row=s.zeros(1,7)
      for b in range(3):
        row+=kap**b*periodic_sum(lambda t:h(3*r-j+t)*X[(t+b*r)%24],(3-b)*p,r)
      G[j,:]=row
    return s.eye(7)+p*p*G
if __name__=='__main__':
    for r in [1,5,7,11,13,17,19,23]:
      A=kern(r)
      q=s.Poly(s.expand(A.det(method='domain-ge')),p)
      print(r,s.factor(q.as_expr()),flush=True)
