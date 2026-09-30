# cocycle 有理下降：独立审稿

相关：[有理cocycle下降](EISENSTEIN_RATIONAL_COCYCLE_DESCENT_ZH.md)、[mixed rank2](EISENSTEIN_MIXED_NEUTRAL_RANK_ZH.md)、[mixed曲面](EISENSTEIN_MIXED_STABILIZER_SURFACE_ZH.md)、[原blind族Euclidean算法](EISENSTEIN_EUCLIDEAN_BLIND_REDUCTION_ZH.md)、[保留γ的zero-cusp修复](EISENSTEIN_ZERO_CUSP_NEUTRAL_REPAIR_ZH.md)。各稿有对应独立审定。

2026-09-30。全文通过。[EISENSTEIN_RATIONAL_COCYCLE_DESCENT_ZH.md](EISENSTEIN_RATIONAL_COCYCLE_DESCENT_ZH.md) 源 SHA256：`0f430bd48c0517c0401d6e9da4da93334c22251ed121212d04f73f385dcc43b4`。

## 1. 全 Galois 重标确实加强到 Q

当原方向为有理数时，\(\alpha(r)\) 是 \(\zeta_C^r\) 的固定有理 Laurent 多项式。全部三角因子都可写成该根单位的有理函数，特别 \(i\cot(\pi r/C)=-(\zeta_C^r+1)/(\zeta_C^r-1)\)，无需额外固定 i。

任意 \(h\in(\mathbf Z/C\mathbf Z)^\times\) 同时将每个因子变为下标 \(hr\) 的因子。两个略去的 residue 类 0、C/2 被保持，故有限和完整置换不变。这证明 \(R,S\in\mathbf Q\)。不能只要求 \(\alpha(r)\) 单独固定；稿中明确允许其变为 \(\alpha(hr)\)，正是加强成立的关键。

此处没有对未知 \(\eta_c\) 或 period 关系作 Galois 操作。有理的是去掉明确 coboundary 后的 cocycle 系数，不是原 dilogarithm 数值。

## 2. DFT 规范和 Bernoulli 常数

采用 \(f_r=\sum_k\widehat f_k e(kr/C)\)，以及作者指定的两个奇异点补值，有
\[
 \widehat T_a(k)=(-1)^k\overline B_1(dk/C),\qquad
 \widehat B(k)=2C B_2(k/C)-\frac1{3C}.
\]
第一式在 \(a\) 下重标为 \(dk\)，且 d 为奇数，故 \((-1)^{dk}=(-1)^k\)。整数点的 sawtooth 必须取零；普通 \(B_1(0)=-1/2\) 不能代替。第二式的常数包含 \(B(0)=0\) 的指定补值。

将 \(\alpha\) 的两个 Fourier 质量 \(\pm Cj/M\) 代入，求和带来 C，\(\widehat B\) 的 Bernoulli 项带来 \(2C\)，恰与 R 前面的 \(2C^2\) 抵消。\(B_2\) 为偶的周期函数，得到的差确为
\(B_2(k/C+j/M)-B_2(k/C-j/M)\)，符号与文中 (2.1) 一致；常数项消去。

因此核判据成为两条精确有理等式 \(R_C(a)=R_C(d)=0\)。结合已审的整数 slash 作用和有限生成性，固定格严格加强为 \(\Delta^{-1}\mathbf Z^2\)。不同 C 的未求和表观分母不能代替最终 cocycle 分母。

## 3. 群论范围

有理非零行向量确有非平凡整数 unipotent 稳定子。但为了让共轭 word 的 cocycle 为零，所用元素本身还须位于 cocycle 核；有理斜率不提供该条件。已知零 Kummer character 元素的共轭仍为零 character，所以该下降不自动产生 escape。

最终裁决：有理下降、纯 Bernoulli 算法与固定整数格全部成立；群核与 Kummer character 的比较仍是未完成问题。
