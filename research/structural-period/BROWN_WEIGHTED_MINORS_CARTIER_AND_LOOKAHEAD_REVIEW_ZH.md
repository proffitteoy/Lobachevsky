# Weighted minors、Cartier coefficients 与 look-ahead：独立审查

2026-10-01。结论：通过，源稿无需修改。源稿 `BROWN_WEIGHTED_MINORS_CARTIER_AND_LOOKAHEAD_ZH.md` 的 SHA256 为 `74f5c27a0d72df9b16f8cb3155a6bba8adf442fad1eb4afae8013db2671691c3`。

## 1. Christoffel identity 与真实分母

直接阅读 [Krattenthaler, Theorem 1, Eq. (1.1)](https://arxiv.org/pdf/2101.04225)。其假设为 characteristic zero 的 monic orthogonal sequence、全部非零 base norms；ordinary Hilbert functional 满足这些条件。取其变量为 −z_a，转置 evaluation determinant 后，分母为源稿 V(z)，符号为 (−1)^(ed)。F=Φ_M、M≥3 时 d 为偶数，符号确为正。F(y/2)=2⁻ᵈ∏(y−z_a)，因而整个 e×e determinant 的比例为 2⁻ᵈᵉ。每一 polynomial column 的 monic normalization 除以 b_(e+j)，所有这些因子都必须保留。

2e+d<p 给出 2e−1<p，Hilbert determinant 是 unit；又有 e+d−1<p，故每个 e+j<p、2(e+j)<2p。因此 b_(e+j) 的 valuation 精确为 1_{2(e+j)≥p}。在 p∤2M 时 cyclotomic roots 的差均为 units，V(2ζ) 也为 unit。于是源稿 valuation 减去 s_p(e) 的式 (2) 正确。即使原 J_e integral，其 evaluation determinant 也可能先带一个强制 p 因子；直接用后者 mod p 的零性测试 unit 是错误的。额外 2e+2d−2<p 则恰好消除所有这些 binomial carries。相关等式可在 p 上的 unramified splitting extension 检验，unit 与 valuation 不因此改变。

L_n(y)=P_n(2y−1) 的 hypergeometric 参数为 (−n,n+1;1;1−y)，符合源稿。该表示本身不提供随 e,p 变化的 determinant 零点估计。

## 2. Actual endpoint coefficient matrix

奇素数 p 下，((1−x)^p−1+x^p)/p 为整系数 polynomial，系数 (−1)^a binom(p,a)/p 模 p 为 −1/a。对 0≤k≤p−2，所取 coefficient 为

−1/(p−1−k)=1/(k+1) in F_p。

这逐个 monomial 证明 (3)。原 window 下两个矩阵的每个变量次数至多 2e−2+d≤p−3，因此 (4) 确切适用。B_p(x)B_p(y)、F(xy) 及所有 row/column shifts 都不可删除；这是实际 ordinary integration 的 coefficient representation。

也阅读了 [Adolphson–Sperber 的原论文](https://arxiv.org/pdf/1701.04509)，包括其 Hasse–Witt identification 的特定条件及 generic determinant 非零论证。该论文没有给出本稿矩阵与固定 hypersurface 的同一性，也没有为当前固定 specialization 建立所有 moving primes 的非零结论。源稿对这一引用的边界正确。

## 3. 有界 gap 的完整证明

令 w 为 degree d 的非零 polynomial。Δ_n≠0 保证 monic P_n 存在唯一，并对低于 n 的 monomials 正交。如果 μ(P_n y^j) 在 j≤n+d 全零，则非零 wP_n（degree n+d）在 ordinary Hilbert form H_(n+d+1) 中属于 radical。但其最大 denominator 为 2n+2d+1<p，Cauchy determinant 的 numerator 差也小于 p，因此这个 Hilbert form 是 unit，矛盾。

令首个非零 moment 的 index 为 n+t，则 0≤t≤d。基 1,…,y^(n−1),P_n,…,y^tP_n 的首项各不相同，变换为 monic triangular。cross block 的指数小于 n+t，故为零。最后 block 的 entry μ(P_n²y^(i+j))，在 i+j<t 时为零，在 i+j=t 时为 a：展开第二个 P_n 后，低次项全部仍在首个非零 index 以下。因此最后 block 沿反对角线是 a，反对角线一侧为零，determinant 符号为 (−1)^(t(t+1)/2)。较小 blocks 的第一行全零。源稿 (5) 包括所有中间零 minors，确切成立。

所需最大普通积分次数为 2n+3d；严格条件 p>2n+3d+1 保证最后 denominator 仍小于 p。n=0、t=0、d=0 的 empty determinant 与单步情形均成立。这个强 slack 比非退化 Hilbert 矩阵自身所需条件略强，但用于整个 look-ahead proof 是足够的。

从 Δ₀=1 迭代不需额外存在性假设。一个明确充分的 payoff 范围是 p>2e+3d+1：在此范围，e,…,e+d 中有 unit index，且 e 之前最近 unit index 距 e 至多 d，因而 J_e 的 corank≤d。这里 e 被允许改变；原固定 e 未必为 unit。端点外不能继续无条件迭代。

## 4. 对实际 Schur 问题的限制

若 e×e residue matrix 有至多 d 个缺失 pivots，在 length-p local algebra 上的剩余 quotient 维数只能粗界为 dp；两个 orientations 共可为 2dp。即使 d 固定，这仍为 O(D)，与 retained period complement 的 O(D) 同阶。没有 forcing 横截性时，不能推出正比例的 Schur pivots。这一 dimension accounting 正确。

C_e 是 e²×e² 的二维 matrix，源稿没有把一元 Hankel argument 转移给它。也没有把针对单个 p 的 index look-ahead 转换成固定 D、同时所有 p 的 unit-minor density。所有这些限制必须随本结论保留。

## 5. 独立校验

独立精确核算（辅助脚本指纹见本轮来源记录；正文证明自足） 使用精确有理运算校验 30 个 Christoffel identities；以 polynomial remainder coefficient determinant 计算 alternant/Vandermonde quotient，避免浮点 roots。另有 10 个 s_p(e)>0 的 valuation boundary cases，并逐 coefficient 校验 endpoint identity。有限域测试覆盖一般非零 w，包括 d=0、Δ₀ 起点、真实连续零 minors 以及接近严格 endpoint 的 admissible indices。有限测试只是实现检查；一般定理由以上证明成立。
