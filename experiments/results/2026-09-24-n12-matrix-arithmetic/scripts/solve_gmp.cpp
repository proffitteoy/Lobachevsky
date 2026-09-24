// Exact fraction-free elimination, rational back substitution, two RHS.
#include <gmpxx.h>
#include <iostream>
#include <vector>
#include <stdexcept>
using Z=mpz_class;using Q=mpq_class;
int main(){try{int n,r;if(!(std::cin>>n>>r))return 2;std::vector<std::vector<Z>> a(n,std::vector<Z>(n+r));for(auto&row:a)for(auto&x:row)std::cin>>x;Z prev=1;
 for(int k=0;k<n-1;++k){if(a[k][k]==0){int i=k+1;while(i<n&&a[i][k]==0)++i;if(i==n)throw std::runtime_error("singular");std::swap(a[k],a[i]);}Z p=a[k][k];for(int i=k+1;i<n;++i){for(int j=k+1;j<n+r;++j){Z z=a[i][j]*p-a[i][k]*a[k][j];if(!mpz_divisible_p(z.get_mpz_t(),prev.get_mpz_t()))throw std::runtime_error("inexact division");mpz_divexact(a[i][j].get_mpz_t(),z.get_mpz_t(),prev.get_mpz_t());}a[i][k]=0;}prev=p;}
 if(a[n-1][n-1]==0)throw std::runtime_error("singular");std::vector<std::vector<Q>> x(n,std::vector<Q>(r));
 for(int i=n-1;i>=0;--i)for(int k=0;k<r;++k){Q z=a[i][n+k];for(int j=i+1;j<n;++j)z-=a[i][j]*x[j][k];x[i][k]=z/a[i][i];x[i][k].canonicalize();}
 for(auto&row:x){for(auto&z:row)std::cout<<z<<" ";std::cout<<"\n";}
}catch(const std::exception&e){std::cerr<<e.what()<<"\n";return 1;}}
