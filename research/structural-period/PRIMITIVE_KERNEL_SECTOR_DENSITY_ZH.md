# 同一本原族 kernel 子集的第二份分母密度

同一原始本原族：[完整大素数算法](PRIMITIVE_LARGE_PRIME_PROFILE_ZH.md)、[系数理想](PRIMITIVE_COEFFICIENT_IDEAL_ZH.md)、[kernel降度](PRIMITIVE_KERNEL_SECTOR_CARTIER_ZH.md)、[分类](PRIMITIVE_KERNEL_SECTOR_CLASSIFICATION_ZH.md)、[子集第二份密度](PRIMITIVE_KERNEL_SECTOR_DENSITY_ZH.md)、[外侧第一层判据](PRIMITIVE_OUTER_FIRST_LAYER_ZH.md)。各稿有对应独立审定；第一份完整密度及全范数净量仍开放。

2026-09-30。独立续稿，依已审 KERNEL_SECTOR_CARTIER 与 KERNEL_SECTOR_CLASSIFICATION；本稿亦已通过独立审读，见 [PRIMITIVE_KERNEL_SECTOR_DENSITY_REVIEW_ZH.md](PRIMITIVE_KERNEL_SECTOR_DENSITY_REVIEW_ZH.md)。仅求 kernel 子集的第二份分母，不声称完整最小理想或第一份分母密度。

## 1. 同一 raw 数的 prime 子集

固定整数 q≠0，K 为原域，r=[K:Q]，d=R+1。仍取原 actual-degree 族 a_n(q)。对 p∤2T、p²>2m_n+2，若 𝒟(pP_n modp)=0，将 p 放入 kernel 子集。定义

𝔡_{n,ker}^{[2]}=∏_{p在kernel子集} ∏_{𝔭|p, v_𝔭(a_n(q))=−2} 𝔭。

每个实际双层素理想只计额外的第二份一次，不把其第一份也放进来。

令实际小阶 deg Q_a=2m_a，约定 m_0=0、P_0=0。对于 a≥0 和整数 H≥m_a，定义同一个低权重辅助数

B_{a,H}(q)=−Σ_{a₀}q_{a₀}ν_{a₀}A[H,P_a] (X_{a₀})。

它是原 F_a 的径向提升 (x²+y²)^{H−m_a} 所产生的 period1 代数项，属于固定 K，且可用纯代数矩精确求出。

## 2. 完整可数 step 函数

对 x>0，置 a=floor x、y=x−a、H=floor(dx)，定义

χ_ker(x)=1_{y<1/2}·1_{H≥m_a}·1_{B_{a,H}(q)≠0}。

a=0,H=0 时 B=0。于是有

**lim_{n→∞} log N𝔡_{n,ker}^{[2]}/n
 = r∫₀^∞χ_ker(x) dx/x²。** (DensityKer)

这是实际素理想第二copy在明确子集上的等式。

证明固定截断 x≤B。有限个 a,H 给有限个小多项式最高系数与 B_{a,H}，一次排除全部固定分母、非零范数坏素数。kernel classification 使 δ1全排除，δ0的条件恰H≥m_a；完整 Cartier 降度使 B≠0时所有𝔭|p同时双层，B=0时全部不双层。因而 splitting type 对这个子集消失。

原 m_n=dn+s_n/2，已审 s_n 最终稳定且有界。其 H_n=floor(m_n/p) 与 floor(dx) 的差只发生在有限个 floor 端点附近、每处宽度 O(1) 的素数窗口，贡献 O(log n)。对其余有限 step 区间直接用 PNT 即得截断积分。

尾部每个 p 最多贡献 r log p，所以 PNT θ(y)=y+o(y) 给

limsup_n n^{-1}·tail_{x>B}≤r/B。

令 B→∞得 DensityKer。小素数 p²≤2m_n+2 被定义排除，它们在原已审双 Lcm 格的总成本是 o(n)；有限坏 p|2T 也只有 O(log n)，不改变这里极限。

## 3. 原 relation 条件下尾部的真实非零

以下使用已审 NONVANISHING_FROM_TOP 对 M≠4 的导子核分类。只在原指定实嵌入假设 ξ_q=0，不共轭这个 period 关系。

该分类给某个固定 1≤h≤floor(R/2)，使可见代数数

B_h(q)=Σq_{a₀}ν_{a₀}S_h(X_{a₀})≠0。

对每个充分大 a，以及 kernel 所允许的 H，有 H=da+O_M(1)。P_a 对 p>2a、p∤2T 整。因 d>2h，素数窗口

max{2a,H/(h+1)}<p≤H/h

有正比例长度；PNT保证每个充分大 a 都有其中素数，且可同时避开固定范数坏素数和 p²≤2H+2。低权重的 period 为1、primitive正是P_a，故同一完整 Top 给其方向辅助数实际 v=-2，尤其 B_{a,H}(q)≠0。

这里允许的 H−da 仅有有限多个整数，所以“充分大 a”可以统一。这是在原 relation 假设下的真正非零证明，不是有限域和的泛型断言。

## 4. 稳定 degree 后的显式尾和

设 s_a 最终稳定为偶数 s。于是 m_a=da+s/2。对所有充分大 a，上一节使 χ_ker 在第 a 个单位区间正好为

1_{s/(2d)≤x−a<1/2}。

因此若 A₀ 足够大，密度尾精确等于

**r Σ_{a≥A₀} [1/(a+s/(2d))−1/(a+1/2)]。** (Tail)

若 s=0，取 A₀≥1，避免无意义的 a=0 端点；有限前缀仍按第2节原定义处理。此级数收敛，其余有限前缀由有限固定代数测试决定。

第3–4节的尾部非零使用 relation 条件及 M≠4。无此条件时第2节的 exact 积分仍成立，但不能把其无限代数测试自动替成1。

## 5. 未覆盖项

非kernel大素数、kernel中双层消去后是否仍有单层，以及同一原辅助数第一份分母的总密度，均不在 DensityKer 中。不能把本极限直接加到一个未证明的“处处第一层”预算，也不能用 H_L^{2n} 族的旧密度补其空白。本文只给与新 signed 实率属于同一 W^nS_n 原对象的一段真实有限处数据。
