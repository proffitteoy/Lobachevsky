// Exact elementary O_K column reduction. No claim of globally shortest basis.
#define main basis_constructor_main
#include "ok_basis.cpp"
#undef main
using Mat=std::vector<std::vector<Q>>;
Z vnorm(const Mat&N,int j){Z a=0;for(const auto&row:N)a+=row[j].a*row[j].a+3*row[j].b*row[j].b;return a;}
void scalar(Mat&N,Mat&T,int j,Q u){for(auto&row:N)row[j]=row[j]*u;for(auto&row:T)row[j]=row[j]*u;}
bool balance(Mat&N,Mat&T,int j){bool changed=false;while(true){Z a=vnorm(N,j),c=0;for(const auto&row:N)c+=row[j].a*row[j].b;Z plus=7*a+24*c,minus=7*a-24*c;if(plus<a&&plus<=minus){scalar(N,T,j,Q(2,1));changed=true;}else if(minus<a){scalar(N,T,j,Q(2,-1));changed=true;}else break;}return changed;}
int main(int argc,char**argv){try{
 if(argc!=3)throw std::runtime_error("usage reduce_ok IN OUT");std::ifstream in(argv[1]);int k,s,r;unsigned long steps;in>>k>>s>>r>>steps;Mat original(k,std::vector<Q>(s));for(auto&row:original)for(Q&v:row)in>>v.a>>v.b;Mat N=original,T(s,std::vector<Q>(s));for(int i=0;i<s;i++)T[i][i]=Q(1);unsigned long rounds=0;
 while(true){for(int j=0;j<s;j++)balance(N,T,j);if(s==1)break;if(vnorm(N,1)<vnorm(N,0)){for(auto&row:N)std::swap(row[0],row[1]);for(auto&row:T)std::swap(row[0],row[1]);}
  Z A=vnorm(N,0),C=vnorm(N,1),B=0,D=0,E=0;for(auto&row:N){const Q&x=row[0];const Q&y=row[1];B+=6*x.a*x.b;D+=x.a*y.a+3*x.b*y.b;E+=3*(x.b*y.a+x.a*y.b);}Z den=3*A*A-B*B;if(den<=0)throw std::runtime_error("nonpositive metric");Z q0=nearest(3*A*D-B*E,den),q1=nearest(A*E-B*D,den);Q best;Z bestnorm=C;
  for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++){Z x=q0+i,y=q1+j,z=C-2*(x*D+y*E)+A*x*x+2*B*x*y+3*A*y*y;if(z<bestnorm){bestnorm=z;best=Q(x,y);}}
  if(zero(best))break;for(auto&row:N)row[1]=row[1]-row[0]*best;for(auto&row:T)row[1]=row[1]-row[0]*best;if(vnorm(N,1)!=bestnorm)throw std::runtime_error("metric mismatch");if(++rounds%100==0)std::cerr<<"rounds "<<rounds<<std::endl;if(rounds>50000)throw std::runtime_error("iteration guard");
 }
 for(int i=0;i<k;i++)for(int j=0;j<s;j++){Q v;for(int l=0;l<s;l++)v=v+original[i][l]*T[l][j];if(!(v==N[i][j]))throw std::runtime_error("basis identity");}Q detT=s==1?T[0][0]:T[0][0]*T[1][1]-T[0][1]*T[1][0];if(abs(norm(detT))!=1)throw std::runtime_error("nonunit determinant");std::ofstream out(argv[2]);out<<k<<" "<<s<<" "<<rounds<<"\n";for(auto*M:{&N,&T})for(const auto&row:*M){for(const Q&x:row)out<<x.a<<" "<<x.b<<" ";out<<"\n";}std::cerr<<"exact reduction finished after "<<rounds<<" rounds\n";return 0;
 }catch(const std::exception&e){std::cerr<<e.what()<<"\n";return 1;}}
