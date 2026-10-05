// Exact module basis over Z[sqrt(3)], obtained by norm-Euclidean elimination.
#include <gmpxx.h>
#include <fstream>
#include <iostream>
#include <vector>
#include <stdexcept>
#include <algorithm>
using Z=mpz_class;
struct Q{Z a,b;Q(Z x=0,Z y=0):a(x),b(y){}};
Q operator+(const Q&x,const Q&y){return Q(x.a+y.a,x.b+y.b);}Q operator-(const Q&x,const Q&y){return Q(x.a-y.a,x.b-y.b);}Q operator-(const Q&x){return Q(-x.a,-x.b);}Q operator*(const Q&x,const Q&y){return Q(x.a*y.a+3*x.b*y.b,x.a*y.b+x.b*y.a);}bool operator==(const Q&x,const Q&y){return x.a==y.a&&x.b==y.b;}bool zero(const Q&x){return x==Q();}Z norm(const Q&x){return x.a*x.a-3*x.b*x.b;}Z height(const Q&x){return abs(x.a)+abs(x.b);}unsigned long divisions=0;
Q exact(const Q&x,const Q&y){Z n=norm(y);if(n==0)throw std::runtime_error("zero divisor");Z a=x.a*y.a-3*x.b*y.b,b=x.b*y.a-x.a*y.b;if(!mpz_divisible_p(a.get_mpz_t(),n.get_mpz_t())||!mpz_divisible_p(b.get_mpz_t(),n.get_mpz_t()))throw std::runtime_error("nonintegral division");return Q(a/n,b/n);}
Z nearest(Z a,Z b){if(b<0){a=-a;b=-b;}Z q,r;mpz_fdiv_qr(q.get_mpz_t(),r.get_mpz_t(),a.get_mpz_t(),b.get_mpz_t());if(2*r>b)++q;return q;}
Q quotient(const Q&x,const Q&y){Z n=norm(y);return Q(nearest(x.a*y.a-3*x.b*y.b,n),nearest(x.b*y.a-x.a*y.b,n));}
void canonical(Q&g,Q&u,Q&v){
 while(true){Q a=g*Q(2,1),b=g*Q(2,-1),unit;bool ok=false;if(height(a)<height(g)&&height(a)<=height(b)){unit=Q(2,1);ok=true;}else if(height(b)<height(g)){unit=Q(2,-1);ok=true;}if(!ok)break;g=g*unit;u=u*unit;v=v*unit;}
 if(g.a<0||(g.a==0&&g.b<0)){g=-g;u=-u;v=-v;}}
void egcd(const Q&x,const Q&y,Q&g,Q&u,Q&v){Q r=x,t=y,u0(1),u1(0),v0(0),v1(1);while(!zero(t)){Q q=quotient(r,t),rem=r-q*t;if(4*abs(norm(rem))>3*abs(norm(t)))throw std::runtime_error("norm decrease");Q un=u0-q*u1,vn=v0-q*v1;r=t;t=rem;u0=u1;u1=un;v0=v1;v1=vn;++divisions;}g=r;u=u0;v=v0;canonical(g,u,v);if(!(u*x+v*y==g))throw std::runtime_error("Bezout certificate");}
std::pair<Q,std::vector<Q>> gcds(const std::vector<Q>&v){Q g;std::vector<Q> c(v.size());for(size_t j=0;j<v.size();j++){if(zero(v[j]))continue;Q h,u,w;egcd(g,v[j],h,u,w);for(size_t i=0;i<c.size();i++)c[i]=u*c[i];c[j]=c[j]+w;g=h;if(abs(norm(g))==1)break;}Q chk;for(size_t j=0;j<v.size();j++)chk=chk+c[j]*v[j];if(!(chk==g))throw std::runtime_error("gcd list");for(const Q&z:v)exact(z,g);return {g,c};}
int main(int argc,char**argv){try{if(argc!=3)throw std::runtime_error("usage: ok_basis IN OUT");std::ifstream in(argv[1]);int k,s,r;in>>k>>s>>r;if(!in||r!=2*s||s<1||s>2)throw std::runtime_error("input");std::vector<std::vector<Q>> G(k,std::vector<Q>(r));for(auto&row:G)for(Q&v:row)in>>v.a>>v.b;if(!in)throw std::runtime_error("short input");int i0=0;while(i0<k&&std::all_of(G[i0].begin(),G[i0].end(),zero))++i0;if(i0==k)throw std::runtime_error("rank zero");auto [g,c]=gcds(G[i0]);std::vector<Q> a0(r);for(int j=0;j<r;j++)a0[j]=exact(G[i0][j],g);std::vector<std::vector<Q>> N(k,std::vector<Q>(s)),U(r,std::vector<Q>(s)),V(s,std::vector<Q>(r));for(int j=0;j<r;j++){U[j][0]=c[j];V[0][j]=a0[j];}for(int i=0;i<k;i++)for(int j=0;j<r;j++)N[i][0]=N[i][0]+G[i][j]*c[j];std::cerr<<"first projection complete, Euclidean steps "<<divisions<<std::endl;
 std::vector<std::vector<Q>> W=G;for(int i=0;i<k;i++)for(int j=0;j<r;j++)W[i][j]=W[i][j]-N[i][0]*a0[j];
 if(s==2){int i1=0;while(i1<k&&std::all_of(W[i1].begin(),W[i1].end(),zero))++i1;if(i1==k)throw std::runtime_error("rank one");auto [h,d]=gcds(W[i1]);Q t;for(int j=0;j<r;j++)t=t+d[j]*a0[j];for(int j=0;j<r;j++){U[j][1]=d[j]-c[j]*t;V[1][j]=exact(W[i1][j],h);}for(int i=0;i<k;i++)for(int j=0;j<r;j++)N[i][1]=N[i][1]+W[i][j]*d[j];std::cerr<<"second projection complete, Euclidean steps "<<divisions<<std::endl;}
 for(int i=0;i<k;i++)for(int j=0;j<s;j++){Q z;for(int a=0;a<r;a++)z=z+G[i][a]*U[a][j];if(!(z==N[i][j]))throw std::runtime_error("forward inclusion");}
 for(int i=0;i<k;i++)for(int j=0;j<r;j++){Q z;for(int a=0;a<s;a++)z=z+N[i][a]*V[a][j];if(!(z==G[i][j]))throw std::runtime_error("reverse inclusion");}
 std::ofstream out(argv[2]);out<<k<<" "<<s<<" "<<r<<" "<<divisions<<"\n";for(auto* A:{&N,&U,&V})for(const auto&row:*A){for(const Q&x:row)out<<x.a<<" "<<x.b<<" ";out<<"\n";}return 0;
 }catch(const std::exception&e){std::cerr<<e.what()<<"\n";return 1;}}
