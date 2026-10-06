// Diagnostic high-precision Taylor continuation of the ACTUAL exported ODE.
// GMP floating point is NOT interval arithmetic. Output is NOT a proof certificate.
#include <gmpxx.h>
#include <complex>
#include <vector>
#include <array>
#include <fstream>
#include <iostream>
#include <iomanip>
#include <string>
#include <cmath>
#include <algorithm>
using R=mpf_class; using C=std::complex<R>; using V=std::vector<R>; using CV=std::vector<C>;
R rat(const std::string&s){mpq_class q(s);return R(q);} R ipow(R a,int n){R b=1;while(n){if(n&1)b*=a;a*=a;n>>=1;}return b;}
R cab(const C&z){R v=z.real()*z.real()+z.imag()*z.imag();return sqrt(v);} double ab(const C&z){return cab(z).get_d();}
C cr(const R&r){return C(r,R(0));}
std::vector<std::vector<mpz_class>> bin,sti;
void combs(int K){bin.assign(K+1,std::vector<mpz_class>(K+1));sti=bin;bin[0][0]=1;sti[0][0]=1;for(int n=1;n<=K;n++){bin[n][0]=bin[n][n]=1;for(int j=1;j<n;j++)bin[n][j]=bin[n-1][j-1]+bin[n-1][j];for(int j=1;j<=n;j++)sti[n][j]=sti[n-1][j-1]+j*sti[n-1][j];}}
V normal(const V&x){int N=x.size()-1;V r(N+1);for(int j=0;j<=N;j++)for(int k=0;k<=j;k++)r[k]+=x[j]*R(sti[j][k]);return r;}
V readp(std::istream&f){int n;f>>n; if(n<0)return V(1);V v(n+1);for(auto&a:v){std::string t;f>>t;a=rat(t);}return v;}
R pol(const V&p,const R&x){R v=0;for(int j=p.size()-1;j>=0;j--)v=v*x+p[j];return v;}
R fall(R v,int k){R x=1;for(int j=0;j<k;j++)x*=v-j;return x;}
using Mat=std::array<std::array<C,3>,3>;
Mat invmat(Mat a){Mat b{};for(int i=0;i<3;i++)b[i][i]=cr(R(1));for(int i=0;i<3;i++){int p=i;for(int j=i+1;j<3;j++)if(ab(a[j][i])>ab(a[p][i]))p=j;if(ab(a[p][i])==0)throw std::runtime_error("singular pivot");std::swap(a[i],a[p]);std::swap(b[i],b[p]);C t=a[i][i];for(int j=0;j<3;j++){a[i][j]/=t;b[i][j]/=t;}for(int l=0;l<3;l++)if(l!=i){t=a[l][i];for(int j=0;j<3;j++){a[l][j]-=t*a[i][j];b[l][j]-=t*b[i][j];}}}return b;}
struct Tab{int o,K;std::vector<R>q,p; Tab(){}Tab(V Q,V P,int M):K(M){o=std::max(Q.size(),P.size())-1;Q.resize(o+1);P.resize(o+1);q.resize((K+1)*(o+2));p=q;for(int n=0;n<=K;n++)for(int a=-1;a<=o;a++){int v=n+a;if(v<0)continue;R fq=0,fp=0;for(int k=std::max(0,a);k<=std::min(o,v);k++){R ff=fall(R(v),k);if(a>=0)fq+=Q[k]*R(bin[k][a])*ff;fp+=P[k]*R(bin[k+1][a+1])*ff;}q[n*(o+2)+a+1]=fq;p[n*(o+2)+a+1]=fp;}}
R Q(int n,int a)const{return a<=o?q[n*(o+2)+a+1]:R(0);}R P(int n,int a)const{return a<=o?p[n*(o+2)+a+1]:R(0);} };
R local(const V&q,const V&p,int base,int lag,const R&v){R z=0;int O=std::max(q.size(),p.size())-1;for(int k=0;k<=O;k++){int l=lag-base+k;if(l<0||l>k+1)continue;R c=0;if(k<(int)q.size()&&l<=k)c+=q[k]*R(bin[k][l]);if(k<(int)p.size())c-=p[k]*R(bin[k+1][l]);if((k+l)%2)c=-c;z+=c*fall(v,k);}return z;}
struct State{std::array<CV,3>u;CV s,t;};
struct Engine{
int N,p,J,L;R beta,kap,kp,delta;V qe,qs,ps,qsu,psu,qn,sqn,spn,sqdn,spdn;std::array<std::array<V,3>,3>pe,pn;std::array<std::array<V,2>,3>fe,fn;Tab tq,ts,td;std::array<std::array<Tab,3>,3>tp;std::array<std::array<Tab,2>,3>tf;
Engine(std::string file,int order):L(order){std::ifstream f(file);f>>N>>p>>J;std::string x;f>>x;beta=R(x);f>>x;kap=R(x);f>>x;kp=R(x);delta=beta+N-J;qe=readp(f);for(int i=0;i<3;i++)for(int j=0;j<3;j++)pe[i][j]=readp(f);for(int i=0;i<3;i++)for(int j=0;j<2;j++)fe[i][j]=readp(f);qs=readp(f);ps=readp(f);qsu=readp(f);psu=readp(f);if(!f)throw std::runtime_error("bad file");combs(std::max(N+L+4,1005));qn=normal(qe);sqn=normal(qs);spn=normal(ps);sqdn=normal(qsu);spdn=normal(psu);for(int i=0;i<3;i++)for(int j=0;j<3;j++)pn[i][j]=normal(pe[i][j]);for(int i=0;i<3;i++)for(int j=0;j<2;j++)fn[i][j]=normal(fe[i][j]);std::cerr<<"tables N="<<N<<" p="<<p<<" J="<<J<<"\n";tq=Tab(qn,V{R(0)},L+N);ts=Tab(sqn,spn,L+N);td=Tab(sqdn,spdn,L+N);for(int i=0;i<3;i++)for(int j=0;j<3;j++)tp[i][j]=Tab(V{R(0)},pn[i][j],L+N);for(int i=0;i<3;i++)for(int j=0;j<2;j++)tf[i][j]=Tab(V{R(0)},fn[i][j],L+N);}
CV initshift(const V&v,const R&e,int count){R t0=R(1)/20,c=R(19)/20,fac=ipow(t0,e.get_si())*sqrt(t0);CV out(count);R tn=1;for(int n=0;n<(int)v.size();n++){R b=1,z=fac*tn*v[n],scale=1;for(int j=0;j<count;j++){out[j]+=cr(z*b*scale);b*= (e+n-j)/(j+1);scale*=-c/t0;}tn*=t0;}return out;}
State initial(int count){V a(count),b(count);a[0]=kap;b[0]=kp;for(int n=1;n<count;n++){R va=0,vb=0;for(int l=1;l<=std::min(n,p);l++){R c=local(sqn,spn,p-1,l,beta+n-l);va+=c*a[n-l];vb+=c*b[n-l];}for(int l=0;l<=std::min(n,p);l++)vb+=local(sqdn,spdn,p-1,l,beta+n-l)*a[n-l];R c=local(sqn,spn,p-1,0,beta+n);a[n]=-va/c;b[n]=-vb/c;}
std::cerr<<"source local complete\n";
std::array<V,3>u;for(auto&v:u)v.resize(count);Mat M{};for(int i=0;i<3;i++)for(int j=0;j<3;j++)M[i][j]=cr((i==j?qn[N]:R(0))-pn[i][j][N]);Mat im=invmat(M);
for(int n=0;n<count;n++){std::array<R,3>rhs{};for(int l=0;l<=std::min(n,J+1);l++){R v=beta+n-l;for(int i=0;i<3;i++){rhs[i]-=local(V{R(0)},fn[i][0],J,l,v)*a[n-l];rhs[i]-=local(V{R(0)},fn[i][1],J,l,v)*b[n-l];}}for(int l=1;l<=std::min(n,N+1);l++){R v=delta+n-l;R cq=local(qn,V{R(0)},N,l,v);for(int i=0;i<3;i++){rhs[i]-=cq*u[i][n-l];for(int j=0;j<3;j++)rhs[i]-=local(V{R(0)},pn[i][j],N,l,v)*u[j][n-l];}}
R fc=fall(delta+n,N);if(N%2)fc=-fc;for(int i=0;i<3;i++)for(int j=0;j<3;j++)u[i][n]+=im[i][j].real()*rhs[j]/fc;if(n%100==0)std::cerr<<"moment local "<<n<<"\n";}
State st;st.s=initshift(a,beta,p);st.t=initshift(b,beta,p);for(int i=0;i<3;i++)st.u[i]=initshift(u[i],delta,N);return st;}
State reference(const R&c){State st;st.s.resize(p);st.t.resize(p);for(auto&z:st.u)z.resize(N);int d=(beta.get_si()+2)/2;R sc=c/(16*ipow(R(2),2*d-4));std::array<R,3> v={-29160*sc,-116640*sc,-466560*sc};for(int n=1;n<=1000;n++){for(int j=0;j<std::min(n+1,N);j++)for(int i=0;i<3;i++)st.u[i][j]+=cr(R(bin[n][j])*v[i]);std::array<R,3> nv{};R den=pol(qe,R(n+1));for(int i=0;i<3;i++)for(int j=0;j<3;j++)nv[i]+=c*pol(pe[i][j],R(n))*v[j]/den;v=nv;}return st;}
State step(const State&st,const C&c,const C&nc){int K=N+L;State w=st;w.s.resize(K);w.t.resize(K);for(auto&v:w.u)v.resize(K);for(int n=0;n+p<K;n++){C r{};for(int a=-1;a<p;a++)if(n+a>=0)r-=(cr(ts.Q(n,a))-c*ts.P(n,a))*w.s[n+a];C den=cr(ts.Q(n,p))-c*ts.P(n,p);w.s[n+p]=r/den;r=cr(R(0));for(int a=-1;a<p;a++)if(n+a>=0)r-=(cr(ts.Q(n,a))-c*ts.P(n,a))*w.t[n+a];for(int a=-1;a<=td.o;a++)if(n+a>=0)r-=(cr(td.Q(n,a))-c*td.P(n,a))*w.s[n+a];w.t[n+p]=r/den;}
Mat m{};for(int i=0;i<3;i++)for(int j=0;j<3;j++)m[i][j]=cr(i==j?qn[N]:R(0))-c*pn[i][j][N];Mat im=invmat(m);
for(int n=0;n+N<K;n++){std::array<C,3>r{};for(int a=-1;a<N;a++)if(n+a>=0)for(int i=0;i<3;i++){r[i]-=tq.Q(n,a)*w.u[i][n+a];for(int j=0;j<3;j++)r[i]+=c*tp[i][j].P(n,a)*w.u[j][n+a];}for(int a=-1;a<=J;a++)if(n+a>=0)for(int i=0;i<3;i++)r[i]+=c*(tf[i][0].P(n,a)*w.s[n+a]+tf[i][1].P(n,a)*w.t[n+a]);R fc=fall(R(n+N),N);for(int i=0;i<3;i++)for(int j=0;j<3;j++)w.u[i][n+N]+=im[i][j]*r[j]/fc;}
C h=nc/c-cr(R(1)),scale=cr(R(1));State out;auto sh=[&](const CV&v,int count){CV r(count);C sc=cr(R(1));for(int j=0;j<count;j++){C z{};for(int k=K-1;k>=j;k--)z=z*h+R(bin[k][j])*v[k];r[j]=z*sc;sc*=cr(R(1))+h;}return r;};out.s=sh(w.s,p);out.t=sh(w.t,p);for(int i=0;i<3;i++)out.u[i]=sh(w.u[i],N);return out;}
};

void writec(std::ostream&f,const C&z){f<<z.real()<<" "<<z.imag()<<"\n";} C readc(std::istream&f){std::string a,b;f>>a>>b;return C(R(a),R(b));}
void writes(std::ostream&f,const State&s){for(auto*v:{&s.s,&s.t,&s.u[0],&s.u[1],&s.u[2]}){f<<v->size()<<"\n";for(const auto&z:*v)writec(f,z);}}
State reads(std::istream&f){State s;for(auto*v:{&s.s,&s.t,&s.u[0],&s.u[1],&s.u[2]}){int n;f>>n;v->resize(n);for(auto&z:*v)z=readc(f);}return s;}
int main(int argc,char**argv){if(argc<6){std::cerr<<"file order bits local_terms checkpoint [max_steps=60]\n";return 1;}int bits=std::stoi(argv[3]),ord=std::stoi(argv[2]),cnt=std::stoi(argv[4]),lim=argc>6?std::stoi(argv[6]):60;mpf_set_default_prec(bits);Engine e(argv[1],ord);std::string cp=argv[5];std::cout<<std::setprecision(bits*0.30103+15);C c;State st,before;std::array<C,3>av{};int phase=0,steps=0;
std::ifstream old(cp);if(old){old>>phase>>steps;c=readc(old);st=reads(old);before=reads(old);for(auto&z:av)z=readc(old);if(!old)throw std::runtime_error("bad checkpoint");std::cerr<<"RESUME phase="<<phase<<" steps="<<steps<<"\n";}else{st=e.initial(cnt);before=st;c=C(R(19)/20,R(0));std::cout<<"INITIAL\n";for(auto v:{st.s[0],st.t[0],st.u[0][0],st.u[1][0],st.u[2][0]})writec(std::cout,v);std::cout.flush();}
auto save=[&](){std::ofstream f(cp+".tmp");f<<std::setprecision(bits*0.30103+15)<<phase<<" "<<steps<<"\n";writec(f,c);writes(f,st);writes(f,before);for(auto z:av)writec(f,z);f.close();std::rename((cp+".tmp").c_str(),cp.c_str());};save();
R lam=385275365;for(int i=0;i<30;i++)lam-=(lam*lam*lam-385277200*lam*lam+R("707092545536")*lam-R("17592186044416"))/(3*lam*lam-770554400*lam+R("707092545536"));R xb=16/lam;
R la1=1810,la2=25;for(R* v:{&la1,&la2})for(int i=0;i<30;i++)*v-=((*v)*(*v)*(*v)-385277200*(*v)*(*v)+R("707092545536")*(*v)-R("17592186044416"))/(3*(*v)*(*v)-770554400*(*v)+R("707092545536"));std::vector<C>sing={C(0,0),C(1,0),C(xb,0),C(16/la1,0),C(16/la2,0)};R rad=xb/4;
std::vector<C> targets={C(R(4)/5,R(1)/5),C(R(2)/5,R(2)/5),C(2*xb,2*xb),C(5*xb/4,0),C(xb+rad,rad),C(xb-rad,rad),C(xb-rad,-rad),C(xb+rad,-rad),C(xb+rad,0),C(xb/2,xb/2),C(5*xb/4,xb/2),C(5*xb/4,0),C(xb+rad,rad),C(xb-rad,rad),C(xb-rad,-rad),C(xb+rad,-rad),C(xb+rad,0)};
int thisrun=0;
while(phase<(int)targets.size()){
C target=targets[phase];double dis=1e100;for(C z:sing)dis=std::min(dis,ab(c-z));double len=ab(target-c);double rate=std::min(1.,.15*dis/std::max(len,1e-300));C nc=rate>=1?target:c+(target-c)*R(rate);st=e.step(st,c,nc);c=nc;steps++;thisrun++;
if(rate>=1){
if(phase==3){before=st;std::cout<<"BEFORE\n";for(auto v:{st.s[0],st.t[0],st.u[0][0],st.u[1][0],st.u[2][0]})writec(std::cout,v);}
if(phase==8){std::cout<<"VARIATION\n";for(int i=0;i<3;i++){av[i]=st.u[i][0]-before.u[i][0];writec(std::cout,av[i]);}std::cout<<"SOURCE_VARIATION\n";writec(std::cout,st.s[0]-before.s[0]);writec(std::cout,st.t[0]-before.t[0]);st=e.reference(xb/2);c=C(xb/2,0);}
if(phase==11)before=st;
if(phase==16){std::cout<<"REFERENCE_VARIATION\n";for(int i=0;i<3;i++)writec(std::cout,st.u[i][0]-before.u[i][0]);std::cout<<"NORMALIZED_PAIRING\n";for(int i=0;i<3;i++)writec(std::cout,av[i]/(st.u[i][0]-before.u[i][0]));std::cout<<"STEPS "<<steps<<"\n";}
phase++;std::cout.flush();}
if(steps%10==0){save();std::cerr<<"step "<<steps<<" phase="<<phase<<" c="<<c.real().get_d()<<","<<c.imag().get_d()<<"\n";}
if(thisrun>=lim){save();std::cerr<<"CHECKPOINT\n";return phase==17?0:2;}}
save();return 0;
}
