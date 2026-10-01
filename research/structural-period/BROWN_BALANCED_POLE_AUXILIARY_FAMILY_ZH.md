# 新的 balanced-pole 辅助 Gram：完整显式 period determinant

2026-10-01。已独立审读通过。本文明确换用新的辅助多项式空间，不把原 full-grid 的 Schur 秩、prime 窗口或容量结论移植过来。保留原 M、L=M/gcd(M,2)、原实圆分域 K、原本原角及同一整数方向 q、同一基本 period Ξ_q。

## 0. 结果与尚未证明的部分

新矩阵的 period determinant 完全为 shifted central-binomial Hankel determinant 的幂，与 L 和径向 localization 参数 K₀ 无关。因此其所有大于 4J+2D 的素数处 period matrix 为单位，完整 stack 在这些素数处没有正 Smith 指数。所有素数的正内容总预算也有完全显式、K₀-independent 上界。

这没有证明 Brown 全 norm / 净分母不等式成立。新实际 A 的负 Smith 层和解析容量必须重新计算；粗 denominator 清理仍随 K₀ 线性增长。本文只给严格结构、收敛及 signed 非退化入口。

## 1. 同一原 period 的整数多项式 Gram

取偶数 D≥2、整数 J≥D/4、整数 K₀≥0。写

X=1−R，W=X²V=4H_L²，N=(D+1)²。

定义 N 个实际整数多项式

f_(i,j)=R^(K₀J) X^(2J−D/2+i+2j) V^(J+j)
       =R^(K₀J)W^(J+j)X^(i−D/2)，0≤i,j≤D。              (1)

第一个表达式中所有指数非负，所以 f_(i,j)∈Z[R,V]。第二个表达式仅用于看清几何；不把它的表观负幂作为新 pole 引入。X,W 代数独立，公共非零因子不破坏这些函数的线性无关性。

沿用原 triangle functional，置

G̃_(ij,kl)=Σθ qθνθ Iθ(f_(i,j)f_(k,l))
          =B̃_(ij,kl) Ξ_q+Ã_(ij,kl)。                   (2)

因为 (1) 是原 Z[R,V] 中的多项式，已审的原 period 评价直接逐项给 B̃∈Mat_N(Z)、Ã∈Mat_N(K)，没有新的 log 或 period，也没有共轭未知关系。

令 n=2J+j+l，则乘积为

R^(2K₀J) V^n X^(2n+i+k−D)。

使用原有限差分恒等式

β(R^h(R−1)^dV^n)=binom(2n,n)binom(Ln+h,2n−d)，d≥0，

下标为负时取零，得到准确的 period matrix

B̃_(ij,kl)=(−1)^(i+k−D) binom(2n,n)
             binom(Ln+2K₀J,D−i−k)。                    (3)

这里 d=2n+i+k−D≥4J−D≥0，故有限差分合法。

## 2. 顶点收敛与正权 Gram 解释

原几何内部 0<R<1，W≥0。由 (1)，

G̃ 是基 X^iW^j 关于 signed measure
R^(2K₀J)W^(2J)X^(−D) μ_q
的 Gram，其中 μ_q 是原 measure dxdy/[sinθ₁(1−R)] 的 triangle 方向组合。

每个原 triangle 上 V 有界，且 W=X²V，因此权重精确等于

R^(2K₀J) X^(4J−D)V^(2J)。

由于 4J−D≥0，它有界；原 μ_q 的 total variation 有限。所以包括 X=0 的两个顶点在内，所有 Gram entries 绝对收敛。没有把 X^(−D) 单独上界为有界函数。

也可直接看新有效 pole：entry 的被积式为

R^(2K₀J)4^nH_L^(2n) / X^(D+1−i−k)。

有效 pole parameter 是 t=D−i−k≤D≤2n；当 t<0 时它是普通多项式积分。该 pole 模型与旧 t=2n 不同。

## 3. 整个 B̃ 的精确 determinant

按 radial i 分成 D+1 个角向块，每块 j=0,…,D。若 i+k>D，则 (3) 为零；若 i+k=D，则对应块恰为

H=[binom(2(2J+j+l),2J+j+l)]_(0≤j,l≤D)。

逆序排列 radial 列块后，B̃ 为 block triangular，所有 diagonal blocks 都是 H。因此

det B̃=±det(H)^(D+1)。                                  (4)

已审的同一 central-binomial Hankel factorial 恒等式给

H_s(n₀)=∏_(v=0)^(s−1) [(2n₀+2v)!(2v)! /
                         ((n₀+v)!(n₀+s+v−1)!)]，

det B̃=±[H_(D+1)(2J)]^(D+1)。                           (5)

这是真正完整 N×N period determinant，不是压缩 minor；与 L、K₀ 均无关且非零。

最大 numerator factorial 参数为 4J+2D；denominator factorial 参数也不超过它。因此

p>4J+2D ⇒ B̃∈GL_N(Z_p)。                               (6)

(6) 比 entry 中的最高 central-binomial factorial 4J+4D 更小，是 determinant 的精确消去，不是遗漏 entry carry。

## 4. 完整新 stack 的明确正内容控制

对于新 S̃=[Ã;B̃]，(6) 直接推出所有 𝔭|p 的 Smith 指数≤0。所有大于 4J+2D 的素数处都没有正内容，无需计算 Ã 的某个未知 radical determinant。

对其余素数仍使用原格包含的一般不等式。令 r_K=[K:Q]，则

Σ_𝔭 Σ_i max(λ_i(S̃,𝔭),0) log N𝔭
 ≤r_K log|det B̃|
 =r_K(D+1) log H_(D+1)(2J)。                            (7)

右边全部显式，无 K₀ 成本。若 J/D→κ≥1/4，则 Stirling 给

log|det B̃|=C_H(κ)D³+o(D³)，

C_H(κ)=∫₀¹ [(4κ+2x)log(4κ+2x)+2xlog(2x)
             −(2κ+x)log(2κ+x)
             −(2κ+1+x)log(2κ+1+x)] dx。                (8)

xlogx 在 0 处按连续值 0 解释。D³logD 与阶乘线性项在积分中精确抵消。没有将 (7) 的上界当作实际正内容等式。

## 5. 固定 K₀ 可使角向 maxima 严格排序

置 Z_K=R^K W。对任意原本原角 θ，令 Sθ(K)=ess sup_(Δθ) Z_K。弦 polynomial 在 R=1 满足

Pθ(1)=L²cot²(θ/2)>0。

在 R 足够接近 1 时，原两个顶点附近的角分支单调，给定 R 的 V-image 为 [0,Pθ(R)]；因此该区的 W 上界为 (1−R)²Pθ(R)，且实际达到。远离 R=1 的紧集上，R^K W 指数衰减。于是

lim_(K→∞) K²Sθ(K)=(4/e²)Pθ(1)
                 =(4/e²)L²cot²(θ/2)。                  (9)

证明可用 Pθ(R) 在 1 连续，夹住端点邻域内的 Pθ；而 max_(0≤R≤1)R^K(1−R)² 在 R=K/(K+2) 取得，K² 倍趋于 4/e²。

原角只有有限个，cot²(θ/2) 严格随 θ 下降。因此存在固定整数 K₀（可只依 M）使全部 Sθ(K₀) 按原角严格排序。

## 6. 同一 q 的 signed 非退化，及 X^(−D) 的明确成本

固定第 5 节的 K₀。对 q 的首个非零角 θ_*，Z_(K₀) 的 supremum 严格大于所有其它支持角。选只来自该角的 regular image 小矩形 Ω，且其 Z_(K₀) 下界 Z_- 高于其它支持角上的 supremum S>0。使用原二维 polynomial Gram 的 Legendre 比较，可在 Ω 上得到任意系数向量的正下界 c C₁^(−D)Z_-^(2J)||z||²。

其它角上不能直接丢掉 X^(−D)。正确的统一估计是

R^(2K₀J)W^(2J)X^(−D)
 =Z_(K₀)^(2J−D/2) R^(K₀D/2)V^(D/2)
 ≤C₂^D S^(2J−D/2)。                                   (10)

基 X^iW^j 的 supremum、有限 total variation 和坐标系数变换再贡献 C₃^D 及多项式 D 因子。因为 Z_-/S>1，取 J=⌈κD⌉+J₀，κ 充分大且固定、J₀ 可依 q，即可使正部分压过其它角。故 sign(q_*)G̃ 对每个非零向量正定。

偶数 D 子序列已足够形成 growing-N 辅助矩阵；没有声称 κ 或 K₀ 免费，也没有声称这些常数满足最终算术/解析阈值。

## 7. 新 Ã 的粗 denominator 成本，不能继承旧窗口

将每个 X^d 展开回原 moments，可安全使用

m_* =2(L+K₀+2)J +(2L+5)D

作为所有展开项 Ln+h 的上界，最大 angular exponent n≤2J+2D。原 scalar denominator 评价因此给一个有效共同 clearing bound，LCM 部分至多 2·lcm(1,…,2m_*)²，另有只支撑 M-bad primes 的固定代数底数的 O(J+D) 次幂。

仅此粗界在 N 行上已有 O((K₀+L+1)JD²+D³) 的对数成本。当 J∼κD 时，它随 K₀ 线性增长，而 (9) 的 peak localization 仅产生 log K₀ 尺度的衰减。因此不能让 K₀→∞ 后把 localization 当成没有算术代价。

下一步必须独立计算此新 family 的实际 Ã 负层、全部嵌入 determinant / mixed Gram 容量，才可判断 (7) 的显式正内容结构是否带来净改善。旧 full-grid 的 rank、carry 窗口和容量常数均未被移植。

## 附录：Hankel 乘积式的准确归一

取 arcsine probability measure dμ(z)=dz/[πsqrt(z(4−z))]，0<z<4，则 μ(z^n)=binom(2n,n)。Andreief 恒等式给

H_s(n₀)=1/s! ∫_[0,4]^s ∏ z_i^n₀ Δ(z)² ∏dμ(z_i)。

代 z_i=4x_i，右边为

4^(sn₀+s(s−1)) /(s!π^s) · S_s(n₀+1/2,1/2,1)。

Selberg 的精确公式 S_s(α,β,γ)=∏_(j=0)^(s−1)
 Γ(α+jγ)Γ(β+jγ)Γ(1+(j+1)γ) /
 [Γ(α+β+(s+j−1)γ)Γ(1+γ)]

可在 P. J. Forrester 与 S. O. Warnaar, *The importance of the Selberg integral*, §1 式(1.1)–(1.2) 核查：
https://arxiv.org/abs/0710.3981
作者站点：https://people.smp.uq.edu.au/OleWarnaar/pubs/Selberg_review.pdf 。

这里 α=n₀+1/2>0、β=1/2>0、γ=1，处于绝对收敛范围。用 Γ(k+1/2)=sqrtπ(2k)!/(4^k k!)，全部 4 与 π 因子精确消去，且 ∏(j+1)!/s!=∏j!，得到 (5) 所列 factorial product。没有不明归一常数或正交多项式 norm 的单位假设。

## 阅读导航

[独立审读与准确范围](BROWN_BALANCED_POLE_AUXILIARY_FAMILY_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#8-r29整滤波有限行与新辅助族)。
