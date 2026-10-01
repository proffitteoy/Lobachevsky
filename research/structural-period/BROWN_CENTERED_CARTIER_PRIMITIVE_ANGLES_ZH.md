# 实际第一 Schur 层的中心 Cartier 化简与本原角范围核查

2026-10-01。已通过独立审读，审读范围见共同审读及前置恒等式审读补充。本文不宣称已经求出 growing-D 的秩或正 Smith 内容。

## 1. 可直接用于全部 actual low entries 的恒等式

沿用 `BROWN_VERIFIED_PEARSON_A1_PREREQUISITES_ZH.md` 的窗口、记号与实际矩阵。令 p 为奇的 good prime，e=(p−1)/2，

αθ=2−ζ−ζ⁻¹，βθ=1−αθ/4，Rθ(v)=βθ+αθ(v−1/2)²。

在任意特征 p 的剩余域内，若 f(R) 为次数至多 p−1 的多项式，则

[v^(p−1)] f(Rθ(v)) = αθ^e [x^e] f(βθ+x).                 (1)

这不需要 αθ 或 βθ 落在 F_p；不可无条件把 αθ^e 写成 ±1。

证明：对任意 g(v) 次数至多 2p−2，系数 [v^(p−1)] 在任意平移 v→v+c 下不变。因为高于 p−1 的项可能贡献的系数为 binom(j,p−1)，而 p≤j≤2p−2 时 Lucas 定理给该数模 p 为零。低于 p−1 的项当然不能贡献。平移至 v−1/2 后，只需从 f(β+αu²) 取 u^(2e)，得到 (1)。次数界是必要假设，不能遗漏后将其用于任意多项式。

对 low entry，h*=p−an、1≤s≤r≤h*，由 deg Pθ≤a 得

deg_R(R^(h*−s)Pθ(R)^n) ≤ p−s ≤ p−1。

所以原完整 forcing 精确等于

F_s = Σθ qθ νθ αθ^e [x^e](βθ+x)^(h*−s) Pθ(βθ+x)^n.    (2)

因此实际边界 correction 可无损改写为

𝓕_q(h,n) = a_r/2 Σθ qθ νθ αθ^e [x^e] Pθ(βθ+x)^n
             · Σ_(k=0)^(r−1) (−1)^k binom(t,k)(βθ+x)^(h*−1−k),  (3)

a_r=(−1)^(r−1)(r−1)!(t−r)!/t!，t=2n。

(3) 保留原 γ_p K′₀ 和全部边界项；它不是只使用 forcing 的 rank 来估计其逆像。将 (3) 与 γ_p K′₀ 相加，仍应限制到实际 saturated radical Z，才得到 A₁。

## 2. 严格本原角检查：L=4 对应 M=8，不是 π/2 弦

原 family 固定 L=M/gcd(M,2)，角 θ=2πa/M，a 遍本原上半圆角。因此 L=4 时 M=8，实际角为 π/4、3π/4。θ=π/2 是 M=4 的角，其原 L 是 2；把它与 L=4 配用会换 family。

对实际 M=8 的两个角，令 c=cosθ，ρ=(1+c)/(1−c)=cot²(θ/2)。直接展开原弦式

Vθ(v)=−(z(v)^4−w(v)^4)²/[αθ²v²(1−v)²]

得到

Pθ(R)=4(R−ρ)²，ρ=3±2√2，β=(2±√2)/4。              (4)

可从 z=1+(ζ−1)v、w=1+(ζ⁻¹−1)v 逐项核对；ζ⁴=−1，而不是 +1。于是 (2) 在这一真正参数族中成为

F_s=Σθ qθ νθ αθ^e 4^n [x^e]
      (βθ+x)^(p−2n−s)(βθ−ρθ+x)^(2n).                (5)

这已经是两个显式二项式幂的 coefficient，适合 growing-D 的符号研究。其 R-degree 为 p−s，一般不会因次数小于 e 而消失。

相反，非本原的 L=4、θ=π/2 toy chord 满足 P(R)=16(2R−1)。其低阶 Cartier 支撑消失及相应 cancellation 不能移植到 (5)。本稿不把该 toy model 当作原猜想的进展。

## 3. 能与不能推出的结论

(1)–(5) 是所有允许 D,J,p 的精确代数恒等式，改进的是实际 first-Bockstein 的计算表达，不是有限参数表。它们没有自动推出 ZᵗUZ 非退化，也没有提供其全参数 rank profile。原困难明确剩下：对 (3) 的边界项与 γ_p K′₀ 的和，在原 radical 上控制有限域 cancellation；即使得到了该 rank，零空间上的后续 Schur 仍关系到正 Smith 内容。

特别，低 rank forcing、系数逐项非零、实正定性、以及非本原 toy family 的 cancellation，都不能替代这一判断。

## 阅读导航

[独立审读与准确范围](BROWN_ANOMALOUS_CENTERED_INDEPENDENT_REVIEW_ZH.md)；[本轮当前结论](ACTIVE_PROOF_MAP_ZH.md#7-r28实际算术接口与完整三段词分类)。
