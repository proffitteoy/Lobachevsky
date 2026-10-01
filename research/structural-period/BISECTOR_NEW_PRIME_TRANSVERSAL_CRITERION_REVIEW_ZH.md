# 新素理想横截判据独立审读

2026-10-01。审读源 BISECTOR_NEW_PRIME_TRANSVERSAL_CRITERION_ZH.md，SHA256 45839be70641ef9a5f43746b897a33d30978caa5b9a07d3068085c1db76500d4。全阶局部条件定理通过，不需数学修订。原稿未改动；本审读不认证无限新素理想的总 norm 增长。

## 1. 实际 shifted ratio 与可约化性

对原序列 a_n=A_n(q)，整数首一 difference basis 把 shifted Hankel 矩阵精确变为 [[a_m,d^t],[d,C]]，C_(i,j)=Δ²a_(m+i+j)、d_i=Δa_(m+i)。因此 p=−det(border)、b=det C，r=p/b=−a_m+d^tC^−1d，是同一 actual cofactor ratio；没有换成任意拟合矩阵。

𝔭∤D 保证所有 entries 在 O_(K,𝔭) 中，可直接 reduction 到 residue field。正文显示 D 采用最高 index d_max=m+2N−2 的基本族共同格，包含 a_m、d、C 用到的全部原 a_n；固定方向分母一并计入。这样覆盖原共同分母支持外的所有 primes，但没有声称支持内的 primes 不重要。

det C≠0 是必要前提；后续正定/移位结果只能在各自已证充分大移位量词下提供该前提。局部判据本身只需固定当前 m,N 的非零 determinant。

## 2. 任意 residue characteristic 下的 adjugate 证明

设 k为residue field，C̄ 的 corank 为1。由于某个 (L−1)×(L−1) minor 非零，adj(C̄)≠0；由 C̄ adj(C̄)=0 及其右侧版本，adj(C̄) 的列空间与行空间分别在一维 kernel 和其 transpose 中。因此对任意非零 kernel vector z，有 adj(C̄)=γzz^t，γ∈k×。这里仅用矩阵对称性，未用任何除2操作或非退化二次型理论。

于是 p̄=d̄^t adj(C̄)d̄=γ(z^td̄)²。若 pairing 非零，任何 field 中平方仍非零，包括 characteristic2。即使 z^tz=0，该结论也不变。对于 L=1，adj([0])=[1] 的标准空 minor 约定使同一证明仍适用。

因此 v_𝔭(p)=0。与此同时 C̄ singular、det C≠0 给 k_𝔭=v_𝔭(det C)≥1，且 k_𝔭 可以任意大。r=p/b 遂满足 v_𝔭(r)=−k_𝔭，最小 denominator ideal 在该处恰有 exponent k_𝔭。证明不使用 simple determinant zero，也不使用 global principal prime ideal。

作为退化情形的核对：corank1 且 pairing为0时，p̄=0，所以只能推出首层 divisibility；corank≥2 时所有 cofactor minors为0，也只能推出 p̄=0。两种情况均不能据此判定高阶 gcd，正文保留了所需 Smith 深度，正确。

## 3. 最优滤波 coefficient 的完整 pole

在 characteristic0 的原 K 上，满足 filter(1)=1 的多项式以 difference basis 写为 coefficient vector (1,v)。其 moment quadratic form 是 a_m+2v^td+v^tCv。C可逆时驻点为 v=−C^−1d；在已证正定的 shifted 情形，它就是唯一最优 square filter。局部算术结论不需先假定正定。

上述横截条件给 adj(C̄)d̄=γz(z^td̄)≠0，所以向量 adj(C)d 至少有一个 local-unit coordinate，其余 coordinates均integral。除以 det C 后，至少一个 v_i 的 valuation 恰为−k_𝔭，所有 v_i 的 valuation≥−k_𝔭。因此这个 coefficient vector 的共同 local denominator exponent 本身就是 k_𝔭。即便 residue characteristic为2，最优系数是在 characteristic0 中先定义再取 local valuation，未在 residue field 中靠导数除2。

difference basis 与 monomial basis 的变换属于 GL_N(Z)，所以 pole 不会因回到原多项式坐标而全部消失。将 square filter 逐系数机械清分母可能付到2k_𝔭，但实际 scalar Schur ratio 是 p/b，已精确只付 k_𝔭。正文对这两种成本的区分正确。

## 4. 边界和结论

该判据逐个 actual prime 给出充分条件，且 corank1 时 pairing非零等价于 p为local unit。它没有证明实际 C_N 的 corank1 primes 或横截 primes 的分布、频率、无穷性，亦没有证明其 determinant valuations 的总和。

要得到全局 denominator norm 的贡献，仍须估计实际满足条件集合上的 Σ_𝔭 v_𝔭(det C_N)log Norm𝔭，并处理未满足条件的 primes 及原 moment denominator 支持。没有这些无限阶估计，不能推出 ratio height 为 O(N)、O(N²)，也不能推出其与 analytic decay 的大小关系。

结论：同一对象的局部判据、characteristic2、任意 determinant multiplicity、完整 cofactor pole 与 optimal-filter coefficient survival 全部通过；当前实质缺口是全局 norm 增长，而非本判据的局部证明。
