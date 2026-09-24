#include <gmpxx.h>
#include <iostream>
#include <vector>
#include <stdexcept>
using Z=mpz_class; using Q=mpq_class; using V=std::vector<Z>;
Z nearest(const Q& a){Z num=2*a.get_num()+a.get_den(),den=2*a.get_den(),out;mpz_fdiv_q(out.get_mpz_t(),num.get_mpz_t(),den.get_mpz_t());return out;}
int main(){try{
 int m,n; long dn,dd; std::cin>>m>>n>>dn>>dd;
 if(!std::cin||m<1||m>n||dd<=0)throw std::runtime_error("invalid header");
 std::vector<V> y(m,V(n)); for(auto& r:y)for(auto& a:r)std::cin>>a;
 if(!std::cin)throw std::runtime_error("incomplete basis");
 Q delta(dn,dd),half(1,2);
 std::vector<std::vector<Q>> star(m,std::vector<Q>(n)),mu(m,std::vector<Q>(m)); std::vector<Q> g(m);
 for(int i=0;i<m;i++){
   for(int k=0;k<n;k++)star[i][k]=y[i][k];
   for(int j=0;j<i;j++){
     Q t=0;for(int k=0;k<n;k++)t+=y[i][k]*star[j][k];mu[i][j]=t/g[j];
     for(int k=0;k<n;k++)star[i][k]-=mu[i][j]*star[j][k];
   }
   for(auto& t:star[i])g[i]+=t*t;
   if(g[i]==0)throw std::runtime_error("dependent basis");
 }
 auto reduce=[&](int k,int j){Z r=nearest(mu[k][j]);if(r==0)return;for(int l=0;l<n;l++)y[k][l]-=r*y[j][l];for(int l=0;l<j;l++)mu[k][l]-=r*mu[j][l];mu[k][j]-=r;};
 long steps=0; int k=1;
 while(k<m){
   if(++steps>20000000)throw std::runtime_error("iteration limit");
   if(abs(mu[k][k-1])>half)reduce(k,k-1);
   if(g[k]>=(delta-mu[k][k-1]*mu[k][k-1])*g[k-1]){
     for(int j=k-2;j>=0;j--)if(abs(mu[k][j])>half)reduce(k,j);k++;continue;
   }
   Q nu=mu[k][k-1],alpha=g[k]+nu*nu*g[k-1],beta=g[k-1]/alpha;
   mu[k][k-1]=nu*beta;g[k]*=beta;g[k-1]=alpha;
   std::swap(y[k],y[k-1]);for(int j=0;j<k-1;j++)std::swap(mu[k][j],mu[k-1][j]);
   for(int i=k+1;i<m;i++){Q xi=mu[i][k];mu[i][k]=mu[i][k-1]-nu*xi;mu[i][k-1]=mu[k][k-1]*mu[i][k]+xi;}
   if(k>1)k--;
 }
 for(int i=1;i<m;i++)if(g[i]<(delta-mu[i][i-1]*mu[i][i-1])*g[i-1])throw std::runtime_error("Lovasz check");
 for(int i=0;i<m;i++)for(int j=0;j<i;j++)if(abs(mu[i][j])>half)throw std::runtime_error("size check");
 for(auto& r:y){for(auto& a:r)std::cout<<a<<' ';std::cout<<'\n';}
 return 0;
 }catch(std::exception& e){std::cerr<<e.what()<<'\n';return 1;}}
