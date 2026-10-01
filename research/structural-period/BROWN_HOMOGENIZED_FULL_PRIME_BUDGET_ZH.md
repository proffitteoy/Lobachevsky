# 齐次化 family 的全部大素数顶层恒等式与完整 Γ 预算

2026-10-01。已独立审读通过。固定 BROWN_HOMOGENIZED_POLE_TENSOR_SMITH_ZH.md 的 T=2D 新空间，J≥D，D→∞，J/D→κ≥1。以下预算覆盖全部有限位，保留实际未知单层的区间，不假设 A₁ 单位。

## 1. 所有大素数的实际 top identity

共同 homogeneous parameter m=2L(J+D)。取 good p>4(J+D)，且

p²>2[m+4(J+D)]+2。                                   (1)

对任何 entry，0≤t=2D−i−k≤2D，n=2J+j+l，d=2n−t≥0。原 scalar expansion 的参数为 m+u、0≤u≤d，且 d≤2n≤4(J+D)<p。

写 m=hp+s，0≤s<p。若 m+u 跨过 (h+1)p，则新低 digit 为 s+u−p<d≤2n，所以 Lucas 给 binom(m+u,2n)≡0。未跨界的项全部使用同一 c_h(q)。因此有限差分严格给

p²Ã≡γ_(h,p) B̃ mod𝔭，
γ_(h,p)=−ν_pσ_p(c_h(q))，h=floor(m/p)。               (2)

此结论对所有上述 p 成立，无需原先 flat Frobenius block 条件。端点 s=0 同样合法；跨界后等于低 digit0也仍小于2n。c₀=0。

## 2. 每个大素数的已知 Smith 与未知单层

记 ρ_p=rank(B̃ mod𝔭)。由已审 radial Smith，p>4(J+D) 时 H 为单位，radial factor 的所有非单位指数为1，全部其他指数为0（对充分大 D，p²>m+D）。

设 χ_h=1 当 c_h(q)≠0，否则为0。h 仅在固定有限范围，故排除有限代数 denominator/norm 坏素数后，χ_h=1 当且仅当 γ_(h,p) 为单位。

χ_h=1 时，实际 stack 恰有 ρ_p 个−2指数；其余指数属于{−1,0,1}。所以净 covolume 指数 g_p 满足

3ρ_p−N≤g_p≤N+ρ_p。                                   (3)

χ_h=0 时没有−2层，全部指数≥−1；B̃ 的 ρ_p 个单位及其余1指数又给

ρ_p−N≤g_p≤N。                                        (4)

这里 g_p 按每个 𝔭|p 计算；所有 residue fields 的界相同。没有把未知单层丢掉。

## 3. 连续 prime partition

令

μ=2L(κ+1)，a₀=4(κ+1)，r=[K:Q]，h_* =floor((L−1)/2)。

对 u>a₀ 定义 R(u)=min(1,dist(μ,uZ))。径向 root-count 公式给，在 p/D→u 时

ρ_p/N→R(u)。                                         (5)

例如 μ−hu∈[0,1] 时 R=μ−hu；hu−μ∈[0,1] 时 R=hu−μ；其余为1。端点处 O(1/D) 的单位数修正不影响 D³ 渐近。因为 u>a₀≥8，各长度1的 root bands 不重叠。

大素数实际贡献的上下界可写为 rD³ 乘

∫_(a₀)^(2μ) [R−1+2χ_floor(μ/u)R]du，
∫_(a₀)^(2μ) [1+χ_floor(μ/u)R]du。                    (6)

在 u>2μ 的区间，直接分母定理与 B-unit 给零贡献。

这些积分是显式有限和。对1≤h≤h_* 置

ℓ_h=μ/h−max(a₀,μ/(h+1))，
δ_h=1/(2h)+1_{μ/(h+1)≥a₀}/[2(h+1)]，
A_h=ℓ_h−δ_h。                                        (7)

则

A_h=∫_{max(a₀,μ/(h+1))}^{μ/h}R(u)du。

证明：R=1，除了上端左侧宽1/h的三角缺口，面积1/(2h)，以及下端为完整 root endpoint 时右侧宽1/(h+1)的三角缺口，面积1/[2(h+1)]。L为奇数时最末区间的下端截在 bulk 内，不含后一缺口；L为偶数时末区间下端正好a₀，仍包含完整右半缺口。κ≥1保证所有这些缺口不互相覆盖。

## 4. 小素数的独立实际清分母

因为 J≥D，n≥2J≥2D≥t，直接 chord divisibility 给所有高-pole boundary quotients 整。已审简单 pole 与有效 pole 证明因此对本新空间逐项给

C ℒ_mℒ_(2m) Ã 全整，                               (8)

C仅依赖固定 M,q，不依赖J,D；B̃始终全整。注意这里 m固定，不是旧展开扩大后的 degree。

对 p≤4(J+D)，(8) 给实际 g_p≤N[v_p(C)+v_p(ℒ_m)+v_p(ℒ_(2m))]。求和时，高于一次的 prime powers 总对数为O(√m log m)=o(D)，固定C仅贡献O(N)。由PNT，全部这些小素数对 log covol Γ̃ 的贡献至多

2r a₀ D³+o(D³)。                                    (9)

这一步包括 M-bad primes、ramified primes 和所有小 prime powers，不使用其 residue rank。只是在预算中付一个明确成本。

## 5. 完整有限位上、下预算

令 C_B(κ)=C_Hankel(κ)+C_K(κ)，其中 C_K 为已审 tensor determinant 的η=1积分。结合 (6) 上界与 (9)，得到真正覆盖全部有限位的上界

limsup D⁻³ log covol Γ̃
≤r[2μ+a₀+Σ_(h=1)^(h_*) χ_h A_h]。                   (10)

对于下界，χ_h=1 的全部已知−2层贡献为 2rΣχ_hA_h D³。其他负层贡献非负；所有可能正内容总量由实际整矩阵 B̃ 的 determinant 控制为rC_BD³+o(D³)。故

liminf D⁻³ log covol Γ̃
≥r[2Σ_(h=1)^(h_*) χ_h A_h−C_B]。                     (11)

(10)和(11)均为同一新最大可积格 Γ̃ 的真实界。它们不需要已知 Ξ_q 是否为零。零 residue 方向 χ_h=0 被明确保留，不能替换成 generic nonzero。

## 6. 与同一新矩阵的全部嵌入预算

新 Jacobi/norm 稿给 designated Ξ_q=0、signed localization 与 η_new<1 时

limsup D⁻³ log|Norm(det Ã)|
≤C_new(κ,q)+(r−1)C_B(κ)，
C_new=(2κ−1)log S_q+log V̄−log4。

因此一条完全明确但尚未证明可行的充分预算为

r[2μ+a₀+Σχ_hA_h]+C_new+(r−1)C_B<0。                 (12)

此处没有遗漏窗口外有限位，也没有把 (11) 的下界拿来替代 (10)。本稿的主要改进是全大素数 actual top identity (2)、精确 prime partition (7)、包括小素数的真实上界 (10)及保留零方向的下界 (11)。仍未确定实际单层的 rank，故这些上下界不一定接近。

## 阅读导航

[独立审读与准确范围](BROWN_HOMOGENIZED_FULL_PRIME_BUDGET_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#10-r31新辅助族与完整预算边界)。
