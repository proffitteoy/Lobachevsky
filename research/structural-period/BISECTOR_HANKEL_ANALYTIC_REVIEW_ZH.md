# bisector Hankel analytic 桥独立审读

2026-10-01。初审源 BISECTOR_HANKEL_ANALYTIC_ZH.md 为 2ffc3ea56f59980aee8e0861fad80734d3a3a524aa8d77ccfecbaf440fe55eca；§7 漏写 N² 因子的修订源为 1c0f6c9fdcbb0d348d64d17d05f738786bb66a575967e03091b1f34ae34aa511。后续编辑源 a2f9c60431b43c17084872764eaf2daca3f315bc0a67a4ba35ea006f41bfcfec 已同步已审基本族、n=0 自然延拓及负一次幂标题；状态终源 d4f2d0d5d7e35425db363b106ac1e434aadf331474c484bc5fee3e798df90b0b 已读回核准。主链通过。

## 1. 实际 Cramer 与紧支撑分布

独立核验 Cramer 两项的符号、原 circle 与 triangle measure、固定幅度及相位缩放。两个端点奇性可积；角顶点附近的二变量 1/(s+t) 也可积，故所得 signed measure 总变差有限。source 没有把第一项无证当正。

inverse Dixon 的统一乘子独立化简为 (2n+1)² 乘两个正 Beta 分布的 Mellin moments。其 Euler test operator 为 4x²∂²+8x∂+1，给真正 order≤2 的紧支撑分布；所有端点 delta/导数均包含在分布等式中。support 缩放至 [0,λ_U] 正确。

## 2. 非零 leading Hankel 的依据

最大点处两个 Cramer 振幅均正，三变量 Laplace 贡献 n^(-2)，inverse Dixon 乘子贡献 n，故实际 J_n 的首项为非零 Cλ^n/n。全M distinct-rate 已在基本族独审，任意非零原有理方向同样有唯一最大率首项。

有限 exponential-polynomial 序列不能有该负一次幂首项，因此生成函数非有理。直接核读 Bakan–Berg arXiv:1605.01196v2 的 Kronecker 陈述：只得到无穷多个 leading Hankel 非零，不自动得到所有 N 非零或正定。本文使用范围正确。

## 3. distribution Andréief、原子与所有嵌入

多项式 Andréief 可直接用于分布 tensor。每变量最多二阶导数的 Markov 代价是 (CN⁴)^N，故不改变 N² transfinite-diameter 常数。全部其它嵌入保留真实固定 period correction，不共轭指定零关系。

两个 δ₁ 同时插入 Vandermonde 后恒零；其它变量的微分不能恢复这个零多项式。因此 atom 展开确只有零次和一次两项。一次项的 (1−x_i)² 因子仍由同一区间 Markov 控制，只改 O(NlogN)，所得各 embedding leading 上界正确。

## 4. cofactor 与重要 sanity

首一整 basis 1、(x−1)x^j 的双边变换保 determinant，且将 period 只留在一个位置。其系数是 Δ²J 的真实 Hankel minor，在原 K 中。determinant lemma 的比值恒等式只在原矩阵可逆时使用，未借用无证的 positive-measure 结论。

尤其，代数 A=J−Ξ 自身无条件非有理，并无条件满足同一个 N² all-embedding 上界。因而不能把消掉 rank-one atom 当成这个领先尺度的关系收益。修订后的费用式须为 limsup log(cost_N)/N² 加各 log(λ_σ/4)，而非将这组常数再除 N²。报告同时保留特殊子列若另有关系敏感零点结构时的精确例外量词。

当前审读不包含新移位正定/outlier 稿，不提供真实有限处 content 或反证阈值。后续 Christoffel 若要正性，必须先按最高首项符号规范化方向并证明相应有限矩阵定号，不能对原 signed 分布直接套正测度定理。
