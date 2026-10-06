#include <gmpxx.h>
#include <vector>
#include <array>
#include <iostream>
#include <fstream>
#include <iomanip>
using R=mpf_class;using V=std::vector<R>;
V rd(std::ifstream&f){int n;f>>n;V v(n+1);for(auto&x:v){std::string a;f>>a;x=R(mpq_class(a));}return v;}
R pol(V p,R k){R x=0;for(int j=p.size()-1;j>=0;j--)x=x*k+p[j];return x;}
R powi(R a,int n){R x=1;while(n){if(n&1)x*=a;a*=a;n>>=1;}return x;}
int main(int argc,char**argv){mpf_set_default_prec(768);std::ifstream f(argv[1]);int N,p,J;f>>N>>p>>J;std::string a;f>>a>>a>>a;V Q=rd(f);std::array<std::array<V,3>,3>P;for(int i=0;i<3;i++)for(int j=0;j<3;j++)P[i][j]=rd(f);R lam=385275365;for(int j=0;j<25;j++)lam-=(lam*lam*lam-385277200*lam*lam+R("707092545536")*lam-R("17592186044416"))/(3*lam*lam-770554400*lam+R("707092545536"));R c=16/lam,sc=c/(16*powi(R(2),12));std::array<R,3>v={-29160*sc,-116640*sc,-466560*sc};std::cout<<std::setprecision(100);for(int k=1;k<=6400;k++){if(k==100||k==200||k==400||k==800||k==1600||k==3200||k==6400)std::cout<<k<<" "<<-v[0]*powi(R(k),19)<<"\n";std::array<R,3>nv{};for(int i=0;i<3;i++)for(int j=0;j<3;j++)nv[i]+=c*pol(P[i][j],R(k))*v[j]/pol(Q,R(k+1));v=nv;}}
