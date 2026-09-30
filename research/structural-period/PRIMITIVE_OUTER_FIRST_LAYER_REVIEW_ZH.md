# 同一 primitive 外侧第一层有限域和：独立审定

同一原始本原族：[完整大素数算法](PRIMITIVE_LARGE_PRIME_PROFILE_ZH.md)、[系数理想](PRIMITIVE_COEFFICIENT_IDEAL_ZH.md)、[kernel降度](PRIMITIVE_KERNEL_SECTOR_CARTIER_ZH.md)、[分类](PRIMITIVE_KERNEL_SECTOR_CLASSIFICATION_ZH.md)、[子集第二份密度](PRIMITIVE_KERNEL_SECTOR_DENSITY_ZH.md)、[外侧第一层判据](PRIMITIVE_OUTER_FIRST_LAYER_ZH.md)。各稿有对应独立审定；第一份完整密度及全范数净量仍开放。

2026-09-30。全文 §§1–3 数学通过。对象为同一实际 degree 的 P_n、Q_n 和完整 raw A，没有归一化除以其它共同 period 系数。

## 1. 径向分解与局部整性

在标准单纯形中令 u=ρ(1−v)、w=ρv，0≤ρ,v≤1。Jacobian 为ρ，且 u²+Xuw+w²=ρ²[1−(2−X)v(1−v)]，故

μ_j(X)=∫₀¹ρ^{2j+1}dρ∫₀¹T(v)^j dv=(2j+2)^{-1}∫₀¹T(v)^j dv。

这直接核准正文的径向系数，不需要额外角度或 sinθ 因子。完整 Raw 中径向项为负，因而 R=ℬ_m(P_n)−ΣT^j/(2j+2) 的符号正确。

m<p 且 m≥2n，已审 2T L_(2n) 系数格使 P_n 在 p∤2T 处整。整线性弦算子不增加分母。对 j<m，2j+2 是小于2p的正偶数，唯一可能的正 p 倍数 p 为奇数，故其不是 p 倍数。R 的全部系数局部整。

## 2. 完整次数与有限域求和

弦项次数≤2m−1，径向项次数≤2m−2；由于 m≤p−1，deg R≤2p−3。对 monomial v^d，积分分母 d+1≤2p−2，唯一可含 p 的值是 p。因此逐项乘 p 并约化，只有 d=p−1 保留，系数没有额外单位因子。

在任意含 F_p 的剩余域，Σ_{v∈F_p}v^d 对 d=0 为p=0；对正 d，只有 (p−1)|d 时才为−1。当前范围内只有 d=p−1，所以 [v^{p−1}]R=−Σ_{v∈F_p}R(v)。系数在较大剩余域不妨碍该恒等式；求和仍在素域，未使用错误的全剩余域求和。

这证明 Outer1，包括负号与唯一 residue 的次数条件。若 p>2m，同一推导直接给所有积分分母为单位，因此原 A 局部整；此时并非仅凭一个零模 p 值推断整性。

## 3. 完整方向与范围

整数方向 q 及 ν_a 均不引入好素数处分母，先构造 R_{n,q}=−Σq_aν_aR_{n,a} 后，上述公式精确给 p a_n(q) mod𝔭。原共同格或直接积分都保证 v_𝔭(a_n(q))≥−1；又 p∤2T 时不分歧、v_𝔭(p)=1，所以 Λ 非零与赋值−1等价，Λ为零与赋值≥0等价。

不能把逐坐标非零代替方向非零。随 n 变化的完整多项式有限域和也不自动等于固定代数数的 Frobenius。正文所列带剩余次数 f_𝔭 的加权计数正是后续密度需要控制的量；其非零分布、极限、Fermat quotient 或特殊值识别都没有在本稿中证明。本窗口只需模 p，无需额外 Wilson 或模 p² lift。

数学审读版本 SHA256：6b3588789e6b83e595419dee96b05e41db59ffaec198ba1a9e28ad0e6b06611f。

最终读回：正文仅更新通过状态与审稿链接，数学未改。最终正文 SHA256：f5a0c19186db2090e44137b000e793c76c479f4aa834ceb36de5f29dad3e0245。全文审定通过并冻结。
