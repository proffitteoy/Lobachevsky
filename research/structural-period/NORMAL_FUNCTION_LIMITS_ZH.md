# 单个圆分纤维的分裂不能直接套用 normal-function / Ax–Schanuel 刚性

日期：2026-09-30。目标是核查是否已有全阶结构定理把 ξ_q=0 变成有限处新约束。**本轮得到明确的适用性障碍，没有得到主猜想的证明。** 下面两条引理为直接推导，文献定理仅按实际假设使用。

## 1. 原始符号只在根单位纤维上成为 primitive

固定有限的不同正整数集合 A 和非零有理系数 q_a。将根 ζ 替换为变量 z，考虑

\[
\mathcal B_q(z)=\sum_{a\in A}q_a[z^a].
\]

其权重二余括号（Bloch 边界）为

\[
\partial\mathcal B_q(z)=\sum_a q_a z^a\wedge(1-z^a)
=z\wedge\prod_a(1-z^a)^{a q_a}.\tag{1}
\]

有理指数可先清分母，等式位于 ∧²(Q(z)×⊗Q)。

**引理 1。** 若 q≠0，则式 (1) 在函数域上非零。

**证明。** 取 q_a≠0 的最大指标 a_*. 多项式 Φ_{a_*}(z) 在 ∏(1−z^a)^{a q_a} 的除子中具有非零系数 a_*q_{a_*}：较小 a 的 1−z^a 不含 Φ_{a_*}。而 z 的除子支撑于 0、∞，与该除子线性独立。将两个乘法群元素映到有理除子群后，其楔积已经非零，原楔积当然非零。证毕。

这包括本题 A=I_M 的每个固定非零方向。可是当 z 特化为根单位时，z 在 F×⊗Q 中为零，于是 (1) 消失。因此根单位处产生的权重二扩张，是**在离散特殊纤维上**出现的 primitive 部分；不能未经构造便把它当成整个开曲线上一个 Q(0)/Q(2) 的 rank-2 变分。

## 2. 更直接的横截性检验

**引理 2。** 在连通复流形上，若一个有理 VMHS 只有两个一维 Tate 分次 Q(0)、Q(2)，则它的扩张 period 在局部平坦坐标中是常数。

**证明。** 在单连通小开集取平坦基 e₀,e₂。其 Hodge 过滤必可写为

\[
F^0=\mathbb C(e_0+\tau(z)e_2),\qquad F^{-1}=F^0,
\]

因为 Q(2) 的 Hodge 型为 (−2,−2)。Griffiths 横截性要求

\[
\nabla F^0\subset F^{-1}\otimes\Omega^1.
\]

但 ∇(e₀+τe₂)=dτ·e₂，且 e₂ 不在 F⁰ 中。因此 dτ=0。证毕。

所以非恒定 Li₂(z) 本身不能构成这样的 horizontal rank-2 变分。真正二重对数变分必须保留中间 Q(1)，其微分 dLi₂(z)=−log(1−z)dz/z 正体现这一点。根单位纤维上的有理分裂不允许在周围开集任意删除中间层。

此处不能简单说“normal functions 只允许权重 −1”：Brosnan–Pearlstein–Schnell 的高阶及广义版本确实覆盖负权，包括 −4 及混合负权。实际失败的是所需非恒定 rank-2 family 没有建立，且上述横截性禁止这种最直接拼接。

## 3. 零点代数性并不排除单个根单位点

[BPS] Theorem 1/Corollary 2 控制 admissible VMHS 的 Hodge-class locus 的各个分量；Theorem 3、Corollary 4 及 Proposition 6 给高阶/广义 normal function 零点的解析闭包与代数性。它们并不说零点集为空，也不说包含一个代数点便包含正维分量。

即使另行构造了适用的完整变分，本题给的是固定 ζ_M 处的一个 Hodge 分裂。一个孤立点就是合法的零维代数分量。要从零点定理得到矛盾，必须再证明该具体零点不可能孤立，或者完整零点子簇的分类排除了它；现有输入没有提供这一步。

另外不能把积分零点与有理分裂混为一谈。最简单的检查是 G_m 上的 logarithm extension：

\[
\nu(z)=[\log z]\in\mathbb C/(2\pi i)\mathbb Z.
\]

积分零点只有 z=1；有理分裂条件 [logz]=0 于 C/(2πi)Q 却包括全部根单位。后者是无限集合，在 G_m 中不是一个闭代数子簇。故涉及有理系数时必须固定清分母或逐个 Hodge-class 分量应用定理，不能把可变分母的所有零点并成一个代数集。

本题固定 M 后可以清掉 Bernoulli 有理系数的分母；这只把一个指定点变成积分零点，仍没有排除该点。

## 4. 混合 period-map Ax–Schanuel 在单个纤维上的精确结论

[Gao–Klingler] Theorem 1.1 对 period-map 图上的不可约复解析集合 Z 给出

\[
\dim Z^{\rm Zar}-\dim Z\ge\dim p_{\mathcal M}(Z)^{\rm ws}.
\tag{2}
\]

这里 Zariski 闭包在复代数环境中取；右侧由 p_S(Z) 的 Zariski 闭包上的连通代数 monodromy 群轨道描述。

若 Z 仅是指定根单位纤维上的那个 period 点，则 p_S(Z) 是一个点，其连通 monodromy 群平凡；Z 及 Z^Zar 都是零维。式 (2) 变成 0≥0。

因此不能把“底点代数且某个 period 为有理 Tate 倍数”直接当成违反该功能性超越不等式。算术特殊值问题和复解析族的维数不等式是不同量词。只有证明某个正维解析集合满足额外代数关系，才能借助这里的 monodromy/weakly-special 机制；一个点的等式没有自动延拓成邻域恒等式。

## 5. 当前精确停点

已核查得到的结果是：

- 指定 ξ_q=0 确实给一个特殊纤维的有理权重二 Hodge 分裂
- 最直接的函数域符号不 primitive，不能直接延拓为同类型非恒定 rank-2 normal function
- 即使用完整多层变分，已有零点代数性允许孤立零点，混合 Ax–Schanuel 在单点上无额外约束

尚缺的并非误差精度，而是一个将该特殊纤维分裂限制为“绝对/算术兼容分裂”的独立定理，或足够明确的特殊零点分类。本文没有找到可直接适用于所有圆分根与所有有理 q 的这类定理。

## 来源与实际阅读范围

[BPS] P. Brosnan, G. Pearlstein, C. Schnell, *The locus of Hodge classes in an admissible variation of mixed Hodge structure*，arXiv:1002.4422 于 2010-02-23 首次提交；正式发表于 C. R. Math. 348 (2010), 657–660，在线发表 2010-04-29。作者四页稿的 Theorem 1/Corollary 2 位于第1页，高阶零点在第1–2页，Proposition 6 在第3页；正式刊本另以固定极化范数索引表述 Hodge-class locus。本轮实际读取作者稿全文，特别 Theorem 1、Corollary 2、Theorem 3、Corollary 4、Proposition 6。上述引理 1–2 不是该文所述的新结论，而是本题适用性核查。
https://math.umd.edu/~pbrosnan/Papers/bps.pdf
https://comptes-rendus.academie-sciences.fr/mathematique/articles/10.1016/j.crma.2010.04.002/

[GK] Z. Gao, B. Klingler, *The Ax–Schanuel conjecture for variations of mixed Hodge structures*。arXiv:2101.10938，2021-01-26 首次提交；正式发表 Math. Ann. 388 (2024), 3847–3895，在线发表 2023-04-17。本轮实际读取作者 PDF 第1–2页的 Introduction/Theorem 1.1 及其 monodromy 描述，没有复审完整证明。
https://ziyangjeremygao.github.io/articles/ASVMHS.pdf
https://doi.org/10.1007/s00208-023-02614-w
