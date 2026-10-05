#include <gmpxx.h>
#include <vector>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <chrono>
struct Q {mpz_class a,b;};
Q mul(const Q&x,const Q&y){return {x.a*y.a+3*x.b*y.b,x.a*y.b+x.b*y.a};}
Q sub(const Q&x,const Q&y){return{x.a-y.a,x.b-y.b};}
Q divexact(const Q&x,const Q&y){
 mpz_class no=y.a*y.a-3*y.b*y.b;
 if(no==0)throw std::runtime_error("zero denominator");
 mpz_class a=x.a*y.a-3*x.b*y.b,b=x.b*y.a-x.a*y.b;
 if(!mpz_divisible_p(a.get_mpz_t(),no.get_mpz_t())||!mpz_divisible_p(b.get_mpz_t(),no.get_mpz_t()))throw std::runtime_error("not exact");
 mpz_divexact(a.get_mpz_t(),a.get_mpz_t(),no.get_mpz_t());mpz_divexact(b.get_mpz_t(),b.get_mpz_t(),no.get_mpz_t());return{a,b};
}
int main(int argc,char**argv){try{
 if(argc<3)throw std::runtime_error("usage input.matrix output.det");std::ifstream in(argv[1]);int n,k;mpz_class L;in>>n>>k>>L;std::vector<Q>A(n*n);for(auto &z:A)in>>z.a>>z.b;if(!in)throw std::runtime_error("bad file");
 Q prev{1,0}; int first=0; const std::string cpname=std::string(argv[2])+".checkpoint";
 std::ifstream cp(cpname); if(cp){cp>>first>>prev.a>>prev.b;for(auto &z:A)cp>>z.a>>z.b;if(!cp)throw std::runtime_error("bad checkpoint");}
 const auto start=std::chrono::steady_clock::now();
 for(int i=first;i<n-1;i++){
  Q pivot=A[i*n+i];if(pivot.a==0&&pivot.b==0)throw std::runtime_error("zero pivot");
  for(int j=i+1;j<n;j++)for(int l=j;l<n;l++){
   Q t=sub(mul(pivot,A[j*n+l]),mul(A[i*n+j],A[i*n+l]));
   if(i)t=divexact(t,prev);A[j*n+l]=std::move(t);
  }
  prev=std::move(pivot);
  if(std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()>18){
    std::ofstream save(cpname);save<<i+1<<"\n"<<prev.a<<" "<<prev.b<<"\n"; for(auto&z:A)save<<z.a<<" "<<z.b<<"\n";
    std::cerr<<"checkpoint "<<i+1<<"\n";return 2;
  }
  if(i%10==0)std::cerr<<i<<" / "<<n<<" "<<std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()<<"s\n";
 }
 auto z=A.back();std::ofstream out(argv[2]);out<<n<<"\n"<<L<<"\n"<<z.a<<"\n"<<z.b<<"\n";
 std::cerr<<"done "<<std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()<<"s\n";
}catch(const std::exception&e){std::cerr<<e.what()<<"\n";return 1;}}
