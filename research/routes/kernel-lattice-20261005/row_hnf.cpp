// Column Hermite elimination using verified unimodular two-column operations.
// Input: integer matrix in row-major order. Output: full-rank column HNF.
#include <gmpxx.h>
#include <iostream>
#include <fstream>
#include <vector>
#include <stdexcept>
using Z=mpz_class;
int main(int argc,char**argv){try{
 if(argc!=3)throw std::runtime_error("usage: row_hnf INPUT OUTPUT");
 std::ifstream in(argv[1]);int m,n;in>>m>>n;if(!in||m<=0||n<m)throw std::runtime_error("shape");
 std::vector<std::vector<Z>> A(m,std::vector<Z>(n));for(auto&row:A)for(auto&x:row)in>>x;if(!in)throw std::runtime_error("truncated input");
 int pivot=n;unsigned long ops=0;
 for(int i=m-1;i>=0;i--){--pivot;
  for(int j=pivot-1;j>=0;j--){if(A[i][j]==0)continue;
   Z a=A[i][pivot],b=A[i][j],g,u,v,r,s;
   mpz_gcdext(g.get_mpz_t(),u.get_mpz_t(),v.get_mpz_t(),a.get_mpz_t(),b.get_mpz_t());
   if(a!=0 && mpz_divisible_p(b.get_mpz_t(),a.get_mpz_t())){u=a<0?-1:1;v=0;}
   if(u*a+v*b!=g||g<=0)throw std::runtime_error("Bezout failure");
   r=a/g;s=b/g;if(a!=r*g||b!=s*g||u*r+v*s!=1)throw std::runtime_error("not unimodular");
   for(int h=0;h<m;h++){Z x=A[h][pivot],y=A[h][j];A[h][pivot]=u*x+v*y;A[h][j]=-s*x+r*y;}
   ++ops;
  }
  if(A[i][pivot]<0)for(int h=0;h<m;h++)A[h][pivot]=-A[h][pivot];
  Z b=A[i][pivot];if(b==0)throw std::runtime_error("rank deficient");
  for(int j=pivot+1;j<n;j++){Z q;mpz_fdiv_q(q.get_mpz_t(),A[i][j].get_mpz_t(),b.get_mpz_t());for(int h=0;h<m;h++)A[h][j]-=q*A[h][pivot];}
  std::cerr<<"completed HNF row "<<i<<" operations "<<ops<<std::endl;
 }
 std::ofstream out(argv[2]);out<<m<<"\n";for(int i=0;i<m;i++){for(int j=0;j<m;j++)out<<A[i][pivot+j]<<" ";out<<"\n";}
 if(!out)throw std::runtime_error("write failure");return 0;
 }catch(const std::exception&e){std::cerr<<e.what()<<"\n";return 1;}}
