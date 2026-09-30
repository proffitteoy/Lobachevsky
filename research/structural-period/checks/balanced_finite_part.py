import mpmath as mp
from math import comb
mp.mp.dps=90
M=4;t=mp.mpf('0.17');J=100
b=[(-1)**j*comb(M,j) for j in range(M+1)]
c=[mp.mpf(1)]
for m in range(1,J+1): c.append(t**m*sum(b[j]*c[m-j] for j in range(1,min(M,m)+1))/(1-t**m))
D=[mp.mpf(1)]
for m in range(1,J+1):D.append(D[-1]*(1-t**m))
eta=D[-1]**(-M)
def h(m):return eta*sum(c[j]/(1-t**(j-m)) for j in range(J+1) if j!=m)
def k(m):return D[m]**2*h(m)
def s(m):return eta*D[m-1]*D[m]*c[m]
errs=[]
for m in range(M+1,16):
 A=lambda j:(1-t**m)*mp.fprod((1-t**r)**2 for r in range(m-j+1,m))
 B=lambda j:(1-t**(m-j))*mp.fprod((1-t**r)**2 for r in range(m-j+1,m))
 errs += [abs(k(m)-t**m*sum(b[j]*A(j)*k(m-j) for j in range(1,M+1))-s(m)),abs(s(m)-t**m*sum(b[j]*B(j)*s(m-j) for j in range(1,M+1)))]
print('mpmath',mp.__version__,'dps',mp.mp.dps,'M',M,'t',t,'coefficient cutoff',J,'m range 5..15')
print('max weighted recurrence residual:',mp.nstr(max(errs),10))
