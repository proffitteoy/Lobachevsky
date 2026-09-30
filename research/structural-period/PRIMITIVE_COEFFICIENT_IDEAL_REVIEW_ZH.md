# 本原 P_n 全部好素数幂的系数理想：独立审定

同一原始本原族：[完整大素数算法](PRIMITIVE_LARGE_PRIME_PROFILE_ZH.md)、[系数理想](PRIMITIVE_COEFFICIENT_IDEAL_ZH.md)、[kernel降度](PRIMITIVE_KERNEL_SECTOR_CARTIER_ZH.md)、[分类](PRIMITIVE_KERNEL_SECTOR_CLASSIFICATION_ZH.md)、[子集第二份密度](PRIMITIVE_KERNEL_SECTOR_DENSITY_ZH.md)、[外侧第一层判据](PRIMITIVE_OUTER_FIRST_LAYER_ZH.md)。各稿有对应独立审定；第一份完整密度及全范数净量仍开放。

2026-09-30。全文 §§1–4 通过。结论只针对同一 P_n 的有理系数公共分母，不针对完整 raw A_n(q) 的最小理想。

在 X=2+w 处写 P_n=Σc_jw^j。Q_n=1+XP_n−(4−X²)P_n' 的前 n 阶消失，常数项给2c₀=−1；w^j 的系数给 (4j+2)c_j+jc_{j−1}=0。因此 c_j=(-1)^{j+1}(j!)²/[2(2j+1)!]，与正文规范一致。

给 p∤2T，e=floor(log_p(2n))≥1 时 p 为奇数，p^e≤2n 实际意味着 p^e≤2n−1，所以 j=(p^e−1)/2 确属0≤j<n。j 的前 e 位全为(p−1)/2，j+j 没有进位；也可直接用 Legendre 公式逐位相减，得到 v_p binom(2j,j)=0。因此 c_j 的赋值恰−e。

整数平移 X↦X+2 及其逆都是有限整三角变换，所以全部 Taylor 系数与全部标准系数生成相同的 Z_(p) 分式理想。一个 c_j 的赋值−e 给真实系数分母下界，已审 2T L_(2n) P_n∈Z[X] 给相同上界。e=0 则由上界直接闭合。

证明没有用 p²>2n，覆盖所有 p 的高次幂；p|2T 的有限坏素数按旧上界保留。完整弦积分、径向项与方向合成仍可能消掉这些系数分母，不能据本系数理想额外增加 raw 分母预算。

数学审读版本 SHA256：6cd96f294b1dbab5ec4559cbf6922a07dc5201a9ffd079ed0d8d32d6c460674f。

最终读回：正文仅更新审定状态、链接及依赖审定说明，数学未改。最终正文 SHA256：27a4624f9a2a5d11366e206fddcd8388389cb4da0675ce5d4c81c6c2597023ca。全文通过并冻结。
