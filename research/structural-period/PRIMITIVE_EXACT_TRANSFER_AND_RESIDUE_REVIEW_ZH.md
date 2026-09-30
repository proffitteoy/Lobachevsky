# 原 moment 传递矩阵与 circle residue 独立审稿

同一原 moment/Ore 接口：[Dixon–Anderson](PRIMITIVE_DIXON_ANDERSON_ZH.md)、[精确可分离性](PRIMITIVE_ORE_SEPARABILITY_ZH.md)、[传递与residue](PRIMITIVE_EXACT_TRANSFER_AND_RESIDUE_ZH.md)、[显示证书边界](PRIMITIVE_FILTER_BUDGET_BOUND_ZH.md)、[通用目标模块](PRIMITIVE_UNIVERSAL_TARGET_MODULE_ZH.md)。目标系数存活与过滤误差最终非零须分别核准。

2026-09-30。审读 PRIMITIVE_EXACT_TRANSFER_AND_RESIDUE_ZH.md。全文 §§1–5 通过。

## 1. 精确传递

对 w_n=A^{n−1/2}f^{2n}，乘积微分恰给所列𝒯_n。端点的 A^{n+1/2} 与内点 f^{2n+1} 都足以消去边界，包括 n=0。

最高系数为 −k−(R+1)(2n+1)，对 n≥0 永不为0。逐最高项消去因此给模 im𝒯_n 的唯一线性余式；源稿明确没有将它误称多项式理想。列指标位置核准，M_{n+1}=M_n A_n，因此 S 的系数列应左乘 A_n^{-1}。S_0=1 来自原右端区间长度条件。

## 2. 极限与重峰

𝒯_n/n→−2g·，有限次降度的每个除法分母对 n 一次，极限正是模首一 g/d 的多项式余式。因此 A∞ 是乘 W 的矩阵。峰点均互异，Vandermonde 给完整左特征基；即使峰高重合也没有 Jordan 块问题。det A_n=r(n) 及 det A∞=峰高乘积与已审精确 determinant 相容。

## 3. circle residue 与原域

在ρ=1/r处，分子ρ^{s+1}r^s除以分母导数−2r严格为−1/(2r²)，没有剩余s。dφ/dv=sinθ/r²给−1/(2sinθ)。X随φ反向而积分限同时反向，最终使用正 dX/√A，不添符号。

i≠k时新行与第k行变量同在I_k，交换两变量使Vandermonde变号而其它因子不变，故整个residue积分精确为0；i=k时逐系数确是D_n。源稿仅写residue，未误添或漏称实际绕圈所需的2πi。

原pole通常在物理实域外，此处只是解析residue映射；源稿没有借此擅自移动原积分轮廓。单位圆与generating denominator不碰撞的共同z邻域存在，先在那里逐项积分合法。

## 4. 所有非衰减候选的定位及边界

弦lobe峰位于内部，r<1，所以G=r^{2d}W<M_k严格成立。故对角i=k只能给λ<1，λ≥1的候选均offdiagonal且其circle residue为0。

该零residue不排除kernel中的τ同构子商，也不授权按lobe直接改算术辅助数。原文保留了最小模块检验、新period/边界账目及复奇性等限制。数学无需修订，可更新审定状态后冻结。

## 最终读回

已读回终源 SHA256 `2d39f16dd26bec0648b08d9a81409b9a2d9f01e8186b6691c4d7a23fbf13b3b7`。审定状态更新与所建议的显式归一化（适用时）均已落实，未改变主数学。正文与本审稿冻结。
