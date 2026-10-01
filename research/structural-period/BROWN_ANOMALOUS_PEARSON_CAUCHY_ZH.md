# 增长维数 actual A₁ 的异常 Pearson–Cauchy 模型

2026-10-01。已通过独立审读。全部沿用原本原角、原 q、原 full-grid 和原 prime 窗口。不改冻结来源，不声称已经求出秩或正 Smith 内容。

## 0. 新机制与其真正障碍

actual first-Bockstein 可以嵌入一个明确的有限维、非共振 Cauchy 型 Gram。它的 displacement numerator 是完整弦边界加上不可删除的 p-adic edge anomaly；后者正是原 γ_p 的贡献。此机制不同于把低 rank forcing 直接当成低 rank A₁：分母的逐项 Cauchy 除法一般会恢复二维 rank。

该模型给原 A₁ 的精确有限域判据，也把进一步可检验的目标限定为一个具体 tangential Cauchy interpolation 问题。尚未建立此问题在全部 growing D 下的秩定理。不能把非共振或逐项单位误认为 determinant 为单位。

## 1. 同一 moments 的有限维扩大

令 a=L−2，c=p−2aJ，e=(p−1)/2，s=(c−1)/2=e−aJ。原窗口保证 aD≤s≤(a+1)D−1。使用辅助多项式空间

E=span{R^i V^(J+j): 0≤j≤D，0≤i≤d_j=s−aj}。

它包含原 grid 的全部 low 指标。它只用于表达原 moments，不替代原 Γ 或格。

任意两个 E 单项式相乘给 n=2J+j+l、h=i+k，满足

b=an+h≤p−1，p≤m=Ln+h≤p−1+t<2p−1，t=2n<p。

所以其 pA moment 全部可约化；令该实际 pairing 为 U_E。

选择整数 unitriangular 基

ψ_(i,j)=R^i(1−R)^(d_j−i)V^(J+j)，0≤i≤d_j。

每个 j 块的变基矩阵是二项式三角矩阵，行列式为 1。

## 2. Pearson 算子与不能丢弃的异常项

在特征零先定义

T=R(R−1)∂_R +(aR−L)V∂_V +(R−1)/2。

原精确 Pearson identity 等价于

A(Tf,g)+A(f,Tg)=−H_q(fg)/2。

置 λ_(i,j)=d_j−i−2(J+j)=e−L(J+j)−i。直接求导得特征零精确式

Tψ_(i,j)=λ_(i,j)ψ_(i,j)+(p/2)(R−1)ψ_(i,j)。       (1)

因此 T 确实模 p 保持 E 且对角化，但不能在 pA pairing 内丢弃第二项：它离开 E 的最高次数部分使 b=p，pA 在该处有 p⁻¹ 极点。

令 u=(i,j)、v=(k,l)、n=2J+j+l，并记 ε_u=(−1)^(d_j−i)。应用 (1) 并先乘 p，再约化，唯一越界单项式的实际 leading residue 给

(λ_u+λ_v)(U_E)_(uv) + γ_p ε_u ε_v binom(2n,n)
  = −F_(uv)/2，                                      (2)

F_(uv)=pH_q(ψ_uψ_v) mod𝔭。

该异常项不是任意添加的 homogeneous solution，而是原 p²A 在 b=p 上的真实值。删除它会使实际 M=8 的最小检查失败。

## 3. 全部 Sylvester 分母为单位

对任意 u,v，令 m̃=L(2J+j+l)+i+k。则

λ_u+λ_v=p−1−m̃，且 p≤m̃≤p−1+2n<2p−1。

所以 −(p−1)≤λ_u+λ_v≤−1，所有和模 p 非零。于是 (2) 唯一确定 actual pairing：

(U_E)_(uv)=−[F_(uv)/2+γ_p ε_u ε_v binom(2n,n)]/(λ_u+λ_v)。  (3)

这是全参数、完整边界的非共振 Cauchy 除法，不需要逐条跨越 carry 边界的递推。

## 4. 分子是明确的 O(D) 通道 Gram

令 αθ=2−ζ−ζ⁻¹，βθ=1−αθ/4，并定义

b_(θ,u)(x)=(βθ+x)^i(1−βθ−x)^(d_j−i)Pθ(βθ+x)^(J+j)。

其次数至多 d_j+a(J+j)=e。中心 Cartier 恒等式给

F_(uv)=Σθ qθ νθ αθ^e [x^e] b_(θ,u)(x)b_(θ,v)(x)。     (4)

因此 F=W_∂ᵗQ_∂W_∂，每个角的通道为 x⁰,…,xᵉ，Q_∂ 为乘以 qθνθαθ^e 的反对角矩阵。异常项也分解为 W_edgeᵗQ_edgeW_edge，其中

(W_edge)_(j,u)=ε_u 1_(u第二指标=j)，
(Q_edge)_(j,l)=γ_p binom(2(2J+j+l),2J+j+l)。

Q_edge 的 central-binomial Hankel determinant 在原 t_max<p 范围为单位（γ_p 为单位时），由已审同一 Hankel factorial 公式得到。

总分子 H=F/2+edge 的 channel 数至多 r(e+1)+(D+1)=O_(M,J/D)(D)。但 (3) 并不保持这一 rank 上界。

## 5. 直接回到原 A₁，而非另一个 Gram

原 low 多项式在 ψ 基中的整数坐标矩阵记为 T_low。若 γ_p 为单位、原边界 matching 饱和，并取已审的原 radical 基 Z，则

A₁ mod𝔭 = (T_low Z)ᵗ U_E (T_low Z)。                 (5)

在本节 γ_p 为单位及 matching 饱和的假设下，(3)–(5) 是原 stack 的真实第一剩余 −1 层；其 rank 正好给 r₁。若 γ_p=0，B-radical Z 不再是实际 p²A 的完整 kernel，不能用 (5) 代表全部第一 Schur；(1)–(4) 的 moment 恒等式本身仍成立。它不自行决定零空间上后续 Schur 的 λ=0 或正 λ。

## 6. 可独立检验的新算术问题

将 H=WᵗQW 写成上节的通道分解。任意 z∈E 给向量值有理函数

G_z(X)=Σ_v W_v z_v/(X+λ_v)。

由 (3)，(U_Ez)_u=−W_uᵗQG_z(λ_u)。全部评价点与全部极点互不相撞，这是第 3 节证明的非共振性。

因此原 (5) 的退化问题等价于：在指定子空间 im(T_low Z) 内，寻找非零 z，使向量
{W_uᵗQG_z(λ_u)}_u 对 im(T_low Z) 正交。

这是一个明确的带重复谱、切向条件的 Cauchy interpolation / finite-field isotropy 问题。通道 W 和 Q 完全来自 actual primitive chord coefficients；没有 generic 权重或替代测度。

真正尚缺的是对这些切向条件的有限域独立性控制。仅有各 λ_u+λ_v 非零、Q 的各块非退化、或者 W 的多通道展开，都不能禁止不同角及 edge 与 boundary 间的 cancellation。证明任一相应 growing-D determinant 为单位，或求出其准确零空间，才会产生新的 full-stack Smith 算术结论。此处不掩盖该障碍。

## 7. 可以证明的 observability；为何它仍不是秩定理

对任何一个实际本原角 θ，单独的边界系数映射 Wθ 已经在 Λ 的每个 eigenspace 上单射。

证明：固定 eigenvalue 等价于固定 k=i+Lj。没有额外模 p 碰撞，因为 0≤k≤s+2D<p。该 eigenspace 的边界多项式，在有理函数域 k(R) 中为共同非零因子乘以

Yθ(R)^j，Yθ(R)=Pθ(R)(1−R)²/R^L。

Yθ 是非恒定有理函数：Pθ 不为零，且 Yθ(1)=0，而 Pθ(1) 在 good prime 上为单位。后者直接来自原弦端点展开，Pθ(1)=4L²sin²θ/αθ²；窗口还保证 p>L。因而不同 j 的 Yθ^j 线性独立。Wθ 记录完整的 degree≤e 多项式，故单射成立。

由不同谱值的 Vandermonde 插值，观测矩阵

[Wθ; WθΛ; …; WθΛ^(K−1)]

满列 rank，其中 K 为不同谱值数。因此不存在由“边界没有看到某个 Λ-invariant 模式”导致的退化。这个结论是 all-parameter 的，但不是 U_E 或原 restriction 非退化。

非共振、observable、甚至分子 Q 非退化依然不能推出解非退化。例如在 F₇ 上取 Λ=diag(1,2)、W=I、Q=−[[2,3],[3,4]]。所有 λ+μ 都非零，Q 可逆，(Λ,W) observable，但 Lyapunov 解 U=[[1,1],[1,1]] 的 rank 为 1。这只是逻辑反例，不是对 actual family 的反例。它精确说明下一步必须利用本原弦 Q、W 和原 Z 的额外关系，而不能仅援引控制论的 observable 条件。

## 8. 一手文献对下一步的适用范围

检视了 U. Helmke 与 P. A. Fuhrmann, “Bezoutians”, Linear Algebra and its Applications 122/123/124 (1989), 1039–1097，作者站点全文：https://math.bgu.ac.il/~paf/bezoutians.pdf 。其 §2 在任意域上建立 scalar polynomial model，Theorem 2.1 给 p(S_q) 的核与 gcd 的关系；§3 Theorem 3.2 将相应 scalar Bezoutian 识别成该映射的矩阵。

这些结论提示通过真正的 Bezoutian / polynomial-module identification 求秩，而不是从实正定性推有限域结论。但本处 Λ 有 growing multiplicity 的重复特征值，通常不是 degree dim(E) 的 cyclic scalar companion；原 Z 的子空间也不保持 Λ。不先构造并核验合适的矩阵多项式模型，就不能将 scalar coprimeness/resultant 定理直接应用到 (5)。因此该一手文献没有填补剩余 rank 缺口；它精确说明新的可行目标需要 matrix-valued tangential interpolation，而非又一次 scalar 正交多项式套用。

## 阅读导航

[独立审读与准确范围](BROWN_ANOMALOUS_CENTERED_INDEPENDENT_REVIEW_ZH.md)；[本轮当前结论](ACTIVE_PROOF_MAP_ZH.md#7-r28实际算术接口与完整三段词分类)。
