// 二次域模素数求解 + CRT 重构。成功只由原整数方程的精确残差验收。
#include <gmpxx.h>
#include <vector>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <algorithm>
#include <chrono>
#include <cstdint>
using U=uint64_t; struct Q {mpz_class a,b;};
U powmod(U a,U n,U p){U r=1;while(n){if(n&1)r=r*a%p;a=a*a%p;n>>=1;}return r;}
bool prime(U p){if(p<2)return false;for(U a:{2,3,5,7,11,13,17,19,23,29,31,37}){if(p==a)return true;if(p%a==0)return false;}U d=p-1,s=0;while(!(d&1)){d>>=1;++s;}for(U a:{2,3,5,7,11}){if(a>=p)continue;U x=powmod(a,d,p);if(x==1||x==p-1)continue;bool ok=false;for(U j=1;j<s;++j){x=x*x%p;if(x==p-1){ok=true;break;}}if(!ok)return false;}return true;}
U eval(const Q&z,U r,U p){return(mpz_fdiv_ui(z.a.get_mpz_t(),p)+mpz_fdiv_ui(z.b.get_mpz_t(),p)*r)%p;}
bool solve_mod(const std::vector<Q>&A,const std::vector<Q>&C,int n,int k,U root,U p,std::vector<U>&res){
 int w=n+k;std::vector<U>x(n*w);
 for(int i=0;i<n;i++){for(int j=0;j<n;j++)x[i*w+j]=eval(A[i*n+j],root,p);for(int j=0;j<k;j++)x[i*w+n+j]=eval(C[i*k+j],root,p);}
 for(int i=0;i<n;i++){
  int pivot=i;while(pivot<n&&x[pivot*w+i]==0)++pivot;if(pivot==n)return false;
  if(pivot!=i)for(int j=i;j<w;j++)std::swap(x[i*w+j],x[pivot*w+j]);
  U inv=powmod(x[i*w+i],p-2,p);for(int j=i+1;j<w;j++)x[i*w+j]=x[i*w+j]*inv%p;x[i*w+i]=1;
  for(int r=i+1;r<n;r++){U f=x[r*w+i];x[r*w+i]=0;if(!f)continue;for(int j=i+1;j<w;j++){U v=f*x[i*w+j]%p;U &z=x[r*w+j];z=z>=v?z-v:z+p-v;}}
 }
 res.assign(n*k,0);for(int i=n-1;i>=0;i--)for(int j=0;j<k;j++){U v=x[i*w+n+j];for(int l=i+1;l<n;l++){U z=x[i*w+l]*res[l*k+j]%p;v=v>=z?v-z:v+p-z;}res[i*k+j]=v;}return true;
}
bool reconstruct(const mpz_class&x,const mpz_class&M,mpz_class&num,mpz_class&den){
 if(x==0){num=0;den=1;return true;}mpz_class bound,half=M/2;mpz_sqrt(bound.get_mpz_t(),half.get_mpz_t());
 mpz_class r0=M,r1=x,t0=0,t1=1;
 while(r1>bound){if(r1==0)return false;mpz_class q=r0/r1;mpz_class r=r0-q*r1,t=t0-q*t1;r0=r1;r1=r;t0=t1;t1=t;}
 if(t1==0||abs(t1)>bound)return false;mpz_class g;mpz_gcd(g.get_mpz_t(),r1.get_mpz_t(),t1.get_mpz_t());if(g!=1)return false;num=t1<0?-r1:r1;den=abs(t1);return true;
}
bool validate(const std::vector<Q>&A,const std::vector<Q>&C,int n,int k,const std::vector<mpz_class>&rr,const mpz_class&M,mpz_class&E,std::vector<mpz_class>&nums){
 E=1;int count=rr.size();std::vector<int>tests;for(int j=0;j<std::min(16,count);j++)tests.push_back(j);for(int j=16;j<count;j++)tests.push_back(j);
 for(int idx:tests){mpz_class a,b;if(!reconstruct(rr[idx],M,a,b))return false;mpz_lcm(E.get_mpz_t(),E.get_mpz_t(),b.get_mpz_t());if(mpz_sizeinbase(E.get_mpz_t(),2)>mpz_sizeinbase(M.get_mpz_t(),2)/2+8)return false;}
 nums.resize(count);mpz_class half=M/2;for(int j=0;j<count;j++){nums[j]=(rr[j]*E)%M;if(nums[j]>half)nums[j]-=M;}
 for(int i=0;i<n;i++)for(int j=0;j<k;j++){mpz_class a=0,b=0;for(int l=0;l<n;l++){const Q&v=A[i*n+l];const mpz_class &x=nums[2*(l*k+j)],&y=nums[2*(l*k+j)+1];a+=v.a*x+3*v.b*y;b+=v.a*y+v.b*x;}if(a!=C[i*k+j].a*E||b!=C[i*k+j].b*E)return false;}
 mpz_class g=E;for(auto&v:nums)mpz_gcd(g.get_mpz_t(),g.get_mpz_t(),v.get_mpz_t());if(g!=1){E/=g;for(auto&v:nums)v/=g;}return true;
}
int main(int argc,char**argv){try{
 if(argc<3)throw std::runtime_error("usage: exact_solve input.matrix output.solution [max_primes]");
 int limit=argc>3?std::stoi(argv[3]):2048;std::ifstream in(argv[1]);int n,k;mpz_class L;in>>n>>k>>L;if(!in||n<=0||k<=0)throw std::runtime_error("invalid input");
 std::vector<Q>A(n*n),C(n*k),F(k*k);for(auto*ar:{&A,&C,&F})for(auto&z:*ar)in>>z.a>>z.b;if(!in)throw std::runtime_error("truncated input");
 std::vector<mpz_class>rr(2*n*k),nums;mpz_class modulus=1,E;std::vector<U>plus,minus;int count=0;U p=1000000007ULL;
 // checkpoint 可在同步多次调用间复用；无需后台进程。
 std::string checkpoint=std::string(argv[2])+".checkpoint";std::ifstream cp(checkpoint);if(cp){cp>>count>>p>>modulus;for(auto&v:rr)cp>>v;if(!cp)throw std::runtime_error("invalid checkpoint");}
 const auto start=std::chrono::steady_clock::now();
 while(count<limit){while(!prime(p))p+=12;if(p>2000000000ULL)throw std::runtime_error("prime range exhausted");U root=powmod(3,(p+1)/4,p);if(root*root%p!=3)throw std::runtime_error("invalid root");
  if(!solve_mod(A,C,n,k,root,p,plus)||!solve_mod(A,C,n,k,p-root,p,minus)){p+=12;continue;}
  U im=powmod(mpz_fdiv_ui(modulus.get_mpz_t(),p),p-2,p),i2=(p+1)/2,ir=powmod(2*root%p,p-2,p);
  for(int j=0;j<n*k;j++){U val[2]={(plus[j]+minus[j])*i2%p,(plus[j]+p-minus[j])*ir%p};for(int s=0;s<2;s++){int l=2*j+s;U old=mpz_fdiv_ui(rr[l].get_mpz_t(),p),delta=(val[s]+p-old)*im%p;rr[l]+=modulus*delta;}}
  modulus*=p;count++;p+=12;
  if(count%32==0){bool ok=validate(A,C,n,k,rr,modulus,E,nums);double sec=std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count();std::cerr<<argv[1]<<" primes="<<count<<" bits="<<mpz_sizeinbase(modulus.get_mpz_t(),2)<<" elapsed="<<sec<<" exact="<<ok<<"\n";
   if(ok){std::ofstream out(argv[2]);out<<n<<" "<<k<<" "<<count<<" "<<mpz_sizeinbase(modulus.get_mpz_t(),2)<<"\n"<<E<<"\n";for(int j=0;j<n*k;j++)out<<nums[2*j]<<" "<<nums[2*j+1]<<"\n";if(!out)throw std::runtime_error("write failed");return 0;}
  }
 }
 std::ofstream saved(checkpoint);saved<<count<<" "<<p<<"\n"<<modulus<<"\n";for(auto&v:rr)saved<<v<<"\n";std::cerr<<"checkpoint saved; no exact result yet\n";return 2;
}catch(const std::exception&e){std::cerr<<e.what()<<"\n";return 1;}}
