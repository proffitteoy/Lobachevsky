# 全部2幂导子的多角 projective 分离：determinant、有限覆盖与低阶根矩

2026-10-01。新的全参数证明，已通过独立审定，见 [PRIMITIVE_PROJECTIVE_SEPARATION_REVIEW_ZH.md](PRIMITIVE_PROJECTIVE_SEPARATION_REVIEW_ZH.md)。本稿只证明不同角的ordinary差分模不互为rank1 twist或dual-twist；joint多因子群及多角Ext在此之后另证，不抢先升级。

## 0. 对象与结论

令 M=4R=2^k≥8，R=2^s≥2，e=R+1。K=Q(ζ_M+ζ_M^−1)，[K:Q]=R。对本原上半角 θ_a=2πa/M，0<a<M/2，记原ordinary差分模 A_a，rank R。原相位写为 H_a=κ_a g_a²，其中g_a可取首一；实际未首一写法为

g_a(v)=v Re(1+(ζ_M^a−1)v)^R。

已审资料给：g_a的有限cover monodromy为S_e，平方后deleted Ind局部系统不可约，其Mellin恰为A_a；所有good-p对象和char0/Mellin桥使PV群为GL_R。

**定理。** 若 a≠b，则在C(n)上不存在任何rank1差分模L使

A_b≅A_a⊗L，或 A_b≅A_a^∨⊗L。

证明不依赖解出critical points，也不使用有限导子扫描。无限部分由一个degree12证书与[K:Q]=R闭合；R=2,4,8是这一度数论证唯一的有限例外，本文给精确余式。

## 1. 相同determinant divisor迫rank1 twist成为constant

对首一g_a，已审Dixon–Anderson公式给

det C_a(n)=d_a F_e(n)，d_a=κ_a^R disc(g_a)²≠0，
F_e(n)=[(2n+1)(2n+2)]^e / ∏_(j=1)^(2e)(2en+e−1+j)。 (1.1)

所有角只改变常数d_a，完整有理n因子F_e相同。矩阵C_a或一致左模的C_a^T具有相同determinant。

设A_b≅A_a⊗L，取L的rank1 shift为ℓ(n)∈C(n)^×。对同构取determinant得到

ℓ(n)^R = c·p(n+1)/p(n)，c∈C^×，p∈C(n)^×， (1.2)

必要时将p取倒数，不影响论证。

对每个复数平移轨道Ω=α+Z，定义ν_Ω(h)=Σ_(x∈Ω)ord_x h；有理函数只出现有限个非零项。对shift quotient其总和为0，所以(1.2)给Rν_Ω(ℓ)=0，继而ν_Ω(ℓ)=0，对每个Ω成立。

这是足以显式构造rational gauge的条件。将ℓ的finite divisor按各Ω写作整数序列d_j，有限支撑且Σd_j=0。解有限支撑整数序列b_j使b_(j+1)−b_j=d_j，再取相应线性因子乘积h(n)。则ℓ/[h(n+1)/h(n)]没有任何finite零或pole，故是常数γ。于是

L≅L_γ，shift L_γ=γ∈C^×。 (1.3)

没有提取p的R次方根，没有引入代数n扩域或未下降的character。标准twist已经压成真正C(n)上的constant shift。

## 2. constant Mellin twist恢复为原有限cover的缩放

使用已审CHAR0_MELLIN_BRIDGE的exact fully faithful tensor Serre equivalence。constant shift L_γ是点对象δ_γ（或按反向规范δ_(γ^−1)）的Mellin；与其卷积是t坐标的乘法dilation。

A_b≅A_a⊗L_γ因此迫原simple int对象N_b与N_a的某个t-dilation同构。这里从Serre quotient回到int满子类保留Hom，两个simple对象均无Kummer sub/quotient，所以是真正middle-extension同构，不仅是加上某些negligible对象后的virtual等式。

须保留原相位尺度H_a=κ_a g_a²：在t=s²的拉回上，原a对象先分成L_a(s/√κ_a)⊕L_a(−s/√κ_a)。对b亦然。将两边固定非零常数尺度以及t-dilation的平方根完整吸收到同一个α，并重新固定s的尺度后，由已审Ind分解，common open上的两边可写为

L_b(s)⊕L_b(−s)，L_a(αs)⊕L_a(−αs)，α∈C^×，α²为该dilation系数。

L_a及负拉回各自不可约且彼此不同构；L_b同样。因此半单分解唯一性迫

L_b(s)≅L_a(εαs)，ε∈{1,−1}。 (2.1)

选α仅在C常数域用于反证，不作为原K的filter系数，亦不增加任何算术收益。

## 3. deleted S_e标准表示恢复natural cover

L_a是g_a(v)=s的degree-e置换表示减去常数线；其monodromy是faithful S_e标准表示。式(2.1)使两个π₁表示有同一kernel，并给两个S_e像之间的group isomorphismφ，同时保留标准character。

标准character为“natural permutation的fixed-point数减1”。transposition的character值是e−3；只有移动恰两个点的置换有此值，所以φ保transposition类。

对e≥5，任意两不同transpositions不对易当且仅当对应的两条边相交。大小e−1≥4的最大两两相交边集只能是同一vertex的star（若三条组成triangle，则不能再加第四条）；故φ置换这些canonical stars，也即置换e个natural vertices。于是φ由natural permutation共轭给出。对e=3，三条transpositions的任意置换亦由S₃内共轭给出。这里只有e=3,5,9,…，无需处理其它次数或依赖S₆外自同构。

因此(2.1)不仅是两个linear permutation representations同构，还恢复相同的natural π₁-set。两个degree-e finite covers在common open同构，normalization使它延拓成P¹上的function-field cover同构。

源域都是C(v)，其同构是Möbius变换。g_a、g_b是polynomial，∞是s=∞纤维的唯一点；cover同构必把∞送∞，所以这个Möbius变换实际是affine。于是必须有

g_b(Av+B)=D g_a(v)，A,D∈C^×。 (3.1)

所有根都是真实互异实数，故把两不同根作比还可得A,B∈R。以下只用更弱的complex affine invariance。

## 4. 一个低阶根矩 invariant

对degree e多项式的全部根ρ_i，定义

p_j=Σ_iρ_i^j，μ₂=p₂−p₁²/e，
μ₃=p₃−3p₁p₂/e+2p₁³/e²，J=μ₃²/μ₂³。 (4.1)

μ₂非零：本题全部根真实互异，故它是严格正的中心二阶矩。输入变量affine变换使μ_j乘同一个比例的j次方，故J不变；输出非零尺度也不影响根。所以(3.1)迫J_a=J_b。

取初始ζ=e^(2πi/M)、θ=π/(2R)，定义

q=i(ζ+1)/(ζ−1)=cot(π/(4R))∈K。

注意i=ζ^R，且复共轭同时将i和分式变号，所以q确为实圆分域元素。记u=ζ−1；R偶且ζ^R=i给tan(arg u^R)=1，因此

Re(u^(R−1))/Re(u^R)=(q−1)/2，
Re(u^(R−2))/Re(u^R)=(1−q²−2q)/4，
Re(u^(R−3))/Re(u^R)=(−1+3q²+3q−q³)/8。 (4.2)

这些也可从u^−1=−(1+iq)/2逐项展开得到。R=2时第三个binomial系数为0，下式仍有效。

未首一g=vΣ_(j=0)^R binom(R,j)Re(u^j)v^j。首一化后的top3 coefficients分别为R乘(4.2)第一式、binom(R,2)乘第二式、binom(R,3)乘第三式。Newton identities遂直接给

μ₂=R[(2R²−1)q²−2q+1]/[4(R+1)]，
μ₃=−R(R−1)[(2R³+1)q³−(6R+3)q²−3q+1]/[8(R+1)²]。 (4.3)

置

A_R(q)=(2R³+1)q³−(6R+3)q²−3q+1，
B_R(q)=(2R²−1)q²−2q+1。

则

J(q)=(R−1)² A_R(q)² / [R(R+1) B_R(q)³]。 (4.4)

这是只用top3 coefficients的有理式，不是critical-value数值拟合。

## 5. 循环Galois群把全角分离化为一个involution

Gal(K/Q)≅(Z/2^kZ)^×/{±1}是循环C_R。可用5为生成元及v₂(5^(2^h)−1)=h+2逐步证明其order=R。

其唯一order2元素由ζ↦−ζ给出，作用为

q↦−1/q。 (5.1)

q是实非零数，不能等于−1/q。循环2群的任一非平凡子群都含唯一order2元素，因此q的stabilizer平凡，[Q(q):Q]=R。

对一般σ_a，必须连同i=ζ^R一起共轭，故σ_a(q)=(-1)^((a−1)/2)cot(πa/(4R))；它不总是physical上半角的正cot值。下面只从原g的K系数恒等式运输J，不共轭实大小或擅自丢掉这个符号。

同样，只要J(q)≠J(−1/q)，J也有平凡stabilizer，必生成整个K。此后它的R个Galois共轭两两不同。g_a的coefficients及J_a正是g_1、J_1的相应Galois共轭，所以不同本原上半角必有J_a≠J_b。

下面用一个统一degree证书严格证明这项非固定性。

## 6. degree12证书及仅三个有限例外

定义多项式

A_R^*(q)=q³ A_R(−1/q)=q³+3q²−(6R+3)q−(2R³+1)，
B_R^*(q)=q² B_R(−1/q)=q²+2q+2R²−1，
D_R(q)=A_R(q)² B_R^*(q)³−A_R^*(q)² B_R(q)³。 (6.1)

由真实二阶矩正性，B_R(q)、B_R(−1/q)均非零。故J(q)=J(−1/q)当且仅当D_R(q)=0。

D_R的degree至多12，而其q¹²系数恰为

(2R³+1)²−(2R²−1)³
=−2(R+1)²(2R⁴−4R³+2R−1)≠0。 (6.2)

最后一因子=2R³(R−2)+2R−1>0，对全部R≥2成立。因此D_R确为非零degree12多项式。若R≥16，其degree严格小于q的minimal degree R，所以D_R(q)不可能为0。这一步覆盖全部R=2^s≥16，不需要计算任一高R的coefficients。

剩余R=2,4,8的minimal polynomial为

P_R(q)=Σ_(j=0)^R binom(R,j)ε_j q^(R−j)，(ε₀,ε₁,ε₂,ε₃)=(1,−1,−1,1)并以4为周期。 (6.3)

这是((q+i)^R−i(q−i)^R)/(1−i)；由ζ=(q+i)/(q−i)、ζ^R=i可见它消去q。它首一degree R，结合§5便确是minimal polynomial，而不是一个未经核准的annihilating factor。

按(6.1)(6.3)作首一多项式除法，精确余式如下：

R=2：331776(99q+41)。

R=4：12800(36832583q³+37941220q²−30813465q−7340508)。

R=8：7776(172325853q⁷+469961009q⁶−1188744305q⁵−1296951661q⁴+1124507399q³+534335827q²−156830571q−19446735)。

每个余式都非零且degree<R，所以D_R(q)≠0。这些恒等式已作精确代数核验；有限例外的核验不替代上面的无限degree论证。

于是J生成K，§3所迫的任何不同角affine equivalence均不可能。结合§1–3，所有不同角的标准rank1 twists被排除。

## 7. dual-twist的完整轨道整数障碍

对(1.1)的F_e，分母的2e个roots在C/Z上恰覆盖全部j/(2e)轨道各一次。分子在0及1/2轨道各有e重零；抵消后

ν_0(F_e)=ν_(1/2)(F_e)=e−1=R，
ν_(j/(2e))(F_e)=−1，对其它2e−2个轨道。 (7.1)

假设A_b≅A_a^∨⊗L。determinant在任一后者轨道上给

−1=+1+Rν_Ω(ℓ)，即Rν_Ω(ℓ)=−2。

当R≥4时不可能，因为ν_Ω(ℓ)是整数。这个论证保留完整所有finite n-place divisor轨道，不只看整数轨道。

当R=2，任意rank2模的dual同构于自身张量determinant的逆。因此A_b≅A_a^∨⊗L已归于某个标准rank1 twist，前文同样排除。无需在R=2强用不可用的整除障碍。

故定理两类twists全部排除。

## 8. 结论边界及依赖

本稿完成的是原ordinary family的全多角projective非同构。所有反证均在C(n)上进行，因此更强于仅原K(n)排除；但没有构造扩域算子，也没有增加或节省任何真实分母。

一般rank1 divisor分类、Mellin tensor商与finite-cover同一性均按正文显式核算。前置文件为：primitive-ordinary-module 的Dixon determinant；primitive-chord-monodromy的已审Ind与good-p；primitive-tensor-galois的已审CHAR0_MELLIN_BRIDGE。自然cover恢复用§3的elementary transposition/star论证，避免隐藏有限群分类依赖。

下一步才是把这些projective排除用于多因子Goursat，并核多角q的actual tensor和trace Ext。本文不直接宣称已排尽所有bad filters、已改善全部places净量或已证明原Λ线性无关。
