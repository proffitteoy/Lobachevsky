# 全period pole grid：双极点辅助族、完整系数整性和全M误差

2026-10-01。已独立审读通过。它不使用原circle state或Hankel逆，也不是径向Rodrigues参数的修正。所有M≥3、所有固定原方向均保留；现有范数预算仍未获胜。

## 1. 主文献边界及改变构造的理由

Krattenthaler–Rivoal, *On a linear form for Catalan's constant*, arXiv:0810.1927，作者原文 https://rivoal.perso.math.cnrs.fr/articles/catandrews.pdf ，§3 Lemma1证明integer-valued binomial bricks在整数点的H阶divided derivative由L_n^H清分母，§3–4的更强消去使用特定well-poised transformations。

原径向Beta correction经已证(G)展开为

Σ_(j=0)^(d−1) b_(d,j)(m+1)_j(2n+1)_j z^j/[j!(3n+3/2)_j]，z=V/4，

及其一次shift。此处z随原角及共轭变化。该文使用的Andrews变换在argument1，Whipple步骤在−1；尚无匹配原参数的specialization。Pfaff将z送−V/U，并非一般恒等于−1。这里不声称不存在更深的代数变换，只说明当前不具备移用其content theorem的输入。

因此改在原周期序列上直接布置全部pole，使period coefficient、Li₁消去和完整系数格先于任何U-specialization成立。下文只使用并重证上述一阶binomial brick事实，不引用尚未匹配的Andrews消去。

## 2. 全部原period与有理函数

固定M≥3，K=Q(ζ_M+ζ_M^−1)。原角θ_a=2πa/M∈(0,π)，定义

ν_a=sinθ_a/sinθ₁∈O_K，u_a(k)=sin(kθ_a)/sinθ_a∈O_K，
u_q(k)=Σ_a q_aν_a u_a(k)=Σ_a q_a sin(kθ_a)/sinθ₁，q∈Z^{I_M}固定非零。

u_q是M-periodic、mean0，并且原目标

Ξ_q=Σ_(k≥1)u_q(k)/k²=Σ_a q_aν_a Ξ(θ_a)
=(sinθ₁)^−1Σ_a q_a Cl₂(θ_a)。

所以Ξ_q=0恰对应原有理q的Lobachevsky关系。ν_a是固定的原K代数整数，其全部共轭有界；不得省略它或把原q悄悄替换为另一个有理方向。

有理q先清固定分母。所有σ∈Gal(K/Q)把u_q运输为相应原角序列，仍mean0、period M、有界。

定义

R_n(t)= [∏_(i=1)^n(t−i)]²/[∏_(j=0)^n(t+Mj)]²，
E_n(q)=Σ_(k≥1)u_q(k)R_n(k)。 (R)

级数绝对收敛；k=1,…,n各项精确为0。部分分式写成

R_n(t)=Σ_(j=0)^n [a_(n,j)/(t+Mj)²+b_(n,j)/(t+Mj)]。

其double coefficients明确为

a_(n,j)=M^(−2n) binom(n,j)² binom(Mj+n,n)²>0。 (a)

又R_n(t)=O(t^−2)，故Σ_j b_(n,j)=0。全部pole相隔完整M，而不是仅half-period，所以移位时u_q(k+Mj)=u_q(k)。因此

E_n(q)=Q_n Ξ_q+A_n(q)，Q_n=Σ_j a_(n,j)>0， (Period)
A_n(q)=−Σ_j[a_(n,j)H₂(Mj;q)+b_(n,j)H₁(Mj;q)]，
H_s(N;q)=Σ_(k=1)^N u_q(k)/k^s。 (A)

没有Li₁残留，也没有Li₃或其它新增period。Q_n是同一个正有理标量，独立于原角和q；不对不同角使用不同的未知归一化。

## 3. 完整系数整性及整个A的finite-place格

令L_N=lcm(1,…,N)。则

M^(2n)a_(n,j)∈Z，
M^(2n+1)L_n b_(n,j)∈Z。 (Coeff)

证明第二式不能把harmonic项的最大endpoint误算成Mn后就停止。置ε=t+Mj、
B_j(ε)=binom(ε−Mj−1,n)，
D_j(ε)=∏_(l≠j)(1+ε/[M(l−j)])^(−2)。

有精确local式

ε²R_n(−Mj+ε)=M^(−2n)binom(n,j)² B_j(ε)²D_j(ε)。

B_j(0)∈Z；对任意integer x，L_n·d/dx binom(x,n)∈Z。可由Vandermonde binom(x+ε,n)=Σ_r binom(x,n−r)binom(ε,r)及[ε]binom(ε,r)=(−1)^(r−1)/r直接证明。又M L_n D_j'(0)∈Z。取一次系数即得(Coeff)，包括所有prime。

因为L_n|L_(Mn)，整个原A满足

D_n A_n(q)∈O_K，D_n=M^(2n+1)L_(Mn)²。 (I)

这里double-pole部分由M^(2n)L_(Mn)²清分母；simple-pole部分由M^(2n+1)L_n L_(Mn)清分母，整除所列D_n。此格覆盖完整(A)，并非state或单个residue的格。

Q_n的正整数numerator可明确写为

M^(2n)Q_n=Σ_j binom(n,j)²binom(Mj+n,n)²∈Z_{>0}。

本文不声称该整数没有新prime或与A有未证gcd消去。可以直接使用未除Q_n的(Period)，其全部系数已由(I)控制；若坚持period coefficient1，则D_n Q_n是正整数，并且(D_n Q_n)(A_n/Q_n)∈O_K，所有新增prime都在这个明确整数中。

## 4. 原误差的统一复轮廓界

令

K_q(z)=(π/M)Σ_(r=1)^M u_q(r)cot(π(z−r)/M)。

它在每个integer k的residue恰为u_q(k)。mean0消掉上下半平面的常数项，所以在所有Re z为半整数的竖线上

|K_q(x+iy)|≤C_(M,q)exp(−2π|y|/M)， (K)

常数同时适用于全部σ；这是cot的指数展开及离pole至少1/2的直接结果。

在Re z=x_n=n+1/2右侧闭合矩形，R_n无pole。右边界趋∞，上下边界趋±i∞，利用R_n(z)≤1/|z|²（Re z≥x_n，逐项配对）和(K)可消去边界。由residue theorem，

E_n(q)=−(1/(2πi))∫_(x_n−i∞)^(x_n+i∞)R_n(z)K_q(z)dz。 (C)

这里只包围k≥n+1，其余正整数项已由真实numerator双零精确消失。

当|y|≤n，numerator每个square factor至多2n²。denominator的j=0项至少n²，j=1,…,n项至少n²，其中至少n/2项还至少(1+M/2)²n²。因此

|R_n(x_n+iy)|≤n^−2[4/(M+2)]^n。

当|y|>n，逐项配对给|R_n(x_n+iy)|≤|x_n+iy|^−2≤n^−2。代回(C)，得

|E_n(q)|≤C_(M,q)n^−2{[4/(M+2)]^n+exp(−2πn/M)}。

特别令

δ_M=min{log((M+2)/4),2π/M}>0，

则E_n(q)=O_(M,q)(n^−2 exp(−δ_M n))，所有σ同时成立。 (Small)

这是真正原kernel的误差界，未替换成某个单独正Beta moment或未证complex saddle。

## 5. Q_n增长和全部embedding成本

由(a)的正项和binomial bounds，

Q_n≥M^(−2n)binom((M+1)n,n)²
 =exp([2(M+1)log(1+1/M)+o(1)]n)，
Q_n≤M^(−2n)binom((M+1)n,n)² binom(2n,n)
 =exp([log4+2(M+1)log(1+1/M)+o(1)]n)。

故Q_n最终≥1，且其所有embedding完全相同。由(Period)，每个σ的代数余项满足|σA_n|=O_(M,q)(Q_n)，不是无说明地宣称bounded。除以Q_n后的余项全部共轭有界，同时指定embedding的误差进一步缩小。

(I)的显示有限处成本为

log Norm((D_n))=h_K[2logM+2M]n+o(n)。

若用未归一化form，其他h_K−1个embedding还须计入Q_n的增长；若归一化，D_nQ_n的整数成本增加相同标量Q_n的全部有限处上界。这两种记账不能择优漏项。

## 6. 原反证协议下的明确最终非零选择

本节只解决nonzero，不能误作本新族的独立signed渐近。令r_n=floor((Mn−1)/6)，最终r_n≥1。已审原bisector形式J_(r_n)(q)=Ξ_q+A_(r_n)(q)满足指数小量、全部代数共轭有界，且固定非零q时最终非零。

在原假设Ξ_q=0下，若本新A_n(q)≠0，取F_n=E_n(q)、c_n=Q_n；若A_n(q)=0，取F_n=E_n(q)+J_(r_n)(q)、c_n=Q_n+1。

于是F_n=c_nΞ_q+B_n(q)，原反证假设下最终非零。两种误差均指数趋0，明确率可取δ_M与(M/6)(−logλ_q)中的较小值；固定polynomial因子不影响指数。

原bisector格为4M L_(3r_n+1)L_(6r_n+1)，且6r_n+1≤Mn。因此

D_n^*=4M D_n

同时清掉新A_n与旧A_(r_n)，仅增加固定因子。所有其它embedding的B_n为O(Q_n+1)。若要原period coefficient精确1，取F_n/c_n；此时c_n>0，并且D_n^* c_n∈Z_{>0}，

(D_n^*c_n)(B_n/c_n)∈O_K。

这包括Q_n numerator的所有prime，未借助未知新prime gcd，也没有把固定state rate当作full-A rate。

## 7. 仍需真正推进的算术

这是一个全M、同一原weight-two period、完整显式系数整性、严格误差与最终非零都落实的不同family。当前粗范数证书不赢：有限处已有h_K(2logM+2M)n，而实处所证gain仅δ_Mn，另外未归一化还有Q_n的其它embedding成本。

真正可继续检查的是(A)中按pole移位形成的harmonic tails是否有全prime共同content。只把(Coeff)改善后便删掉L_(Mn)²不合法；例如M=4,n=1,单角u(k)=sin(kπ/2)，精确计算给Q₁=13/8、A₁=−215/144，含3²分母，尽管L_n=1。这个例子只否定无条件全删的恒等式，不声称渐近下界。

## 阅读导航

[独立审读与准确范围](BISECTOR_FULL_PERIOD_DOUBLE_POLE_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#10-r31新辅助族与完整预算边界)。
