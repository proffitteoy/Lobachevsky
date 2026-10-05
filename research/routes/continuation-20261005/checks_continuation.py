"""本轮符号恒等式与精确有理常数核验。证明见 REPORT_ZH.md。"""
from pathlib import Path
from fractions import Fraction as F
from math import gcd,lcm,log
import sys,json,argparse
if hasattr(sys, 'set_int_max_str_digits'):
    sys.set_int_max_str_digits(0)
ROOT=Path(__file__).parent
sys.path.insert(0,str(ROOT/'input/Lobachevsky_five_routes_20261005'))
import checks as old
from checks import Quad,sp

def analytic():
 c,a,u=sp.symbols('c a u',real=True)
 polynomial=(c-a*u)**2-(1-a*a)*(1-u*u)
 assert sp.expand(polynomial-(u*u-2*c*a*u+c*c+a*a-1))==0
 v=sp.symbols('v',positive=True)
 assert sp.expand((1+2*v)*(1-2*v*v)-1-2*v*(1-2*v)*(1+v))==0
 assert sp.expand(((1+2*v)**2-1)/2-((1+2*v)-(1-2*v*v)))==0
 nn,MM,cc=sp.symbols('n M c0',positive=True)
 d=MM*nn+cc;s=2*nn+1
 assert sp.expand(2*s*d-2*MM*nn*(nn+1)-(2*MM*nn*nn+4*cc*nn+2*cc))==0
 # rho=2 的完整有理分离证书。
 assert F(97,56)**2>3
 assert F(483,500)**2>(2+F(97,56))/4
 margin=F(5,4)-F(483,500)-F(9,32)-F(85,36000)
 assert margin==F(7,18000)>0
 assert F(925,1001)>F(16,25)
 assert F(53,32)**2<3
 Rbound=1+F(21,4)*F(81,64)+F(81,64)**2
 assert Rbound<10
 # 一般方向的 R 上界。
 assert 1+F(81,64)**2+F(7,4)*F(81,64)<5
 K=7*(32*2560000000)**2
 z=sp.symbols('z');ss,dd=sp.symbols('s d',real=True)
 R=ss*(1+z*z)+sp.sqrt(3)*dd*z
 D=z**4-z*z+1
 S0=ss*(z*z-2)+sp.sqrt(3)*dd*(z-z**3)
 rem=sp.rem(sp.expand(R*S0-3*(dd*dd-ss*ss)),D,z)
 assert sp.expand(rem)==0
 # 只展示 N=12 常数；全 M 范围来自正文几何证明。
 import mpmath as mp
 mp.mp.dps=70
 gamma=1+2*mp.sin(mp.pi/24);rho=gamma+mp.sqrt(gamma*gamma-1);a12=(gamma+1)/2
 safe=24*mp.log(mp.mpf(32)/9);critical=24*mp.log(rho*rho/a12)
 Bnew=F(K)**3*F(2)**(-114)*F(9,8)**48
 Bold=F(29575)**3*F(2,5)**66
 return {'general_rate':'C_M = 2 M log(rho_M^2/a_M), gamma_M=1+2 sin(pi/(2M)), rho_M=gamma_M+sqrt(gamma_M^2-1), a_M=(gamma_M+1)/2',
         'scope':'every fixed even M>=4 with the original saturated input; no Galois propagation of the period relation',
         'N12_rho_product_critical':str(rho),'N12_safe_rho2_rate':str(safe),'N12_critical_limsup_rate':str(critical),
         'N12_fixed_model_K':str(K),'root_separation_margin':str(margin),
         'fixed_model_sup_R_bound':str(Rbound),'N12_Bnew_n1':str(Bnew),'N12_Bold_n1':str(Bold),
         'finite_n1_keeps_old_smaller_certificate':Bold<Bnew,
         'Bezout_identity_verified':True,'all_symbolic_and_rational_checks_passed':True}

def rational_fusion():
 rows=[]
 for m in range(1,7):
  br=old.rod(m,(1,0));ba,_=old.apery(m,(1,0))
  _,es=old.apery(m,(1,1));_,ed=old.apery(m,(1,-1))
  cm=min(old.rod_delta(m),es/2,ed/2)
  D=lcm(br.a.denominator,br.b.denominator,ba.a.denominator,ba.b.denominator)
  ar,brr,aa,bba=(int(D*z) for z in [br.a,br.b,ba.a,ba.b])
  R0=aa*brr-bba*ar;assert R0!=0
  g=gcd(D,abs(R0));lower=F(D,g)*cm*(6+cm);assert lower>1
  # 有限交叉检验；全部有理系数的量词由原始格的伴随矩阵整除证明提供。
  for q in [(1,-2),(37,18),(10**6+1,-10**6)]:
   s,d=q[0]+q[1],q[0]-q[1];Q=sum(abs(x)for x in q)
   for tt in [F(1,2),F(-17,101),F(1000003,1000033),F(D+1,D),F(0),F(1)]:
    x=old.rod(m,q); y,ey=old.apery(m,q);ex=Q*old.rod_delta(m)
    z=y+tt*(x-y);err=abs(tt)*ex+abs(1-tt)*ey
    denlower=F(D,gcd(D,abs(R0*s*d)))
    assert z.den_norm()>=denlower
    assert old.certificate(z,err,q)>=lower
    up,vp=tt.numerator,tt.denominator
    an=s*(up*ar+(vp-up)*aa);bn=d*(up*brr+(vp-up)*bba)
    gg=gcd(abs(an),abs(bn));assert (R0*s*d)%gg==0
  rows.append({'m':m,'lower_bound_exact':str(lower),'log_lower_bound':old.logf(lower),
               'scope':'all rational t and all integer q with (q1+q5)(q1-q5)!=0; fixed original order pair',
               'all_rational_t_certificate_strictly_above_one':True})
 return rows

def source_gate():
 z=sp.symbols('z',positive=True)
 S=(1-z)**sp.Rational(-1,2)
 f=2*sp.log(2/(1+sp.sqrt(1-z)))
 assert sp.simplify(sp.diff(f,z)-(S-1)/z)==0
 # Tf = 2 log(4)-2 log(z)-f 由同一延拓路径上的平方根反射得到。
 Tf=2*sp.log(4)-2*sp.log(z)-f
 assert sp.simplify((f+Tf)/2-(sp.log(4)-sp.log(z)))==0
 coeff=F(10,9*2**20-10);lower=1/coeff
 assert lower==F(4718587,5)
 return {'actual_projection_word_norm_lower_bound':str(lower),
         'comparison_example_original_coefficients':'binomial(2k,k)/(4^k*k), k>=1',
         'comparison_example_projected_part':'log(4)-log(z)',
         'comparison_example_is_not_the_repository_source':True,
         'actual_saddle_pairing_or_arithmetic_Taylor_not_proved':True,
         'symbolic_derivative_and_projection_identities_passed':True}

def main():
 parser=argparse.ArgumentParser(description=__doc__)
 parser.add_argument('--write-frozen',action='store_true',help='显式刷新冻结核验记录')
 args=parser.parse_args()
 out={'analytic':analytic(),'rational_fusion':rational_fusion(),'source_gate':source_gate(),'all_assertions_passed':True}
 target=ROOT/('continuation_checks.json' if args.write_frozen else 'continuation_checks.recomputed.json')
 target.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
 if not args.write_frozen and (ROOT/'continuation_checks.json').exists():
  frozen=json.loads((ROOT/'continuation_checks.json').read_text())
  def exact_view(x):
   if isinstance(x,dict): return {k:exact_view(v)for k,v in x.items()if not k.startswith('log_') and k not in {'N12_rho_product_critical','N12_safe_rho2_rate','N12_critical_limsup_rate'}}
   if isinstance(x,list): return [exact_view(v)for v in x]
   return x
  if exact_view(frozen)!=exact_view(out): raise ValueError('精确核验与冻结结果不一致')
  print('冻结结果的全部精确字段一致')
 print('all assertions passed')
 print('N12 safe / limiting rate:',out['analytic']['N12_safe_rho2_rate'],out['analytic']['N12_critical_limsup_rate'])
 print('rational fusion log lower bounds:',[r['log_lower_bound']for r in out['rational_fusion']])
if __name__=='__main__':main()
