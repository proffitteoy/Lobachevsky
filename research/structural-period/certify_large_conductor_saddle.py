# Exact rational certificate for the limiting saddle; not a floating-point existence argument.
from fractions import Fraction as F

def add(a,b):return(a[0]+b[0],a[1]+b[1])
def scale(a,c):return(a[0]*c,a[1]*c) if c>=0 else(a[1]*c,a[0]*c)
def atan(x,N=50):
 assert 0<=x<=1
 s=sum((-1)**k*x**(2*k+1)/F(2*k+1) for k in range(N))
 t=(-1)**N*x**(2*N+1)/F(2*N+1)
 return(min(s,s+t),max(s,s+t))
def log_unit(x,N=50):
 assert 1<=x<=2
 z=(x-1)/(x+1)
 s=2*sum(z**(2*k+1)/F(2*k+1) for k in range(N))
 tail=2*z**(2*N+1)/(F(2*N+1)*(1-z*z))
 return(s,s+tail)
def logpos(x):
 e=0
 while x<1:x*=2;e-=1
 while x>=2:x/=2;e+=1
 return add(log_unit(x),scale(log_unit(F(2)),e))
pi=add(scale(atan(F(1,5)),16),scale(atan(F(1,239)),-4))
c=F(49293,10**6);y=F(260064,10**6);r=F(1,10**5)
B=c*c+y*y;A=(c+1)**2+y*y
fre=add((2*c/B,2*c/B),scale(logpos(A/B),F(-1,2)))
fim=add((-2*y/B,-2*y/B),add(scale(pi,F(5,2)),add(scale(atan(c/y),-1),scale(atan(y/(c+1)),-1))))
assert max(abs(t) for t in fre)<F(2,10**6)
assert max(abs(t) for t in fim)<F(2,10**6)
# |f(w0)|<4e-6. On |w-w0|<=r, |w|>1/4 and |w+1|>1,
# so |f''(w)| <=4/(1/4)^3+1/(1/4)^2+1 <300.
# Re f'(w0)=Re[-2/w0^2+1/w0-1/(w0+1)] >26.
fpre=-2*(c*c-y*y)/(B*B)+c/B-(c+1)/A
assert fpre>26
assert F(4,10**6)+150*r*r<26*r
# Root rectangle and elementary modulus bounds.
cl,ch=c-r,c+r;yl,yh=y-r,y+r
assert F(49,1000)<cl<ch<F(1,20)
assert F(259,1000)<yl<yh<F(261,1000)
# For any c in [0.049,0.05], vertical derivative numerator is negative
# for y>=0.05; use its increasing constant bound and decreasing linear term.
assert F(1,20)**4+3*F(1,20)**3+2*F(1,20)**2-(2+5*F(49,1000))*F(1,400)-F(1,400)**2<0
# rho=|w|^2/|w+1| in (0.064,0.066), by squared rational comparisons.
loB=cl*cl+yl*yl;hiB=ch*ch+yh*yh
loA=(cl+1)**2+yl*yl;hiA=(ch+1)**2+yh*yh
assert loB**2>F(64,1000)**2*hiA
assert hiB**2<F(66,1000)**2*loA
print('Exact rational Rouche and vertical-max certificate PASS')
print('Re f(w0) bounds:',float(fre[0]),float(fre[1]))
print('Im f(w0) bounds:',float(fim[0]),float(fim[1]))
print('Re f\'(w0)>26; Rouche radius=1e-5; 0.064<rho<0.066')
# lambda0=w^2/(w+1)=w-1+1/(w+1).
lre=(cl-1+(cl+1)/hiA,ch-1+(ch+1)/loA)
lim=(yl*(1-1/loA),yh*(1-1/hiA))
assert -F(54,1000)<lre[0]<lre[1]<-F(52,1000)
assert F(36,1000)<lim[0]<lim[1]<F(39,1000)
# C0^2=w/[4(w+2)]. The square-root branch is first-quadrant in the proof.
loA2=(cl+2)**2+yl*yl;hiA2=(ch+2)**2+yh*yh
qre=((1-2*(ch+2)/loA2)/4,(1-2*(cl+2)/hiA2)/4)
qim=(yl/(2*hiA2),yh/(2*loA2))
assert F(95,10000)<qre[0] and qre[1]<F(105,10000)
assert qre[0]**2+qim[0]**2>F(315,10000)**2
assert qre[1]**2+qim[1]**2<F(325,10000)**2
# Hence 0.14<Re C0<0.15, 0.10<Im C0<0.11 and Re(C0 lambda0)<-0.01.
assert (F(315,10000)+F(95,10000))/2>F(14,100)**2
assert (F(325,10000)+F(105,10000))/2<F(15,100)**2
assert (F(315,10000)-F(105,10000))/2>F(10,100)**2
assert (F(325,10000)-F(95,10000))/2<F(11,100)**2
assert -F(14,100)*F(52,1000)-F(10,100)*F(36,1000)<-F(1,100)
print('Exact lambda/amplitude non-resonance fallback bounds PASS')
