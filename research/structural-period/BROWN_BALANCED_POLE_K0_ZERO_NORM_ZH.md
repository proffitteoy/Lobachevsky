# K₀=0 balanced-pole family 的全部嵌入 mixed bound

2026-10-01。已独立审读通过。沿用 even D、4J≥D 的 balanced-pole 整数多项式 Gram，明确取 K₀=0。本稿不在含 logK₀ 的旧式中代 K₀=0，而独立估计。

## 1. 几何常数与 period Hankel 的强化逆界

令 S=maxθ ess sup W。由 exact chord-max 公式，0<S<4。令 V̄=max(1,maxθ ess sup V)。选择固定实数

S<a<b<4，ℓ=b−a，T_ab=max{1,(1+a)/ℓ}，C_ab=64T_ab²。

H=[binom(2(2J+j+l),2J+j+l)] 是 z^(2J)dμ(z) 的 monomial Gram，dμ=dz/[πsqrt(z(4−z))]。在 [a,b] 上其 density≥a^(2J)/(2π)。将 shifted Legendre 基从 [0,1] 仿射搬到 [a,b]，利用其 monomial coefficient ℓ¹ bound，得到

||H^−1||₂≤(2π/ℓ)(D+1)³(2D+1) C_ab^D a^(−2J)。          (1)

这保留了关键的 a^(−2J)，而不是使用与 J 无关的较粗逆界。

整数 Toeplitz 分解给新 B̃ 的 inverse coefficient

(H^−1)_(jl) binom(2LJ+L(j+l)+r−1,r)，0≤r≤D。

所以 J/D→κ≥1/4 时

limsup ||B̃^−1||₂^(1/D)
 ≤C_ab e[2Lκ+2L+1] a^(−2κ)。                            (2)

所有多项式 D 因子和固定常数在该 root limit 中消失；没有忽略整数变基的解析成本。

## 2. 全部独立几何嵌入的 operator norm

对每个 σ，G̃_σ 是已定义的独立实几何矩阵，base signed measure total variation 为固定 Cσ。权重满足

W^(2J)X^(−D)=W^(2J−D/2)V^(D/2)
 ≤S^(2J−D/2)V̄^(D/2)。

而 |X^iW^j|≤max(1,S)^D。由 absolute-measure Gram 控制，

||G̃_σ||₂≤Cσ N S^(2J−D/2)V̄^(D/2) max(1,S)^(2D)。       (3)

因此定义完全显式的

η₀(κ)=C_ab e[2Lκ+2L+1] ·V̄^(1/2)S^(−1/2)
       ·max(1,S)² (S/a)^(2κ)。                          (4)

若 η₀<1，则全部 σ 上 ||B̃^−1G̃_σ||₂ 随 D 指数趋零。因 S/a<1，固定 M,a,b 后，足够大的固定 κ 一定满足 (4)。这是有限 κ 的可计算充分条件，不是 K₀→∞ 的结论。

## 3. 目标 determinant 的 Chebyshev 上界

对指定 q，令 S_q 为其实际支持角中的最大 W-supremum，0<S_q≤S。仍以 V̄ 上界 V。用 monic Chebyshev 多项式分别替换 X^i 和 W^j，区间为 [0,1] 与 [0,S_q]。这一变换在 X,W 的矩形 polynomial space 中是 determinant 1 的三角变换，仅用于 determinant 的解析估计，不更换定义算术格的原整数基。

degree i≥1 的 monic Chebyshev 在 [0,1] 上 sup=2·4^(−i)，degree j≥1 在 [0,S_q] 上 sup=2(S_q/4)^j。应用 absolute-measure Gram 与 Hadamard，得到

limsup D^(−3)log|det G̃_q|
 ≤C₀(κ,q):=(2κ+1/2)log S_q +(1/2)log V̄−log16。         (5)

推导中权重贡献 (2κ−1/2)logS_q+(1/2)logV̄；两个 monic polynomial 家族贡献 logS_q−log16。degree 0 的例外及每个 basis 的固定因子只贡献 O(D²)。

## 4. 其它嵌入与原全 norm

若 (4) 成立，则对每个非目标嵌入，

σ(Ã)=B̃(B̃^−1G̃_σ−Ξ_(q,σ)I)

给

log|det σ(Ã)|≤log|det B̃|+O_(M,q)(D²)。                 (6)

这仅用固定实数 |Ξ_(q,σ)|+1 作上界，没有将指定 Ξ_q=0 共轭到其它嵌入。若某个其它 Ξ_(q,σ)=0，同一上界仍有效。

在指定嵌入假设 Ξ_q=0，并取满足 signed localization 的 κ，使 det Ã≠0，(5)、(6) 得

limsup D^(−3)log|Norm det Ã|
 ≤C₀(κ,q)+([K:Q]−1)C_Hankel(κ)。                        (7)

等价地对 normalized matrix ÃB̃^−1，

limsup D^(−3)log|Norm det(ÃB̃^−1)|
 ≤C₀(κ,q)−C_Hankel(κ)。                                 (8)

(8) 没有免费去掉 detB：相应整数条件格也必须同步改为 B̃Γ̃，其 covolume 正好乘 |Norm detB̃|。所以它只是同一算术量的精确重写。

## 5. 当前尚缺的实际算术输入

新 family 的 period lattice、完整整数 Toeplitz 等价、大 prime 无正内容及 all-embedding 上界现均明确。仍缺同一 Γ̃ 的足够好的 covolume 上界，以判断

[同一 covolume 上界常数]+C₀(κ,q)+([K:Q]−1)C_Hankel(κ)<0

是否在某个合法有限 κ 成立。原 actual double-pole 窗口是一个必须支付的下界，不可拿它代替上述需要的上界。本文没有断言有可行 κ，也没有宣布全 family 失败。

## 阅读导航

[独立审读与准确范围](BROWN_BALANCED_POLE_K0_ZERO_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#8-r29整滤波有限行与新辅助族)。
