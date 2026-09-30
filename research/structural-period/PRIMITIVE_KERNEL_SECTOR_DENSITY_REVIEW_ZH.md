# 同一 primitive 族 kernel 子集第二份分母密度：独立审定

同一原始本原族：[完整大素数算法](PRIMITIVE_LARGE_PRIME_PROFILE_ZH.md)、[系数理想](PRIMITIVE_COEFFICIENT_IDEAL_ZH.md)、[kernel降度](PRIMITIVE_KERNEL_SECTOR_CARTIER_ZH.md)、[分类](PRIMITIVE_KERNEL_SECTOR_CLASSIFICATION_ZH.md)、[子集第二份密度](PRIMITIVE_KERNEL_SECTOR_DENSITY_ZH.md)、[外侧第一层判据](PRIMITIVE_OUTER_FIRST_LAYER_ZH.md)。各稿有对应独立审定；第一份完整密度及全范数净量仍开放。

2026-09-30。全文 §§1–5 通过，使用已独立核准的 KERNEL_SECTOR_CARTIER、KERNEL_SECTOR_CLASSIFICATION，以及此前已审同对象 conditional nonvanishing。只计明确 kernel 子集内的第二份素理想，不是完整分母密度。

## 1. 固定截断上的精确真实分母

固定 x=n/p≤B 后，a、H 只有有限多个取值。小余式最高系数、分母及非零完整方向 B_{a,H}(q) 的范数只给有限坏素数，当前 p≥n/B 趋于无穷，所以最终全部避开。

classification 将 δ=1 排除，δ=0 的条件为 H≥m_a；Cartier 的完整方向式为 ν_pσ_p(B_{a,H}(q))。ν_p 为当前好素数处单位，故固定 B 非零时，在所有 𝔭|p 上同时赋值−2；B=0 时全部双层消失。此处不需要假设分裂类型。每个被选中的 p 对 log norm 的贡献恰 Σ_{𝔭|p} f_𝔭 log p=r log p。

实际 δ 条件的半整数边界与 y<1/2 相差 O(1/p)；H_n=floor(m_n/p) 与 floor(dn/p) 也只在每个固定 floor 边界产生 O(1) 宽的 p 窗口。固定截断内只有有限个边界，贡献 O(log n)。随后逐个固定有理区间使用 PNT，得到 r∫χ_ker(x)dx/x² 的截断式。

a=0、H=0 时 B=0，所以 χ 在0附近恒零，不存在积分0端点发散。

## 2. 尾部与小素数

p<n/B 的全部可能尾贡献上界为 rθ(n/B)。因此先令 n→∞，PNT 给 limsup tail/n≤r/B，再令 B→∞。这一顺序也使固定截断外无须统一排除无限族的坏素数。

定义已排除 p²≤2m_n+2。若与旧共同格成本比较，Σ_{p≤C√n} O(log n)=O(√n log n)=o(n) 即足够；有限 p|2T 也仅 O(log n)。证明不把这些项宣称为单位，也未把它们计入已定义 kernel 密度。

所以 DensityKer 的真实极限成立，不仅是 limsup 或一个显示分母上界。

## 3. relation 条件下无限尾的非零

对 M≠4，在指定实嵌入假定 ξ_q=0，既有导子核分类及例外字符的正 period 排除给固定可见 h≤floor(R/2)，使 B_h(q)≠0。该步骤只共轭已知代数数，不共轭未知 period 关系。

kernel 允许的 H=da+O_M(1)。因为 d=R+1>2h，可在

max(2,d/(h+1))<c₁<c₂<d/h

内固定选取常数，使对全部充分大 a 以及全部允许的有限种 H−da，区间 (c₁a,c₂a) 都满足 p>2a、floor(H/p)=h、p²>2H+2。PNT 给每个充分大 a 都有这样的素数，并避开固定 B_h 范数坏素数。

低权重的 period 系数仍为1，angular primitive 仍是原 P_a；径向提升没有引入额外的系数分母。已审 Top 因此直接给 B_{a,H}(q) 在某素理想处赋值−2，故它真实非零。不能将此论证写成无 relation 的普遍非零，正文保留了条件。

## 4. 稳定次数与显式尾

若实际 deg S_a 最终为偶数 s，则 m_a=da+s/2，且0≤s≤R=d−1。δ=0 单位区间内 H≥m_a 精确等价于 y≥s/(2d)，而 y<1/2；区间非空。第3节非零使其指示函数没有其它零，积分即

Σ_{a≥A₀}[1/(a+s/(2d))−1/(a+1/2)]。

s=0 时取 A₀≥1 处理0端点正确。级数按 O(a^{-2}) 收敛，有限前缀保留有限固定代数测试。此尾公式仅在 relation 条件及 M≠4 的范围内成立；无该条件时仍有第2节的 exact 可数测试积分，但不能把未知测试直接替成1。

## 5. 结果边界

本密度与 primitive W^nS_n 的 signed 实率确属同一对象，修补了一段真实有限处数据。但未覆盖 nonkernel 大素数、首层消去后的单层、全部第一份分母或完整范数净量。不能把它加到未经证明的“处处第一层”上，也不能用另一 H_L^{2n} 族填空。

数学审读版本 SHA256：b35f5ae1f166db8fd37fdbca62a42aba0d984ffd924fddbfde24992f988b2d83。

最终读回：正文仅更新审定状态、链接及依赖审定说明，数学未改。最终正文 SHA256：2ab1495438c14f2f653c82a46c890392cbc0c3fa970f8c269b267b9be29377b9。全文通过并冻结。
