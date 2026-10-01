# 原circle/Beta state的完整分母渐近及固定长度actual increment blocks

2026-10-01。已独立审读通过，范围见配套审读。结论是同一bisector family中真实coefficient/state及fixed-size原增量block的完整denominator ideal渐近，包含全部primes。它不是增长阶Hankel cofactor ratio的height定理，也不解决主猜想。

## 0. 结论

对v∈K^d，记den(v)={x∈O_K:xv_i∈O_K 对全部i}，即实际共同denominator ideal。固定M>3，h=[K:Q]。令S_n=(s₀(n,U),s₂(n,U))、z_n=β_n(U)S_n为原真实state。则

lim_(n→∞) (1/n)log Norm den(S_n)=h c_S，
lim_(n→∞) (1/n)log Norm den(z_n)=h(log108+c_S)，

c_S=3+2log2−(3/2)log3−π/(2√3)=1.831476246…。

对任意固定非零原有理方向q，令D=2·#supp(q)。同样有

lim (1/n)log Norm den(ΔA_n(q),…,ΔA_(n+D−1)(q))
=h(log108+c_S)=6.513607473…h。 (Block)

M=3单独为c_S=log4、state和一项increment的常数为log432；该域h=1。

这些都是actual共同ideal的渐近，不是仅显示LCM上界。fixed block的大小只依赖q,M；不能把该结论扩展为N增长的Hankel逆。

## 1. 所有n的circle斜率符号，排除隐藏degree降阶

固定任意0<U<4，c≥1。记W_U(z)=(4−z)(z−U)²、dmu=dz/sqrt(z(4−z))，I₀=(0,U)、I₁=(U,4)。设

E_(i,c)=∫_(I_i)W_U^c dmu /∫_(I_i)dmu。

证明

sign(E_(0,c)−E_(1,c))=sign(U−1)。 (Means)

对I₀置z=Ut，所得normalized mean为

U^(2c)·[∫₀¹ t^(−1/2)(4−Ut)^(c−1/2)(1−t)^(2c)dt]
/[∫₀¹ t^(−1/2)(4−Ut)^(−1/2)dt]。

log导数至少2c/U−c/(4−U)>0，当U<8/3。因此E_(0,c)在该区间严格递增。

对I₁置z=U+(4−U)t，mean为V^(3c)乘t²(1−t)的c次幂在density [(U+Vt)(1−t)]^(−1/2)下的平均。density的log导数为−(1−t)/[2(U+Vt)]，介于−1/(2U)和0之间，所以

d/dU log E_(1,c)≤−3c/V+1/(2U)<0，当U>4/(6c+1)。

特别在[4/7,8/3]内，前一个mean递增，后一个递减。U=1时已审的constant S_c identity（等价于W=4sin²3ψ）给两个means相等，故此中间区间上(Mean)成立。

剩余区间不靠未证单调性。full-circle W的mean精确为mu=2U²−4U+4，I₀的max为4U²，I₁的max为4V³/27。

- U≤4/7时，mu>4U²，所以E_(1,1)>mu>max_(I₀)W。Jensen给E_(1,c)≥E_(1,1)^c>(max_(I₀)W)^c≥E_(0,c)
- U≥8/3时，mu>4V³/27，所以E_(0,1)>mu>max_(I₁)W，同样由Jensen得相反严格不等式

于是(Means)对全部0<U<4成立。原circle linear system给

s₂(c,U)=[1/E_(1,c)−1/E_(0,c)]/[mu_1(c)−mu_0(c)]，

其中mu_i是各区间weighted z mean，mu_0<U<mu_1。故

sign s₂(c,U)=sign(U−1)。 (Slope)

特别所有c≥1、所有U≠1都没有degree降阶；U=1对应本原M3，已有S_c=1/binom(2c,c)。

## 2. 任意固定cutoff的混合Hermite helper

令Ptilde^[ell]为原完整μ_T source，只把truncated-log长度换为ell≥1。它仍是odd polynomial，f=X²−U整除它。设b=ceil(ell/2)，定义

P^[ell]=rem(Ptilde^[ell], f^(ell+1)B^b)，B=X²−4，
H_ell=P^[ell]/f=rem(Ptilde^[ell]/f,f^ell B^b)。

原log微分恒等式给1+D(Ptilde^[ell])在f处至少ell阶，在B处至少b阶。ell odd时，z=±1处的首个odd项由两份inverse-symmetry项相消，故阶数由ell升到至少ell+1，正好给ceil(ell/2)。monic remainder保持这些jets。

所以1+D(P^[ell])=f^ell B^b S^[ell](X)，S^[ell] even、degree≤2，并且P^[ell]在f根为0。由同一angular primitive，两circle区间上的Q积分仍分别等于其正角长度。

其leading degree如下：

- ell=2c even≥2时，P^[ell]就是原P_c。由(Slope)，M>3时deg H_ell=6c−1=3ell−1；M3时deg H_ell=6c−3=3ell−3
- ell odd时，若S^[ell]为constant，则f^ell B^b S在I₀、I₁上符号相反，不可能两个积分都为正。因此其X²系数非零，deg H_ell=2ell+2b−1=3ell

这里不需要把helper产生的新小period当成原问题的目标；它只用于原P_n的finite-place reduction。

## 3. Frobenius把pS_n是否为0化为helper的degree检验

固定任何C>0，只考虑n/p≤C、p足够大使p²>6n+2，并排除T和下述有限leading-coefficient norms。令

ell=floor(2n/p)。

若ell=0，原2T L_(2n)格与circle mean1直接给S_n在𝔭整且primitive。

若ell≥1，置a=n−(p−1)/2>0。p倍原log source的j=lp项给

p Ptilde^[2n] ≡ B^((p−1)/2)(Ptilde^[ell])^p mod𝔭。

所以原实际monic remainder满足

pP_n = f^p B^((p−1)/2) R，
R=rem((Ptilde^[ell]/f)^p,(Bf²)^a) mod𝔭。 (F)

和首个窗口相同，D作用后只有R'，故

pS_n=0 mod𝔭 ⇔ R'=0。

residue field是perfect，且R odd；R'=0等价于R=H^p，deg H<6a/p。因为f、B在good prime处squarefree且coprime，

H^p≡(Ptilde^[ell]/f)^p mod f^(2a)B^a

等价于

H≡Ptilde^[ell]/f mod f^ceil(2a/p) B^ceil(a/p)。

精确integer identities为ceil(2a/p)=ell、ceil(a/p)=ceil(ell/2)。并且6a/p≤2ell+2ceil(ell/2)，所以degree限制迫H必须是唯一remainder H_ell，而不能再加modulus倍数。

因此得到actual全参数判据

pS_n=0 mod𝔭 ⇔ p·deg(H_ell mod𝔭)<6n−3p+3。 (Degree)

固定C时ell只有有限种。排掉各本原角和ell≤2C的非零leading coefficient norms及固定清分母primes，deg(H_ell mod𝔭)等于其char0 degree，且对全部𝔭|p同时成立。

若pS_n=0，则S_n整；circle mean1保证它primitive。若pS_n≠0，原LCM格保证其最小coefficient valuation恰为−1。这完整决定实际vector denominator，而非只给一个充分条件。

## 4. M>3的显式prime pattern

写n=cp+t，0≤t<p。对上述所有good primes：

- c=0时，S_n有一层p分母当且仅当t≥(p+1)/2
- c≥1时，S_n有一层p分母当且仅当
  t≥(p+1)/2，或6t≤2p−3
- 其余情形S_n在全部𝔭|p整且primitive

这是把§2的degrees代入(Degree)：odd ell的degree3ell总不满足严格不等式；even ell=2c≥2时条件化为6t>2p−3。边界offset已保留。

M3时even ell一律整、odd ell恰一层，也可直接由S_n=1/binom(2n,n)复核。

## 5. 从固定ratio区间推到全部primes，得到actual c_S

记mathfrak d_n=den(S_n)。对M>3，§4在p≥n/C的有限个bands上给actual exponent：每个发生pole的rational p在所有𝔭|p恰一层，norm贡献h log p。

对固定C使用PNT，再让C→∞，所得常数为

c_S=1+Σ_(c≥1)[1/c−1/(c+1/3)+1/(c+1/2)−1/(c+1)]。

这里首项1来自p∈(n,2n]；后两对分别来自n/p的小数部分[0,1/3]与[1/2,1)。精确offset只移动各固定band端点O(1)，不改变leading项。

尾部不能被省略：原2T L_(2n)格给p<n/C部分的总log norm成本至多h n/C+o(n)，prime powers exponent≥2的总贡献o(n)，固定bad-prime集合只贡献O(log n)。因此先n→∞、再C→∞的上下界都收敛到该同一常数。

第一个级数

Σ_(c≥1)[1/c−1/(c+1/3)]
=∫₀¹3y²/(1+y+y²)dy
=3−(3/2)log3−π/(2√3)。

第二个级数为2log2−1。因此得到§0所列c_S。M3实际den为binom(2n,n)，常数log4。

## 6. 原Beta state的完整ideal

对非导子fixed-prime之外，U,V为units，且β_n=U^(2n)V^(3n)/B_n，B_n为已审正整数。因此逐prime ideal，state共同denominator exponent恰为

v_p(B_n)+denominator_exponent(S_n)。

导子及其余固定primes中，B_n和S_n的可能分母都只有O(log n)，U,V的numerator powers只会取消它们，不改变linear asymptotic。

Stirling给log B_n=(log108)n+O(log n)。故完整state ideal的log norm常数为h(log108+c_S)。堆叠任意非空固定本原角集合也有相同常数：在p≥n/C处所有角共享§4的精确pattern，剩余small-prime贡献仍是O(n/C)+o(n)。

## 7. 固定长度actual increment block继承同一完整常数

对固定非零q，已审observation matrix O_n∈GL_D(K(n))在全部充分大n可逆，并有

Y_n=(ΔA_n(q),…,ΔA_(n+D−1)(q))^t=O_n Z_n。

D固定于M,q。O_n及O_n^−1的entries都是fixed rational functions of n；通过固定整基和denominator norms，可选rational integers d_n,e_n，log d_n,log e_n=O(log n)，使d_nO_n、e_nO_n^−1均在O_K中。

于是actual common denominator ideals的norms满足

|log Norm den(Y_n)−log Norm den(Z_n)|=O(log n)。

即得(Block)。这里确实覆盖逆矩阵numerator带来的new primes，但仅因这个矩阵维数固定且entries为固定K(n)函数，它们的总log高度才是O(log n)。这一步绝不能搬给尺寸N增长的原Hankel C_N。

## 8. 结论边界

本稿算出真实circle coefficient vector、Beta state和固定长度原增量block的完整finite-place leading cost，超过了仅检查固定prime或某一个moving-prime窗口的结论。

它仍未给A_n本身或growing cofactor ratio的完整最小ideal，也没有给主猜想的负norm净量。scalar increment偶尔能多约分，而joint block常数并非其中每一项的lower bound。后续滤波必须在同一原对象上兼顾这些实际denominator与非零小量，不能把state的较低常数当作已清除period extension的分母。

## 阅读导航

[独立审读与准确范围](BISECTOR_ACTUAL_STATE_DENOMINATOR_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#9-r30精确局部分母与新矩阵边界)。
