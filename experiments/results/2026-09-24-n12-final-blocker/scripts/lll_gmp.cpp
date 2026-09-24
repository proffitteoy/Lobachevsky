// Integer row operations are exact (GMP). Floating Gram-Schmidt only selects
// operations; the returned candidates require independent exact verification.
#include <gmpxx.h>
#include <vector>
#include <iostream>
#include <algorithm>
#include <stdexcept>
#include <cmath>
using namespace std;
int main(int argc,char**argv){
 int r,c;cin>>r>>c; if(r<1||c<r)return 2;
 vector<vector<mpz_class>> a(r,vector<mpz_class>(c));size_t bits=1;
 for(auto &row:a)for(auto &x:row){cin>>x;bits=max(bits,mpz_sizeinbase(x.get_mpz_t(),2));}
 mpf_set_default_prec(max<size_t>(1024,4*bits+1024));
 vector<vector<mpf_class>> mu(r,vector<mpf_class>(r));vector<mpf_class>B(r);
 auto recompute=[&](){
  for(int i=0;i<r;i++){
   for(int j=0;j<=i;j++){
    mpz_class dot=0;for(int k=0;k<c;k++)dot+=a[i][k]*a[j][k];
    mpf_class t(dot);
    for(int k=0;k<j;k++)t-=mu[i][k]*mu[j][k]*B[k];
    if(i==j){B[i]=t;if(t<=0)throw runtime_error("Insufficient GS precision or dependent input");}
    else mu[i][j]=t/B[j];
   }
  }
 };
 recompute();int k=1;long steps=0,swaps=0;
 mpf_class delta=mpf_class(3)/4;
 while(k<r){
  if(++steps>500000){cerr<<"step limit\n";break;}
  for(int j=k-1;j>=0;j--){
   mpf_class t=mu[k][j]+mpf_class(0.5);mpf_floor(t.get_mpf_t(),t.get_mpf_t());
   mpz_class q(t);if(q==0)continue;
   for(int z=0;z<c;z++)a[k][z]-=q*a[j][z];
   for(int z=0;z<j;z++)mu[k][z]-=mpf_class(q)*mu[j][z];mu[k][j]-=mpf_class(q);
  }
  if(B[k]>=(delta-mu[k][k-1]*mu[k][k-1])*B[k-1]){k++;continue;}
  mpf_class v=mu[k][k-1], nb=B[k]+v*v*B[k-1];
  if(nb<=0){recompute();continue;}
  mpf_class nm=v*B[k-1]/nb;
  B[k]=B[k]*B[k-1]/nb;B[k-1]=nb;
  swap(a[k],a[k-1]);for(int j=0;j<k-1;j++)swap(mu[k][j],mu[k-1][j]);
  mu[k][k-1]=nm;
  for(int i=k+1;i<r;i++){
   mpf_class z=mu[i][k];mu[i][k]=mu[i][k-1]-v*z;mu[i][k-1]=z+nm*mu[i][k];
  }
  swaps++;if(swaps%5000==0)recompute();k=max(1,k-1);
 }
 cerr<<"rows "<<r<<" cols "<<c<<" bits "<<bits<<" steps "<<steps<<" swaps "<<swaps<<"\n";
 cout<<r<<" "<<c<<"\n";for(auto&row:a){for(auto&x:row)cout<<x<<" ";cout<<"\n";}
}
