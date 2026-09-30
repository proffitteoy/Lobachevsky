# 下一入口：有限 Mahler 差分系统的全分母障碍

日期 2026-09-30。此文在 E-函数与 rapid-decay 入口审查之后，实际检验另一个机制：能否将圆分 Li₂ 分布公式关入有限差分系统，利用 Mahler 特殊值提升定理排除端点关系。

结论不是 Milnor 猜想的证明：**包含原反对称径向族的有限维 z↦z^k 系统本身不存在**。下面给出对每个 N、q、k 的自含证明，不依赖原猜想。

## 1. 固定对象

沿用 E_OPERATOR_SCOPE_ZH.md 的

F_q(z)=Σ_{a∈I_N}q_a(Li₂(ζ^az)−Li₂(ζ^{-a}z))，0≠q∈Z^{I_N}。

q≠0 保证 F_q 的某个分支点 α^{-1} 为本原 N 次单位根。所有非零有限分支点都在本原 N 次单位根中。这里“分支点”指函数的实际局部对数分歧，不把 ODE 的 apparent singularity 混入。

记 k≥2 为任意整数，σf(z)=f(z^k)。本文讨论的是 Mahler 方法，不是 Mahler measure。

## 2. 强于非 Mahler 性的自含定理

**定理。** 对每个 N≥3、q≠0、k≥2，

\[
 \{1,F_q(z),F_q(z^k),F_q(z^{k^2}),\ldots\}
\]

在 C(z) 上线性无关。

**证明。** 反设有有限关系

\[
 b(z)+\sum_{j=0}^d a_j(z)F_q(z^{k^j})=0,
 \quad b,a_j\in\mathbb C(z),\quad a_d\ne0. \tag{1}
\]

选择 d_α≠0，α=ζ^a 为支持中的本原 N 次根。存在本原 Nk^d 次根 w，使 w^{k^d}=α^{-1}：写 w=exp(2πib/(Nk^d))，要求 b≡−a modN，同时对所有整除 k 而不整除 N 的素数 p 选 b≠0 modp；CRT 保证可以完成。对整除 N 的素数，b 与 N 互素已保证不被它们整除。

当 j<d 时，w^{k^j} 的阶恰为 Nk^{d-j}>N，故不等于 F_q 的任何非零有限分支点。因此 F_q(z^{k^j}) 在 w 的小邻域内可选为解析分支，其乘有理函数至多亚纯。

最高项的 α 分量则满足 αw^{k^d}=1。设 x=z−w，u=1−αz^{k^d}=c x+O(x²)，c≠0。由直接积分公式

\[
 \operatorname{Li}_2(1-u)=\pi^2/6+u\log u-u+O(u^2\log u)
\]

可见 F_q(z^{k^d}) 的局部形状为

\[
 A(x)+B(x)\log x,
 \qquad B(x)=d_\alpha c x+O(x^2),\quad B\not\equiv0,
\]

A、B 在此邻域解析。其他 β≠α 分量在 w 解析。a_d 的零或极点只能把非零 B 乘一个非零亚纯函数，不能消灭 log 分支。

于是 (1) 左端绕 w 一周的变化为 2πi a_d(z)B(z−w)≠0；其他项和 b 都无局部 monodromy，矛盾。d=0 时同样成立，低阶项为空。证毕。

## 3. 有限向量系统也不能绕开

如果有有限维 C(z)-向量空间 V，包含 F_q，且 σ(V)⊂V，则所有 σ^jF_q 都在 V 内，必有有限 C(z) 线性关系，违反定理。因此不能通过添加有限多个辅助函数，把 F_q 填入对 z↦z^k 封闭的有限维线性系统。允许加入常数、有理函数也无济于事。

这包括常见的可逆 Mahler 向量系统。定理不讨论非线性系统、无限维系统，或不再包含 F_q 的全新特殊值编码。

## 4. 原分布式为何不冲突

基本公式为

\[
 \sum_{j=0}^{k-1}\operatorname{Li}_2(\omega_k^jz)
 =\frac1k\operatorname{Li}_2(z^k).
\]

这同时引入新的根单位扭曲。重复使用后，必遇到越来越高阶的单位根；第2节准确说明这种新分支点不能被有理函数系数在有限层取消。因而不能将这条分布恒等式误读为固定有限圆分维度中的 Mahler 方程。

假定 F_q(1)=0 不改变 F_q 在任意本原根处分支的局部系数 d_α；它不能使上述有限闭包突然出现。这里所需缺失条件不是一个尚待估计的高度预算，而是所提有限线性系统的实际不存在。

## 5. 一手文献与独立核对

Jason P. Bell, Michael Coons, Eric Rowland, *The Rational–Transcendental Dichotomy of Mahler Functions*, Journal of Integer Sequences 16 (2013), Article 13.2.10。期刊记录：2012-07-03 收稿，2012-10-02 修订，2013-03-02 发表。arXiv:1210.2070 首次提交2012-10-07。

- 官方期刊页：https://cs.uwaterloo.ca/journals/JIS/VOL16/Bell/bell2.html
- 作者 PDF：https://ericrowland.github.io/papers/The_rational--transcendental_dichotomy_of_Mahler_functions.pdf
- 本地原文：sources/bell-coons-rowland-mahler.pdf

本轮审读定义(2)、Theorem1、Lemma5 与其奇点传播证明。该文重证 Bézivin 定理：D-finite 的 k-Mahler 函数必为有理函数。F_q 是 D-finite 且非有理，故该定理也独立排除其 k-Mahler 性。第2节给出的更强迭代函数独立性直接用本题的本原分支点结构证明，不将文献的旧结果登记为新定理。

本补充没有从数值关系推出矛盾；它终止了一个不具备输入对象的差分提升接法。
