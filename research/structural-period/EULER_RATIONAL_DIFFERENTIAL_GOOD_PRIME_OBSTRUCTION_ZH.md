# 有理微分 neutral 修改的全阶障碍：保留 p² 率，或退化为代数 forcing

2026-10-01。既有单导数算术结论的固定全阶推广，已独立审读通过。不声称覆盖任意 kernel、非有理连接或改变 neutral level。

## 0. 定理及范围

保持原非零有理奇 canonical 方向 c，物理 t=λ/16，B_c(t)=H(t)G_c(r(t)²)。令 m₀ 为已审原 Fourier 首频。取任意固定有限阶 D∈Q(t)⟨∂_t⟩，或固定数域系数的同类算子；其系数不得随 p 或截断 N 改变。

允许乘固定非零有理函数清除 D 的系数分母及 origin 极点，并在0使用所得 Taylor 行。这样的固定 rational gauge 不改变除有限素数外的共同分母指数率。

则有二择一：

1. 若 DH≠0，DB_c 的充分好素数共同分母率仍精确为1/m₀。普通微分无法降低该率；其首个 p² witness 只平移一个与p无关的整数 j。
2. 若 DH=0，则 D 是原 Legendre L₂ 的左倍数 D=Q L₂。因 L₂B_c 是已审实际代数 forcing，DB_c 也是代数函数。

因此该类固定有理微分修改不能同时降低原 good-prime 率并保留非代数的 scalar 输入。本结论无需 η_c=0；也不把已知/未知 period 关系投影或增强。

### 与已审结果的重合和新增量词

已审 EISENSTEIN_PRIME_DENOMINATOR_PROFILE_ZH.md §4.2 已证明 B、ΘB 的共同分母率同为1/m₀；其使用二倍角 gauge A=vH，A₁=0、A₂=4，所以其导数 witness 平移为2。本文不把该单导数现象当新结论；本文采用无二倍角 gauge 的 H，H₁=4，示例平移为1。新增量词是任意固定有限阶 D 的 DH 二择一，以及完整 Frobenius block 的自足证明。

已审 TENSOR_FORMAL_SINGLE_RELATION_ZH.md 处理 Gal-invariant 微分多项式及形式单关系正则性，其输出代数结论的量词和用途不同。本文不要求 Taylor 域下降或形式单关系正则性，也不覆盖其 tensor/polynomial 全次数情形。

## 1. 清分母后的整算子

通过固定有理乘数，将 D 化为

D=Σ_(k=0)^r P_k(t) Θ^k，P_k∈O_K[t]，Θ=t∂_t，

并使 DB、DH 均在0全纯。所有固定分母、leading nonzero coefficient、数域判别式及坏约化素数统一放入有限例外集。若 DH≠0，记

DH=h_j t^j+O(t^(j+1))，h_j≠0，j≥0。

对充分好p，h_j为unit。以下始终排除这些固定有限例外。

## 2. 原 p² principal block 的完整模 p 形状

记 A(n)=Σ_a c_a(ζ_M^(an)−ζ_M^(−an))，原 Lambert 输入为

G_c(q)=Σ_(m≥1) A(m)/m² ·[q^m/(1−q^m)−2q^(2m)/(1−q^(2m))]。

在 Taylor 截断次数<p²（改为任意固定倍p也足够）内，p²G_c(r²) mod p 只有 m 被p整除的项能贡献；m被p²整除的项尚未出现。写m=pk，便得一个 r^p 的幂级数。原整数逆nome r(t)∈tZ[[t]] 满足 mod p 的 Frobenius恒等式 r(t)^p=r(t^p)。因此

p² B_c(t) ≡ H(t) V_p(t^p) mod p，              (2.1)

在上述截断内成立，其中

V_p(T)=α_p T^(2m₀)+O(T^(2m₀+1))，α_p≠0 mod p。

首频与unit事实就是已审原 witness。亦可直接核：对有理 c，A(pk)≡A(k)^p mod p；k<m₀ 时为0，k=m₀ 时排除固定 Norm(A(m₀)) 的素因子后为unit。old 项指数4m₀p，不能抵消首项。

(2.1) 是整段principal block，不只是单个系数；这正是 ordinary derivative 的 leading witness 消失后，分母仍然存在的原因。

## 3. 任意固定阶 D 的首 witness

在模 p Taylor 环内，Θ V_p(t^p)=0。Leibniz公式逐次给

D[H(t)V_p(t^p)]=(DH)(t)V_p(t^p) mod p。

取 p>j 且足够大，使 n₀=2m₀p+j<p²，得到

p² [t^(2m₀p+j)] DB_c ≡ h_j α_p ≠0 mod p。      (3.1)

在该次数所有原系数分母p指数至多2，D的整系数及Θ运算不能增加它。因此(3.1)给精确p²分母。

对 N 截断，所有 √N 量级以上且 p≤(N−j)/(2m₀) 的充分好素数均贡献2 log p。素数定理给 lower rate1/m₀。上界则由原 d_floor((N+O(1))/(2m₀))² 证书与有限阶整微分直接得到，故 rate恰为1/m₀。

例如 D=Θ 时 DH=4t+…，所以 j=1：原 n=2m₀p 的p²被Θ减为p，但 n=2m₀p+1 恢复精确p²。这不是 finite conductor/word 试验。

## 4. DH=0 的唯一逃路为何代数化

H 满足二阶 Legendre 算子 L₂。它没有一阶有理系数 annihilator：target 的真正非零 logarithmic local branch 使 H'/H 不是有理函数（其局部出现 inverse-log 项）。因此 L₂ 是 H 在 K(t) 上的最小微分算子。

在 Ore 环右除 D=Q L₂+R，ord R<2。由 DH=L₂H=0，得 RH=0；最小性迫R=0。于是

DB_c=Q(L₂B_c)=Qh_c。

h_c 是原已审有限单值 forcing quotient 的代数函数，代数函数在有理微分算子下仍代数。因此任何真正杀掉全 p² modular prefactor block 的有理微分算子，同时把候选降成代数 forcing 及其导数组合。

## 5. 不覆盖的改动

该障碍不排除非有理的 covariant connection、不同 modular prefactor、不同 neutral level、非微分 kernel，或 p/N-dependent 算术构造。不过用 (ΘH/H) 作连接系数已离开 Q(t) 算子类；它在 target 的 inverse-log 项必须重算，不能继承原有限覆盖可填性。

代数输出仍可非零，甚至可以是代数常函数；它的有限覆盖亚纯性不再依赖原未知 η 关系，不能据此获得新的 period 非零证明。

本定理只关乎原 good-prime 率及代数性，不据此声称任何未核准的新 cusp 可填或整个 Euler 方法不可能。

## 阅读导航

[独立审读与准确范围](EULER_RATIONAL_DIFFERENTIAL_GOOD_PRIME_OBSTRUCTION_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#9-r30精确局部分母与新矩阵边界)。
