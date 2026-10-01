# 实际 weighted minors：Jacobi/Cartier identification 与 unconditional bounded look-ahead

2026-10-01。已独立审读通过。F=Φ_M，d=deg F，J_e=(∫F(y/2)y^(i+j)dy)，C_e=(∫∫F(xy)x^(i+k)y^(j+l)dxdy)。near-prime 原条件 2e+d<p 保留；涉及额外 index 的结论另列 slack。

## 1. Univariate 精确 Christoffel formula，保留 p-denominator correction

令 ζ_1,…,ζ_d 为 primitive roots，z_a=2ζ_a；令 L_n(y)=P_n(2y−1) 是 integer shifted Legendre，b_n=binom(2n,n)，monic π_n=L_n/b_n。设 V(z)=∏_(a<b)(z_b−z_a)。Krattenthaler Theorem 1 给

 det J_e / det H_e
 =2^(−de) det(L_(e+j)(z_a))_(a=1..d,j=0..d−1)
       /[V(z)∏_(j=0)^(d−1)b_(e+j)]。               (1)

这里 d even，通常的 (−1)^(ed) 为1。式 (1) 先在 characteristic zero 证明再精确降模。排除 p|2M 后 V(z) 为 unit，且 2e+d<p 保证 det H_e 为 unit。然而 b_(e+j) 可能 divisible by p。因为 e+j<p 且 2(e+j)<2p，定义

s_p(e)=#{0≤j<d:2(e+j)≥p}，

则在任何 splitting prime 中

v_p(det J_e)=v_p(det(L_(e+j)(2ζ_a)))−s_p(e)。       (2)

所以不允许只取右侧 determinant mod p 来判断 J_e 是否 unit。只有额外 2e+2d−2<p 时，s_p=0。完整 boundary correction 正是 displayed binomial product。

L_n(y)= {}₂F₁(−n,n+1;1;1−y)。这说明实际 determinant 是固定 d 个 hypergeometric evaluation 的 contiguous determinant；不自动给其 moving-prime zeros 的数量或 valuations。

Primary source: C. Krattenthaler, “Hankel determinants of linear combinations of moments of orthogonal polynomials, II”, Theorem 1, https://arxiv.org/pdf/2101.04225 。其 theorem 在 characteristic zero、base norms nonzero 下成立；此处 base Hilbert 满足，finite-place corrections 由 (2) 单独处理。

## 2. Bivariate 精确 Cartier coefficient，包含 endpoint divided-power polynomial

在 F_p[x] 定义

B_p(x)=((1−x)^p−1+x^p)/p mod p
      =−Σ_(a=1)^(p−1)x^a/a。

对 deg f≤p−2，严格有

∫₀¹ f(x)dx mod p=[x^(p−1)]B_p(x)f(x)。             (3)

因此在 2e+d<p 的原 window，

(J_e)_(i,j)=[x^(p−1)]B_p(x)F(x/2)x^(i+j)，
(C_e)_((i,j),(k,l))
 =[x^(p−1)y^(p−1)]B_p(x)B_p(y)F(xy)x^(i+k)y^(j+l)。 (4)

B_p 是真实 integration endpoint functional 的 divided-power reduction，不可省略。其 p-dependent degree 与 coefficients、以及 e-dependent index set 必须保留。

这并非已识别为固定 variety 的 Hasse–Witt matrix。标准 Hasse–Witt formulas 从固定 defining polynomial 的 (p−1)-power 等产生 Frobenius coefficients；这里 (4) 没有给出那种 identification。Adolphson–Sperber 的 primary paper “A generalization of the Hasse–Witt matrix of a hypersurface”, https://arxiv.org/pdf/1701.04509 ，证明其自身矩阵 generically invertible，并不证明本稿特定 algebraic specialization 在所有 moving primes ordinary。Legendre elliptic Hasse invariant 只在特定 index n=(p−1)/2 的参数变换后出现，也不覆盖任意 n=e+j。

## 3. 新的 unconditional bounded-gap theorem

下面定理对任何 degree d 的 nonzero polynomial w∈F_p[y] 成立，特别 w=F(y/2)。令 μ(f)=∫₀¹w(y)f(y)dy，只使用 degree<p−1 的 ordinary moments。记 Δ_n=det(μ(y^(i+j)))_(i,j<n)，Δ_0=1。

假设 Δ_n≠0 且 p>2n+3d+1。则存在 t∈{0,…,d}，使

Δ_(n+1)=⋯=Δ_(n+t)=0，Δ_(n+t+1)≠0。               (5)

Proof. 用 Δ_n 构造 monic P_n，μ(P_n y^j)=0 对 j<n。若对全部 j≤n+d 也为零，则 degree n+d 的非零 polynomial wP_n 在 ordinary Hilbert pairing 下与所有 degree≤n+d polynomials 正交。但 H_(n+d+1) 在 p 下 unit，因为 2n+2d+1<p，矛盾。故令 n+t 是 first nonzero index，0≤t≤d，a=μ(P_n y^(n+t))≠0。

使用 monic triangular basis

1,y,…,y^(n−1), P_n,yP_n,…,y^tP_n。

cross block 为零，因为 μ(P_n y^(i+j)) 在 i<n,j≤t 时消失。last block 的 i+j<t entries 全为0，i+j=t entries 全为 a；故其 determinant 为 (−1)^(t(t+1)/2)a^(t+1)。于是

Δ_(n+t+1)=Δ_n(−1)^(t(t+1)/2)a^(t+1)≠0。

对任意 1≤s≤t，较小 last block 的第一行全零，故 Δ_(n+s)=0。所有用到的 degrees≤2n+3d，当前 p 条件确保 ordinary moments p-integral，proof 完毕。

从 Δ_0=1 迭代得到：在留出上述明确 O(d) endpoint slack 的 index range 内，unit indices 的相邻 gap≤d+1。因此每个相应 index block 至少有一个真实 unit principal minor。定理不使用 scalar recurrence 的可能 apparent singularity，也不使用 ordinarity 或 density hypothesis。

## 4. Payoff 的严格量化与未解决部分

对单个固定 p，允许把 e 向前 look ahead≤d 能找到 p-unit J-index。若只需 rank bound，最近的 unit principal submatrix 给 J_e 的 corank≤d（在上述 range）。但这不意味着原固定 D=e+p 的 J_e 本身是 unit。

更重要的是，在 near-prime mixed layer，J_e 是 local algebra F_p[x]/(x^p−1/2) 上的 matrix。至多 d 个 missing residue pivots 可对应至多 dp 个 ordinary F_p directions；两个 orientations 的规模可达 2dp=O(D)。原 period complement k≈2ηD/M 同样仅 O(D)，且其 forcing 可能落入这些 directions。因此该 bounded-gap theorem 单独不能保证任何正比例的 actual Schur two-layer pivots，也不能给 winning complete budget。

C_e 是 bivariate tensor moment block，不满足上面一变量 Hankel look-ahead proof。不能把 (5) 自动转移给 C_e。实际仍需控制这些具体 missing directions 与 forcing 的 pairing，以及 smaller C_e 的 moving-prime valuations。当前 primary-source pass 没有得到适用于这些同一 D、同一 q、全部 p 的 unconditional theorem；这不是关于整个文献不存在此类 theorem 的断言。

## 阅读导航

[独立审读与准确范围](BROWN_WEIGHTED_MINORS_CARTIER_AND_LOOKAHEAD_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#15-r36实际frobenius层字段门槛与条件carry递归)。
