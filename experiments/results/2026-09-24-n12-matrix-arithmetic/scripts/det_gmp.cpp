// Exact integer Gram determinants, fraction-free Bareiss elimination.
#include <gmpxx.h>
#include <iostream>
#include <vector>
#include <stdexcept>
using Z=mpz_class;
Z det(std::vector<std::vector<Z>> a){
  int n=a.size();Z prev=1;int sg=1;
  for(int k=0;k<n-1;++k){
    if(a[k][k]==0){int i=k+1;while(i<n && a[i][k]==0)++i;if(i==n)return 0;std::swap(a[k],a[i]);sg=-sg;}
    Z p=a[k][k];
    for(int i=k+1;i<n;++i){for(int j=k+1;j<n;++j){Z z=a[i][j]*p-a[i][k]*a[k][j];if(!mpz_divisible_p(z.get_mpz_t(),prev.get_mpz_t()))throw std::runtime_error("inexact Bareiss division");mpz_divexact(a[i][j].get_mpz_t(),z.get_mpz_t(),prev.get_mpz_t());}a[i][k]=0;}
    prev=p;
  }
  return n?sg*a[n-1][n-1]:Z(1);
}
int main(){try{int m,n;if(!(std::cin>>m>>n))return 2;std::vector<std::vector<Z>> a(m,std::vector<Z>(n));for(auto&r:a)for(auto&x:r)std::cin>>x;
 std::vector<std::vector<Z>> g(m,std::vector<Z>(m)),c(m,std::vector<Z>(m));
 for(int i=0;i<m;++i)for(int j=0;j<=i;++j){Z x=0,y=0;for(int k=0;k<n;++k){x+=a[i][k]*a[j][k];if(k<n-2)y+=a[i][k]*a[j][k];}g[i][j]=g[j][i]=x;c[i][j]=c[j][i]=y;}
 std::cout<<det(g)<<"\n"<<det(c)<<"\n";
}catch(const std::exception&e){std::cerr<<e.what()<<"\n";return 1;}}
