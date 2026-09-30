# 同一本原 Hermite 权重的大素数两层算法：独立审定

同一原始本原族：[完整大素数算法](PRIMITIVE_LARGE_PRIME_PROFILE_ZH.md)、[系数理想](PRIMITIVE_COEFFICIENT_IDEAL_ZH.md)、[kernel降度](PRIMITIVE_KERNEL_SECTOR_CARTIER_ZH.md)、[分类](PRIMITIVE_KERNEL_SECTOR_CLASSIFICATION_ZH.md)、[子集第二份密度](PRIMITIVE_KERNEL_SECTOR_DENSITY_ZH.md)、[外侧第一层判据](PRIMITIVE_OUTER_FIRST_LAYER_ZH.md)。各稿有对应独立审定；第一份完整密度及全范数净量仍开放。

2026-09-30。审读正文 `PRIMITIVE_LARGE_PRIME_PROFILE_ZH.md` §§0–5（包括 §1.1 ShortKernel），数学通过。当前结果是原唯一 P_n、实际 degree 的完整局部两层算法；未得到第一层密度或同对象的完整范数净量，也不使用另一 H_L^{2n} 族的密度替代。以下给出逐式核验，证明不依赖有限扫描。

## 1. 对象、参数及整系数方向

固定 n≥1，R=deg f_M≥1，Q_n=W^nS_n 非零且 W=(4−X²)f_M²。因此 deg Q_n=2m≥2(R+1)n，特别 m≥2n。正文 p²>2m+2 包含所需 p²>2n。p∤2T 保证 p 为奇数且在原圆分域及其实子域不分歧。

方向取 q∈Z^{I_M}；若最初给有理方向，应先乘同一个固定分母成为整数方向。ν_a 是圆分整数（也可由 Chebyshev 商直接写出），故完整方向相加不引入新的局部分母。不能对未清分母的任意有理 q 不加说明地使用最后三分判据。

P_n 的次数是 2m−1：对非零奇 P，D(P) 的最高系数为 (deg P+1) 倍原最高系数，特征零中不会消失。因而正文 Chebyshev 展开恰覆盖全部实际 P_n，而没有把次数上界当实际次数。

## 2. Lift、Jet0 及短核

已审截断 log 构造先逆对称平均，再对首一多项式 𝒯_n=f^{2n+1}(X²−4)^n 取余，精确得到同一唯一 P_n。乘 p 后取余仍线性；首一除法只用整数运算，因此与模 p² 约化交换。

由于 j≤2n<p²，v_p(j)≤1。j=ep 时 p/j=1/e，e<p；其它项为 p 乘一个 p-单位逆元。Sym 仅除以2，T 也是单位。并且 T 偶数使每个 (z^T−1)^j 均被 z²−1 整除；此处的除法是整多项式除法，不是在根上求逆。

模 p 后只有 j=ep 保留。p 奇数给 (−1)^{ep+1}=(−1)^{e+1}，Frobenius 给 (z^T−1)^{ep}=(z^{Tp}−1)^e，故 Jet0 的全部符号正确。

记 A_E 为正文的小截断和。未取余的逆对称平均恰为

Π₀=−[A_E(z^p)−A_E(z^{−p})]/[2T(z−z^{−1})]。

取 s=z^p，插入正文 V_E 定义并用 s−s^{−1}=(z−z^{−1})^p，立即得到

Π₀=(X²−4)^((p−1)/2)V_E(X^p)。

这核准 ShortKernel 的正负号及 X²−4 的选择。KernelD 中写 4−X² 也正确，因为二者相差一个非零常数因子，而那里只是核空间描述。A_E 只有偶数幂，反对称商为奇多项式；degree≤ET−1，分母由2T L_E清除。E<p，故这些分母在当前 p 处均可逆。

对 KernelD 还可直接证明：D(P)=0 在 ±2 强制零阶模 p 为 (p−1)/2；提出 (4−X²)^((p−1)/2) 后方程变成剩余因子的导数为0，因此剩余因子属于 F_p[X^p]。首一取余未必保持此微分核，正文明确保留了这一点。有限个 V_E 并不让随 n 变化的余式自动变成有限固定代数值。

## 3. Raw 的配对系数与完整 log 消去

从 D(P)(2cosθ)=2∂θ[sinθ P(2cosθ)] 可见平均 Fourier 系数为0，所以 Q_n=1+D(P_n) 的径向系数严格等于1。

对 P=Σ_h a_h U_{h−1}(X/2)，对应 Fourier 配对系数满足 λ_{kl}/h=a_h，h=k−l，k+l=2m。一般反射权重的完整 Stokes 分解给该配对

a_h U_{h−1}(X/2)(2−H_m−log(2−X))

以及

a_h∫[C_{kl}(Z,v)−C_{kl}(Z^{-1},v)] (1−2v)/(Z−Z^{-1})dv。

所以正文 ℬ_m 既不缺2，也不多除一次频率 h。其端点插值在每个频率保留；不曾使用各个 Z^h=1。只在所有配对相加以后，用 P_n(X_a)=0 消去整个共同 (2−H_m−log(2−X_a)) 项。特别不能单独把 H_m 计入分母。

C_{kl} 的分子在 v=0、1 同时为0，整除 v(1−v) 后的 v 次数≤2m−2。反对称 Laurent 商是整系数 Chebyshev 多项式，乘1−2v 后次数≤2m−1。故 ℬ_m 是整线性算子，没有额外顶点或面积分母。径向有限差为 −Σ_{j<m}μ_j，核准 Raw 的负号。

## 4. 径向首层、Boundary2 和完整两层判据

令 B=ℬ_m(Θ)，Θ=pP_n mod p²。对每个 monomial，p∫v^d dv=p/(d+1)。d+1≤2m<p²，所以它等于：p∤d+1 时 p 乘单位逆元；d+1=ep 时1/e。由此逐项得到 Boundary2，且这一线性算子在模 p² 上良定义。它确实计算 p² 倍原非径向完整项，必须保留两个求和以及 Θ 的完整一阶 lift。

进一步模 p 时普通部分消失，留下 Σ B_{ep−1}/e；这正是 TopPrimitive 的非径向项。径向的 simplex Cartier 公式来自实际 μ_j，与 f_M 或旋转不变无关，因而对当前实际 m 可直接使用。两者相加给正文首层；p>2n 时 Θ₀=0 才回到此前 angular primitive 定理。

径向精确公式来自展开 (u²+Xuv+v²)^j，并用

∫_Δ u^A v^B du dv=A!B!/(A+B+2)!。

取 A=2a+b、B=b+2c，A+B+2=2j+2<p²。因高阶 Legendre 项全为0，Beta 因子的 p-赋值为

floor(A/p)+floor(B/p)−floor((A+B+2)/p)≥−2。

最后不等式由两个余数之和加2最多等于2p得到；multinomial 是整数，只能提高赋值。仅凭单个阶乘参数<p²并不能孤立地推出“至多2”，这里必需上述两个分子阶乘与分母的联合计算。逐项抽出 p 幂以后，乘 p² 的各项均 p-整，单位部分模 p² 足够精确，故正文算法没有缺失更高精度的需求。

于是 Ω_a 精确等于 p²A_{n,a} mod𝔭²。未分歧使 v_𝔭(p)=1，因此完整方向 Ω_q 的非零模𝔭、仅非零模𝔭²、零模𝔭²，分别等价于实际赋值−2、−1、至少0。该判据针对同一局部分量中完整方向和；坐标单位与否不能替代它。

## 5. 审定范围

通过：同一 P_n 的 Lift、Jet0、KernelD、ShortKernel、完整 Raw、TopPrimitive、Boundary2、径向精确计算和局部三分判据。给出了 p≤2n 时原先缺失的 angular 系数贡献，且保留实际 s_n 齐次化对应的 m。

未证明：有界 n/p 上取余与模 p² lift 压缩成有限固定代数零测试、单层密度极限、所有小素数的统一预算、同一真实方向的完整范数负净量。新算法可以接到 primitive signed-rate 族，却还不是其全部算术预算的闭合。旧 H_L^{2n} 族的密度不在此审定中移植。

审读证据为同目录已审 TRUNCATED_LOG_DENOMINATOR、ANGULAR_PRIMITIVE_TOP，以及一般反射权重的 NONVANISHING_AND_PRIMITIVE §3 和原 REPORT (4.3)–(4.6)。本审定逐项使用一般配对公式，未假定 primitive 权重具有全 M 旋转不变性。

数学审读版本 SHA256：b12211682259db12acc32a6fc8682ba22f50145bb673c543964988ff3d09adc7。正文补明 n、整数方向及 m 下界后应再记录最终指纹。

最终读回：正文仅补明 n≥1、整数方向及 m 下界，并更新通过状态/审稿链接；数学公式未改。最终正文 SHA256：97cf8ebf44602ff3d2528dff0728c43ddbd295b94f4c643f6ad28cf59660ef2a。全文审定通过并冻结。
