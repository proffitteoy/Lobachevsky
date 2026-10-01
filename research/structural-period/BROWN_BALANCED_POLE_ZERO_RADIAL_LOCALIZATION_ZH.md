# Balanced-pole 可取 K₀=0：原角上 W 的精确最大值

2026-10-01。已独立审读通过；不修改已冻结 family。本文只改进其 signed localization 输入：不需要额外径向 R^(K₀J) 来分离原角。因此后续有限参数算术应优先检查 K₀=0，而不是以 K₀→∞ 获得分离。

## 1. 原实际角与 exact extremum

固定 L≥2，原角满足 θ=mπ/L、1≤m≤L−1。原 M 的两种情形均如此：M 偶时 m=a；M 奇时 m=2a。置 W=4H_L²，H_L=Im z^L。则

Sθ:=max_(Δθ)W
 =4·cos(θ/2)^(2L)
     /cos((Lθ−π)/(2(L−1)))^(2L−2)。                     (1)

证明：H_L 是调和多项式，H_L 与 −H_L 的极大值均在 triangle 边界。两条射线边的值为 0，所以只需弦边。令 z=r exp(iϕ)，0≤ϕ≤θ，弦上

r=cos(θ/2)/cos(ϕ−θ/2)。

记 u=ϕ−θ/2。对 H_L=r^L sin(Lϕ) 求导，内部临界点满足

cos(Lϕ)+tan(u)sin(Lϕ)=0，
即 cos((L−1)ϕ+θ/2)=0。

所有临界点恰为

ϕ_k=[(π−θ)/2+kπ]/(L−1)，k=0,…,m−1。

在这些点 |sin(Lϕ_k)|=cos(u_k)，故

|H_L|=cos(θ/2)^L/cos(u_k)^(L−1)。

u_k 从 −(m−1)π/[2(L−1)] 到其相反数等间距排列；最大的 |u_k| 在两个端点 k=0,m−1（m=1 时它们是同一点）。所以取得 (1)。弦的原端点 H_L=0，不会漏掉更大的端点值。

## 2. 原本原角严格排序，无额外径向 shift

把 (1) 的右边视为 θ∈[π/L,π) 的连续函数。其 logarithmic derivative 为

L{tan((Lθ−π)/(2(L−1)))−tan(θ/2)}<0，                   (2)

因为 0≤(Lθ−π)/(2(L−1))<θ/2<π/2。

因此在全部原本原角上，θ 越小，W 的 maximum 越大，而且严格。最大值附近可选内部 regular points，故 essential supremum 与此 maximum 相同。

## 3. 对新辅助 family 的直接后果和范围

在 `BROWN_BALANCED_POLE_AUXILIARY_FAMILY_ZH.md` 中直接取 K₀=0。对同一非零 q，其第一个非零角的 W-supremum 已经唯一最大。原稿 §6 的 positive rectangle 与 signed domination 证明因此原样适用，仍明确支付 X^(−D)：

W^(2J)X^(−D)=W^(2J−D/2)V^(D/2)，4J≥D。

所以偶数 D、J=κD+O(1) 且 κ 充分大时，新 G̃_q 定号，所有 entries 仍是原同一 period 的整数多项式 Gram。完整 period determinant、整数 Toeplitz 等价和 prime-unit 阈值均仍有效：

B̃ ~ I_(D+1)⊗H_(D+1)(2J)，
p>4J+2D ⇒ B̃ 为 p-unit。

不能把正 K₀ 源稿中含 logK₀ 或 K₀^负次幂的 norm bounds 在 K₀=0 处直接代入。K₀=0 的实际 denominator 与全部嵌入 capacity 仍须单独核算；本结论不证明该新 family 的最终不等式成立。

## 阅读导航

[独立审读与准确范围](BROWN_BALANCED_POLE_K0_ZERO_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#8-r29整滤波有限行与新辅助族)。
