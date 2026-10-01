# Balanced-pole 新 family 的实际全 rank 双层窗口与 localization 成本

2026-10-01。已独立审读通过。依赖同目录 `BROWN_BALANCED_POLE_AUXILIARY_FAMILY_ZH.md` 的新整数多项式 Gram。这里只应用已审原 scalar residue 恒等式，不移植旧 full-grid 的矩阵秩或窗口。

## 1. 标量输入与新 entries 的确切范围

令 D 为偶数、4J≥D，K₀≥0。新 entry 是

Ã_(ij,kl)=A_q(R^(2K₀J)V^n(1−R)^d)，
n=2J+j+l，d=2n+i+k−D≥0。

展开 (1−R)^d 后，每个原 scalar term 是 A_q(h,n)，其中 h=2K₀J+u、0≤u≤d。因此

t=2n≤4(J+D)，
m=Ln+h 满足 m₀≤m≤m₁，
m₀=2(L+K₀)J，m₁=2(L+K₀+2)J+(2L+5)D。                 (1)

对原同一 q，沿用已审 c_H(q)=Σθqθνθ Σ_(j=0)^(H−1)μ_j(Xθ)。其首个非零 H 满足 1≤H≤[K:Q]。原 scalar leading residue 恒等式为

p²A_q(h,n)≡−ν_p binom(2n,n)binom(m,2n)
                   σ_p(c_floor(m/p)(q)) mod𝔭，          (2)

适用条件是 good p、2n<p、p²>2m+2；这里使用的是原 scalar family 的实际 residue，不对实 period 作 p-adic 共轭。

## 2. 新的 full-rank double-pole 窗口

固定 H≥1、c_H(q)≠0。除该固定代数数的 denominator/norm 坏素数外，取

m₁/(H+1)<p≤m₀/H，p>4(J+D)，p²>2m₁+2。                  (3)

则所有展开项同时满足 floor(m/p)=H。置

γ_(H,p)=−ν_pσ_p(c_H(q))，

它在每个 𝔭|p 为单位。对 (2) 作原整数有限差分，即得完整矩阵同余

p²Ã≡γ_(H,p) B̃ mod𝔭。                                 (4)

没有丢掉展开中的整数 binomial 系数，也没有将不同 Frobenius block 的 c_H 强行合并；(3) 正是保证它们相同的条件。

由新 family 已证明的 det B̃=±H_(D+1)(2J)^(D+1)，以及 p>4(J+D)>4J+2D，B̃ 是单位矩阵。因此

**对 (3) 中的每个 𝔭|p，原新 stack [Ã;B̃] 的 N 个 Smith 指数全部恰为 −2。**  (5)

证明：p²Ã 的 reduction 可逆，故 Ã=p⁻²U、U∈GL_N(O_𝔭)。其 row lattice 已经是 p⁻²O_𝔭^N；额外整矩阵 B̃ 的 rows 包含于该格，不能改变它。

## 3. 显式 D³ 成本与固定 K₀ 的量词

固定 M,q,K₀,H，并令偶数 D→∞、J/D→κ≥1/4。定义

b=2(L+K₀)κ/H，
a=max{[2(L+K₀+2)κ+2L+5]/(H+1), 4(κ+1)}。

若 b>a，则 (3) 是 asymptotically nonempty 的线性 prime 区间。p²>2m₁+2 对充分大 D 自动成立。PNT 给该窗口的全部 −2 层质量

Σ_(p in (3)) Σ_(𝔭|p) 2N log N𝔭
 =2[K:Q](b−a)D³+o(D³)。                                (6)

固定 M,q,κ，令可选 localization 常数 K₀ 增大时，第一项最终主导 a，故

b−a=2κ K₀/[H(H+1)]+O_(M,H,κ)(1)。                      (7)

这是每个 K₀ 先固定、再作 D→∞ 的渐近；不是把 K₀ 随 D 变化后仍沿用相同误差。

## 4. 对最大 fractional lattice 的全局净下界

令 Γ̃={x∈K^N:Ãx,B̃x∈O_K^N}，以 O_K^N 的 covolume 为 1 归一化。其对数相对 covolume 为

log covol(Γ̃)=−Σ_𝔭Σ_i λ_i(S̃,𝔭)log N𝔭。

其它 primes 的负层只能增加此值；全部 positive layers 的总量由新 period determinant 控制：≤[K:Q]log|det B̃|。因此 (6) 与前稿的 C_Hankel(κ) 给

log covol(Γ̃)
 ≥[K:Q]{2(b−a)−C_Hankel(κ)}D³+o(D³)。                  (8)

这里 C_Hankel 是前稿式(8) 的显式 central-binomial Hankel 常数；为避免与方向常数 c_H 混淆改写了下标。

于是新 family 即使拥有完整显式的 B̃ 和完全可控的正内容，仍有随 K₀ 线性增长的真实 denominator 成本。这不是粗 row-clearing 的虚增；(5) 给实际 Smith 指数，(8) 已扣除全部可能正内容的显式上界。

结论并非新 family 全部参数都失败，也没有给主猜想结论。它排除了“把 K₀ 的强 localization 当成免费，并用 B̃ 的单位性忽略 denominator”的 shortcut。下一步需在有限、明确的 K₀、κ 下重新证明所有嵌入的实际 determinant/capacity 不等式。

## 阅读导航

[独立审读与准确范围](BROWN_BALANCED_POLE_ACTUAL_ARITHMETIC_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#8-r29整滤波有限行与新辅助族)。
