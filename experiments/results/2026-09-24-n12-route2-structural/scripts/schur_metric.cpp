// Exact rational bordered-Gram recursion, with independent direct K-inverse checks.
// Build: g++ -O2 -std=c++17 schur_metric.cpp -lgmpxx -lgmp -o schur_metric
#include <gmpxx.h>
#include <vector>
#include <iostream>
#include <stdexcept>
#include <string>
using R=mpq_class; using Z=mpz_class; using Vec=std::vector<R>; using Mat=std::vector<Vec>;
Mat zeros(int n,int m){return Mat(n,Vec(m,0));}
void require(bool c,const char* s){if(!c)throw std::runtime_error(s);}
R dot(const Vec&a,const Vec&b){R z=0;require(a.size()==b.size(),"dot mismatch");for(size_t i=0;i<a.size();++i)z+=a[i]*b[i];return z;}
Vec mv(const Mat&A,const Vec&b){Vec c(A.size());for(size_t i=0;i<A.size();++i)c[i]=dot(A[i],b);return c;}
Mat inverse(Mat A){int n=A.size();Mat I=zeros(n,n);for(int i=0;i<n;++i)I[i][i]=1;for(int k=0;k<n;++k){require(A[k][k]!=0,"zero pivot");R p=A[k][k];for(int j=0;j<n;++j){A[k][j]/=p;I[k][j]/=p;}for(int i=0;i<n;++i)if(i!=k){R r=A[i][k];for(int j=0;j<n;++j){A[i][j]-=r*A[k][j];I[i][j]-=r*I[k][j];}}}return I;}
R norm2(const std::vector<Z>&q,const Mat&G){return R(q[0])*(G[0][0]*q[0]+G[0][1]*q[1])+R(q[1])*(G[1][0]*q[0]+G[1][1]*q[1]);}
R prod(const std::vector<Z>&q,const std::vector<Z>&r,const Mat&G){return R(q[0])*(G[0][0]*r[0]+G[0][1]*r[1])+R(q[1])*(G[1][0]*r[0]+G[1][1]*r[1]);}
std::vector<std::vector<Z>> gauss(const Mat&G){std::vector<Z>a={1,0},b={0,1};for(int j=0;j<10000;++j){R aa=norm2(a,G),bb=norm2(b,G);if(bb<aa){std::swap(a,b);aa=bb;}R f=prod(a,b,G)/aa+R(1,2);Z k;mpz_fdiv_q(k.get_mpz_t(),f.get_num_mpz_t(),f.get_den_mpz_t());if(k==0){require(2*abs(prod(a,b,G))<=aa,"not reduced");return {a,b};}for(int i=0;i<2;++i)b[i]-=k*a[i];}throw std::runtime_error("too many Gauss steps");}
int main(){try{int N,directmax;std::cin>>N>>directmax;require(N>=2&&N<=1000,"invalid degree");std::vector<Vec>h(3,Vec(N,0));h[0][0]=1;for(int i=1;i<=2;++i)for(int k=0;k<N;++k){std::string s;std::cin>>s;h[i][k]=R(s);h[i][k].canonicalize();}
 Vec weights={6,246,92502};R eta=0;for(int i=0;i<3;++i)eta+=h[i][0]*h[i][0]/(weights[i]*weights[i]);
 Mat Q=zeros(N,N),F=zeros(N,2);for(int k=0;k<N;++k){for(int i=0;i<2;++i)F[k][i]=h[i+1][k]+(k?4*F[k-1][i]:R(0))-(k>=2?F[k-2][i]:R(0));for(int j=0;j<N;++j){R b=0;for(int i=0;i<3;++i)b+=h[i][k]*h[i][j]/(weights[i]*weights[i]);Q[k][j]=b+(k&&j?Q[k-1][j-1]:R(0));}}
 Mat I,Y,Zs=zeros(2,2),Gprev;Vec rprev;R sprev;
 for(int n=1;n<=N;++n){int k=n-1;Vec cross(k);for(int j=0;j<k;++j)cross[j]=Q[k][j];Vec u=mv(I,cross);R s=Q[k][k]-dot(cross,u);require(s>0,"nonpositive innovation");Vec r=F[k];for(int a=0;a<2;++a)for(int j=0;j<k;++j)r[a]-=cross[j]*Y[j][a];
  Mat G=Zs;if(n>=2){require(s>eta,"nonpositive terminal gap");G[0][0]+=R(41*41);G[1][1]+=R(15417)*15417;for(int a=0;a<2;++a)for(int b=0;b<2;++b)G[a][b]+=r[a]*r[b]/(s-eta);}
  Mat J=zeros(n,n),V=zeros(n,2);for(int i=0;i<k;++i){for(int j=0;j<k;++j)J[i][j]=I[i][j]+u[i]*u[j]/s;J[i][k]=J[k][i]=-u[i]/s;for(int a=0;a<2;++a)V[i][a]=Y[i][a]-u[i]*r[a]/s;}J[k][k]=1/s;for(int a=0;a<2;++a)V[k][a]=r[a]/s;
  for(int a=0;a<2;++a)for(int b=0;b<2;++b)Zs[a][b]+=r[a]*r[b]/s;
  I=std::move(J);Y=std::move(V);
  if(n>=2){if(n>=3)for(int a=0;a<2;++a)for(int b=0;b<2;++b)require(G[a][b]-Gprev[a][b]==r[a]*r[b]/(s-eta)-eta*rprev[a]*rprev[b]/(sprev*(sprev-eta)),"rank-two update mismatch");
   // Compare direct B inverse without using the innovation recursion at small degrees.
   if(n<=directmax){Mat B=zeros(n,n);for(int i=0;i<n;++i)for(int j=0;j<n;++j)B[i][j]=Q[i][j];B[k][k]-=eta;Mat Bi=inverse(B);for(int a=0;a<2;++a)for(int b=0;b<2;++b){R v=(a==b?R(a?15417*15417:41*41):R(0));for(int i=0;i<n;++i)for(int j=0;j<n;++j)v+=F[i][a]*Bi[i][j]*F[j][b];require(v==G[a][b],"direct metric mismatch");}}
   Mat Gh=Zs;Gh[0][0]+=R(41*41);Gh[1][1]+=R(15417)*15417;auto bh=gauss(Gh);auto bas=gauss(G);Z det=bas[0][0]*bas[1][1]-bas[0][1]*bas[1][0];require(abs(det)==1,"nonunimodular basis");R detg=G[0][0]*G[1][1]-G[0][1]*G[1][0];require(detg>0,"nonpositive G determinant");
   // Recover both exact minimum-energy lifts using the terminal rank-one inverse formula.
   for(auto q:bas){Vec v(n);for(int i=0;i<n;++i){v[i]=Y[i][0]*q[0]+Y[i][1]*q[1];R last=Y[k][0]*q[0]+Y[k][1]*q[1];v[i]+=eta*I[i][k]*last/(1-eta*I[k][k]);}
     std::vector<Vec>us(3,Vec(k,0));for(int a=0;a<3;++a)for(int j=0;j<k;++j)for(int i=j;i<n;++i)us[a][j]-=h[a][i-j]*v[i]/(weights[a]*weights[a]);
     for(int i=0;i<n;++i){R test=F[i][0]*q[0]+F[i][1]*q[1];for(int a=0;a<3;++a)for(int j=0;j<k&&j<=i;++j)test+=h[a][i-j]*us[a][j];require(test==0,"Taylor residual");}
     R cost=R(41)*41*q[0]*q[0]+R(15417)*15417*q[1]*q[1];for(int a=0;a<3;++a)for(int j=0;j<k;++j)cost+=weights[a]*weights[a]*us[a][j]*us[a][j];require(cost==norm2(q,G),"lift norm mismatch");
   }
   std::cout<<"{\"Ghat\":[[\""<<Gh[0][0]<<"\",\""<<Gh[0][1]<<"\"],[\""<<Gh[1][0]<<"\",\""<<Gh[1][1]<<"\"]],\"Ghat_basis\":[[\""<<bh[0][0]<<"\",\""<<bh[0][1]<<"\"],[\""<<bh[1][0]<<"\",\""<<bh[1][1]<<"\"]],\"Ghat_minimum_squared\":\""<<norm2(bh[0],Gh)<<"\",\"d\":"<<n<<",\"eta\":\""<<eta<<"\",\"innovation_variance\":\""<<s<<"\",\"innovation\":[\""<<r[0]<<"\",\""<<r[1]<<"\"],\"G\":[[\""<<G[0][0]<<"\",\""<<G[0][1]<<"\"],[\""<<G[1][0]<<"\",\""<<G[1][1]<<"\"]],\"det_G\":\""<<detg<<"\",\"basis\":[[\""<<bas[0][0]<<"\",\""<<bas[0][1]<<"\"],[\""<<bas[1][0]<<"\",\""<<bas[1][1]<<"\"]],\"norms_squared\":[\""<<norm2(bas[0],G)<<"\",\""<<norm2(bas[1],G)<<"\"],\"det_basis\":\""<<det<<"\",\"direct_check\":"<<(n<=directmax?"true":"false")<<"}"<<std::endl;
   Gprev=G;
  }
  sprev=s;rprev=r;
 }
 }catch(const std::exception&e){std::cerr<<e.what()<<"\n";return 1;}return 0;}
