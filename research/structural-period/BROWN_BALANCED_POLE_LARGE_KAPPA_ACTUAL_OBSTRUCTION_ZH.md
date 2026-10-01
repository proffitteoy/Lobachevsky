# 某些实际 q 的大 κ 真正乘积下界

2026-10-01。已独立审读通过。K₀=0。本稿仅给一个明确条件下的大 κ 排除结论；既不排除所有 q，也不排除剩余 finite κ。

## 1. 量词与条件

固定原 M、同一非零 q、实圆分域 K，r=[K:Q]，L≥2。设已审实际 scalar residue 的 c_H(q)≠0，H≥1，且 L>2H。令 z 为全部 r 个实嵌入中 Ξσ=0 的个数。若研究 designated relation Ξ_q=0，则1≤z≤r；本文不假设其余嵌入 period 非零。

以下充分条件给实际辅助乘积在大 κ 的下界：

r(L−2H)/[H(H+1)] > z(1+log L)。                       (1)

若只知道 z≤r，则较强但与未知 z 无关的条件为

(L−2H)/[H(H+1)] >1+log L。                            (2)

例如 H=1、L≥10 时 (2) 成立（函数 (L−2)/2−1−logL 在 L≥10 严格增长，L=10 已正）。这是解析参数例，不是固定 D 数值证书。它要求实际 c₁(q)≠0，不能据此处理 c₁(q)=0 的方向。

## 2. 零 period 嵌入的匹配 determinant 下界

对每个 Ξσ=0 的嵌入，令 Sσ 为该实际 signed measure 中第一个非零角的 W 最大值，它严格大于其余支撑角的最大值。选固定 sσ<Sσ，且大于全部其余支撑角最大值。在其唯一主导三角形内，可取一个 regular (X,W) 矩形 Rσ=[a,b]×[c,d]，满足 W≥sσ、0<X<1，pushforward signed density 的符号恒定、绝对值≥cσ>0。矩形选定后不随 D,J 改变。

对 p(X,W)=Σ_(i,j≤D)u_(i,j)X^iW^j，矩形正贡献≥cσ sσ^(2J)∫_Rσ p²。其它符号的贡献由其较小的 W-supremum、已审恒等式 W^(2J)X^(−D)=W^(2J−D/2)V^(D/2)，以及固定矩形多项式 norm comparison 控制。后者的成本为 exp(CσD)；故对所有充分大的固定 κ，J/D→κ 时负贡献≤主导矩形贡献的一半。于是 Loewner 意义下

±G̃σ ≥ (cσ/2)sσ^(2J) H_Rσ，

H_Rσ 是矩形上 X^iW^j 的未加权 Gram。

设两边长为 uσ=b−a、vσ=d−c。H_Rσ=H_X⊗H_W。区间矩 Gram 的平移为 determinant-one triangular 变换、缩放给 detH_X=uσ^((D+1)²)detHilbert_(D+1)，W 同理。Cauchy determinant 公式及 Stirling 给 logdetHilbert_s=−(log4)s²+o(s²)。因此

liminf_(D→∞) D⁻³ log|det G̃σ|
≥2κ log sσ+log(uσvσ)−log16。                         (3)

这是真实 determinant 下界，不是先前 Hadamard 上界的倒用。

## 3. 非零 period 嵌入

已审 η₀(κ)<1 对所有充分大的 κ 成立，故 B̃⁻¹G̃σ→0。若 Ξσ≠0，

Ãσ=B̃(B̃⁻¹G̃σ−ΞσI)，
log|det Ãσ|=log|det B̃|+O(N)，

所以 D⁻³ log|det Ãσ|→C_Hankel(κ)。若 Ξσ=0，则 Ãσ=G̃σ，使用 (3)。这一区分没有对未知 period relation 作代数共轭。

## 4. 与实际负层下界合并

已审 actual double-pole window 在 K₀=0 时

b=2Lκ/H，a=max{[2(L+2)κ+2L+5]/(H+1),4(κ+1)}。

当 L>2H 且 κ 充分大时第一项主导 a，且

b−a=2(L−2H)κ/[H(H+1)]−(2L+5)/(H+1)。

已审真实 Γ 下界为 r{2(b−a)−C_Hankel}。结合 §§2–3 得

liminf D⁻³ log{covol(Γ̃)·|Norm(det Ã)|}
≥2r(b−a)−z C_Hankel(κ)+2κΣ_(Ξσ=0)log sσ−C，          (4)

C 为固定矩形常数之和，与 κ 无关。这里矩形与 sσ 在 κ 之前固定。

由 H 的 diagonal Hadamard，C_Hankel(κ)≤(2κ+1)log4。已证原角最小值满足 Sσ≥4e⁻²/L²，因此可以固定 sσ 足够接近 Sσ，使 (4) 关于 κ 的线性系数任意接近以下下界：

4r(L−2H)/[H(H+1)]−4z(1+log L)。                       (5)

若 (1) 严格成立，选择这些固定 sσ 后该系数为正。于是存在 κ₀，所有固定 κ≥κ₀（并满足 reviewed localization/window 阈值）均使 (4)>0。故实际乘积随 D 以 exp(cκD³) 增长，不可能给目标的“小于1”整数范数矛盾。

## 5. 范围

本结论真正使用实际 Γ 下界和实际 determinant 下界。因此它是 (1) 范围内该 balanced auxiliary product 的大 κ 障碍，而不只是某个上界证书失败。它不证明 Ξ_q 非零或为零；不处理 L≤2H；不处理 (1) 不成立；也不排除 κ<κ₀ 的有限范围。继续研究这些范围仍须实际 arithmetic cancellation 或更强 capacity。

## 阅读导航

[独立审读与准确范围](BROWN_BALANCED_POLE_LARGE_KAPPA_ACTUAL_OBSTRUCTION_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#9-r30精确局部分母与新矩阵边界)。
