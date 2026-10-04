# 全剩余类的真实第一顶部：Frobenius 共轭与固定例外

2026-10-04。沿用 ALL_RESIDUE_PRIME_BAND_EXTENSION_ZH.md。这里 R 指只消去 p²D 的 leading unit 后的 scaled top p²T；尚未消掉其它 radical。其 residue 不是最终 Schur residue，深层回馈须继续保留。

记 α_n=U_(n−1)(z/2)，α₀=0，α₁=1，α_(n+1)=zα_n−α_(n−1)。z=±√3 时 α 周期12，α_(n+6)=−α_n。对 p>3，

ε=α_p=χ₄(p)，χ=χ₁₂(p)，α_(p+1)−α_(p−1)=χz。

两个嵌入的 α_p 相同。设 c=1/4、D_e=Q_(χz)(c)。

## 1. 中央 ring 的逆系数

在 F_(p^f)[t]/(t^p−c) 中，Q_z 的逆 v(t)=Σ_(n=0)^(p−1)v_n t^n 满足

v_n=[(1+cα_(p−1))α_(n+1)−cα_pα_n]/D_e。           (1)

证明：令 S=Σα_(n+1)t^n、T=Σα_n t^n。直接 recurrence 给

QS≡1−cα_(p+1)+cα_p t，
QT≡−cα_p+(1+cα_(p−1))t。

由 α_p²−α_(p−1)α_(p+1)=1，两个系数的 determinant 为

1−c(α_(p+1)−α_(p−1))+c²=Q_(χz)(c)。

求解常数1、一次项0即得(1)。这明确保留惯性 Frobenius z↦−z，不能统一替成 Q_z(c)。

中央 chain 的 d=12|j|≤R+1，leading Y 在 n=p−d−A。其 inverse pairing 恰是 v_n：加权 ring pairing 下 Q⁻¹ 是 Y 的响应。因 d 为12倍数，A1 时(1)的 numerator 为 ε；A7 时为 −ε。中央原顶部的 p² residue 为0，故 R 的对应对链值分别为

−ε/Q_(χz)(c)（A1）， +ε/Q_(χz)(c)（A7）。           (2)

## 2. 非中央 head 与原顶部互补

boundary pair 的原 monomial exponents u,v 都为12倍数。令 F_s=Σ_(n≥0)α_(n+1)/(n+s)、G_s=Σ_(n≥0)α_(n+1)/(n+s)²，只用其相减后的有限恒等式，不以未收敛表达计算：

u≠v 时 moment 的代数部分为相应 α/m 有限和除以 u−v；u=v 时为固定常数减去

Σ_(m=A)^(A+u−1) α_(m−A+1)/m²。

p∤(u−v)，因为其除12后的绝对值≤2k<p。故 p²顶部 residue 只在相反 boundary pair j,−j 上可能非零。该 pair 的 u=v=d≤L，有限和中至多有 m=p，没有2p，于是 residue 为

−α_(p−A+1)·1_(d≥p−A+1)。                         (3)

另一方面，非中央 head 若非空，其末 coordinate 为 c₁=p−d−A，inverse 末对角是 α_(c₁+1)=α_(p−A+1)。Y只位于这个末 coordinate；tail没有 Y。故单位 Schur 减项为

−α_(p−A+1)·1_(d≤p−A)。                           (4)

(3)(4)恰互补。所以全部非中央对链值统一为

−ε（A1），+ε（A7）。                              (5)

这一步保留原 B⁰，没有只计算 −EᵀD⁻¹E。

## 3. 两 source 的共同顶部

以常用混合符号 q₁>0、q₅<0 为例，源分别为 (A1,z) 与 (A7,−z)，整权 q₁、−q₅。第一 scaled joint top 是对链 anti-diagonal，其中央系数为

−16ε[q₁/(17−4χz)+q₅/(17+4χz)]
=−(16ε/241)[17(q₁+q₅)+4χz(q₁−q₅)]，              (6)

非中央系数为 −ε(q₁+q₅)。其他既定符号按 ε_i 的源选择同理。

若 q₁+q₅≠0，且 p 不除固定整数

(q₁+q₅)·[289(q₁+q₅)²−48(q₁−q₅)²]，

则该第一顶部 R 在每个 𝔭|p 处为单位（2、241已另排）。括号中的 norm 对非零有理 q 不会等于0，因为48/289不是有理平方。此例外只依赖固定 q，不依赖 k或p。

## 4. 使用边界

消后续 h=1 单位块只给 R 增加含p的项，所以不改以上 residue。但 h≥2 的深层可能给 order0或更低的真实回馈，尤其第二 boundary map不为零时必须保留。不能从本稿的 R-unit直接断言最终 v_p b=−2s。

它可以用于精确 matrix-determinant-lemma / 小 bordered pairing 接口；所有 remaining H、cross和原顶部的实际修正都仍需出现。本稿不声称最终辅助数分母已降低到解析门槛。
