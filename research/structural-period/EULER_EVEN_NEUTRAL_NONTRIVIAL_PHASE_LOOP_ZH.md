# 偶 level 的实际 +1 通道：同一 η 的非1相位 infinity 固定环

2026-10-01。已独立审读通过。确有非1相位，但剩余root M仍保留容量上界；不宣称CDT改进。

## 0. 明确输入与不能偷作的字符投影

M≥3奇。除原非零有理奇 primitive c 外，要求这个**已经给定的同一方向**满足

c_(2a)=c_a。

不能从任意 η_c=0 对c作doubling/character投影来取得本条件。这里是一个明确条件化的方向族。

其有理空间非零恰当且仅当 −1不属于模M的⟨2⟩；维数为 φ(M)/(2ord_M(2))。一维时是已知odd quadratic方向，本来η非零，不能把那种情形当未知关系反证的新例。更高维情形不擅自把未知关系拆成字符。

定义

f_*=H[2G_c(τ)−G_c(2τ)]，Y_*=T_βT_(1−β)f_*。

系数和2−1=1，所以原target常数严格仍为η_c；仅假设η_c=0。Taylor字段保持Q(ζ_M)，首q频m₀保持且首系数为原来的2倍。

记C=A₀A₁（原row约定，其对应τ矩阵为U₂T²），其与A₁A₀共轭且A₀固定指定向量。

## 1. 精确forcing coset恒等式

写 f₀=HG_c(τ)、f₂=HG_c(2τ)，R重标方向 a↦2⁻¹a。对奇M，C^M的τ矩阵是

γ=[[2M−1,2M],[-2M,-2M−1]]。

在参数2τ中，该矩阵为

γ₂=[[2M−1,4M],[-M,-2M−1]]。

完整 weight−1 Eichler变换把初始(a/M,0)送到(−a/M,0)，所以

H(γτ)F_a(2γτ)=−H(τ)F_a(2τ)+Legendre齐次项。

置σ=τ+1/2。另有精确分式恒等式

4γτ=δσ，δ=[[4M−2,2M+1],[-M,-(M+1)/2]]∈SL₂(Z)。

此处torsion参数精确送到(−((M+1)/2)a/M,0) mod1，即 (−(2⁻¹a mod M)/M,0)。它不是奇a时的字面实数−a/(2M)；下文a/2均指模M的2⁻¹a。H的weight因子与δ分母之比为2。因此

H(γτ)F_a(4γτ)=−2H(τ)F_(a/2)(τ+1/2)+齐次项。

而绝对收敛的q拆分给

F_w(τ+1/2)=−F_w(τ)+2F_w(2τ)
                 +(1/2)F_(w²)(2τ)−(1/2)F_(w²)(4τ)。

代入 G_a(2τ)=F_a(2τ)−2F_a(4τ)，得

C^M f₂=f₂−4f_(Rc)+齐次项。                      (1.1)

所以实际forcing满足 C^M v₂=v₂−4v_(Rc)。在本稿Rc=c的假设下，v_*=2v₀−v₂满足C^M v_*=v_*。这是真实even-level +1通道，不是自由symbols。

## 2. 唯一原η去掉全部齐次余项

已审原infinity展开用T=−1/ε、Q=e^(πiT)，η_c=0时对j=0,1有

H G_c(2^j(−1+ε))
=i2^j θ₂(T)²[−3C_c−R_c(T/2^j)+4R_c(T/2^(j+1))]。

R_c在infinity严格衰减；θ₂²=4Q^(1/2)(1+O(Q²))。于是

f_*=2iθ₂(T)²[−R_c(T)+5R_c(T/2)−4R_c(T/4)]
     =o(Q^(1/2))。

常数half-mode因2·1−1·2=0消失，原η log-mode也已经由同一η_c=0消失。

另一方面C^M f₀=−f₀是已审原infinity恒等式。由(1.1)和Rc=c，C^M f_*−f_*是Legendre齐次解。其∞行为也是o(Q^(1/2))（C只平移T），而任何非零Legendre齐次解在此有非零Q^(1/2)logQ或Q^(1/2)项。因此该齐次差恒为0：

C^M f_*=f_*。                                    (2.1)

没有将η_(Rc)作为新关系使用；Rc=c是系数恒等式。

## 3. 实际 target 与 infinity 的精确有限阶

令a₀为0<a<M/2中c_a≠0的最小代表。doubling不变性迫a₀为奇数：若a₀偶，其半数是更小的unit且系数相同，矛盾。

原target展开中，−G_c(2τ)给非零primitive指数a₀/(2M)，其它原尺度项不能抵消；因此实际target阶恰为2M。η_c=0去掉全部target log。

在§2 infinity展开中，R_c(T/4)给第一个非half exponent

λ=(M+a₀)/(2M)。

因M、a₀均奇，且(a₀,M)=1，λ的既约分母恰为M；其系数非零。故(2.1)中的实际infinity阶恰为M。以上是完整实际函数，而非仅nominal level。

## 4. 全部双Euler period 的固定，不是最高log测试

取β=a/b∈(0,1)既约，要求b奇且b∤M。令z=e(β)、N=lcm(M,b)。N是奇数，且z^M≠1。

沿用已审NONRESONANT_INFINITY_FIXED_LOOP的完整四块压缩递推：对g_j=(BA)^jB，s=2−z−z⁻¹，Chebyshev U_j 在(z+z⁻¹)/2取值，有

b_j=sΣ_(l=0)^(j−1)U_(j−1−l) C^l v，
a_j=A₀⁻¹[b_j+(U_j−U_(j−1))v]，
κ_j=(C−I)b_j+sU_jv，
(C−z)(C−z⁻¹)b_j=s[C^(j+1)−U_jC+U_(j−1)I]v。

本构造C^M v=v，所以z^M≠1保证(C−z)(C−z⁻¹)在此实际cyclic span可逆。j=N−1时U_j=0、U_(j−1)=−1、C^Nv=v，严格得到

a_j=v，b_j=0，κ_j=0。

最后target Pochhammer的实际零period与已审infinity稿相同：一次target跳跃为Pβ(0,κ_j)=0，而本dyadic原target无pole，第一次Euler的target不变germ全纯，故第二次闭target period为0。于是

(BA)^N Y_*=Y_*。                                 (4.1)

A与B^(2M)亦固定Y_*；其base有限cusps可填。g=(BA)^N或gA⁻¹沿origin返回都给同一ordinary Taylor germ Y_*，但对root(1−16t)^(1/(2M))的相位是

exp(2πiN/(2M))=−1。

这正是一个真实非1相位origin返回。它不是旧odd-level center排除中的对象；新neutral forcing的level与实际+1通道已经改变。

## 5. 仍然存在的较粗root障碍

合法子群下界为 G=⟨A,B^(2M),(BA)^N⟩。N为M的奇数倍。对该群mod2M winding不为0，所以2M-root不能下降；然而modM winding仍为0。

折叠core仍是一条2M宽B-cycle、base A-loop，和连接v₁至v_(2M−1)的交替桥 A(BA)^(N−2)。这里N≥3M（因b∤M且两者奇），所以桥内部不发生短长度退化。只有一个有限A-cycle与一个有限B-cycle。

因此全部origin cusps对**M-root**仍只有相位1；target宽2M也是M的倍数。不填∞时，M-root全局下降，仍省去其它M次单位根对应的值。非零doubling-invariant odd方向迫M≥7，故旧两省点界无小M例外：

R≤2K(1/2)²/π≤25π/32<e。

所以(4.1)真正打破了原2M相位限制，却没有打破更粗的M相位容量天花板。不得把它称作CDT突破。

## 6. 全部成本及范围

固定组合2G−G(2τ)只加整数，不扩Taylor字段、不加指数分母；首频m₀不变。所有充分好奇素数的首p² witness仍在n=2m₀p，leading multiplier只是2，故good-prime率仍1/m₀。

互补Euler kernel本身的参数分母成本仍为2Σ_(p|b)[v_p(b)+1/(p−1)]logp；例如β=1/3且3∤M时为log27，原bad-prime radius1可用odd-n Lambert子列的已审无界性证明逐字应用（新G在奇n处只是原2倍）。整数缩放同时付arch代价，不能当收益。

本构造只对已经满足c_(2a)=c_a的方向成立；不处理任意原关系。它给实际非1相位，但当前subgroup仍有root M边界，good-prime成本也未改善。下一建设性门槛是破坏这个剩余M-root约束或真正改变算术profile，而不是继续优化同一桥的radius。

## 阅读导航

[独立审读与准确范围](EULER_EVEN_NEUTRAL_NONTRIVIAL_PHASE_LOOP_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#10-r31新辅助族与完整预算边界)。
