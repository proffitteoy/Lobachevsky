# Combined cofactor module：精确 quotient map 与实际 Frobenius 障碍

2026-10-01。已独立审读通过。沿用 BIVARIATE_BILINEAR_HILBERT_BLOCK 的实际 matrix，F=Φ_M，Q=Q_q，D² radical，E={1,x^(Mℓ),y^(Mℓ):1≤ℓ≤K₀}，k=2K₀+1。全程同一 q；不假设 τ 非零。

## 1. Exact map：何种 cancellation 才真正需要证明

记 Z=VC⁻¹，S=A_E−ZU_q，Λ₀=O^k+ZO^(D²)，Λ=Λ₀+SO^k。则有精确 finite-module equality

Λ/Λ₀ = image[ O^k → K^k/Λ₀,
               a ↦ A_E a−Z U_q a mod Λ₀ ].         (1)

因此 O^k+ZO 与 O^k+SO+ZO 之间不存在自动相等。把 U_q 的 polynomial coefficient vector 写入 full tensor-Hilbert ambient space，只证明 C⁻¹U_q 的 P-block denominator statement；S 的剩余 pairing 为 eᵗH_low C⁻¹H_low·coeff(Qe)。它不是 H·B 的 ordinary bordered minor，因为对应 bottom row 需 e/F 的 moments，而不是 integer polynomial row。以下给实际 family 的 all-prime specialization，精确计算 (1)。

## 2. D=p 时的 full Frobenius algebra

取 rational prime p，令 D=p，要求

p>max(M,d+1)，2MK₀<p，p 不除固定 coefficient/conductor denominators 及 4^M−1，F(1/4)≠0 mod p。 (2)

在每个 p 上的 prime ideal residue field κ 中定义

𝒜=κ[x,y]/(x^p−1/2,y^p−1/2)，
ℓ(f)=[x^(p−1)y^(p−1)] f 的 canonical remainder。

对所有 monomials 出现于 F u_i u_j、e_a u_j、Q u_i e_a 中，each coordinate degree <3p−1。ordinary moment 的 p-residue为

p∫₀¹ t^n dt mod p =1 (n=p−1)，1/2 (n=2p−1)，0 otherwise。

因此严格有

p²C mod p=(ℓ(F u_i u_j))，
p²V mod p=(ℓ(e_a u_j))，
p²U_q mod p=(ℓ(Q u_i e_a))。                      (3)

ℓ 的 unweighted pairing nondegenerate：在 monomial basis 是 anti-diagonal unit pairing；wrap 后 exponent<p−1，不贡献 top coefficient。F(xy)^p=F(1/4)，故 (2) 使 F 为 𝒜 的 unit。于是 p²C integral unimodular，Z=VC⁻¹ integral at p；特别 Λ₀,p=O_p^k。

由 (3) 精确识别投影方程在 𝒜 中的解为 e_a/F。故

p² ZU_q mod p=(ℓ(Q e_a e_b/F))。                  (4)

A_E 是 cutoff≤2MK₀ 的 finite harmonic partial sums；由 (2) p-integral，所以 p²A_E mod p=0。

## 3. τ 的精确值与实际 full-rank new layer

令 c=1/4，取 κ[u]/(u^p−c) 中的 canonical remainder

r_q(u)=Q(u)/F(u)，τ_p(q)=[u^(p−1)]r_q(u)。

因为 Q/F=A_q(u)/(1−u^M)，deg A_q≤M−2，r_q 的 coefficients 在所需 high-index range 按 M 周期。具体 (1−u^M)r_q=A_q mod(u^p−c)；degrees≥M 的 coefficient relation 为 r_j=r_(j−M)。

e_a e_b 的 weight difference 绝对值<p；要对 ℓ 有贡献，该 difference 必须 0。对 opposite weights ±Mℓ，product=u^(Mℓ)，所需 coefficient r_(p−1−Mℓ)=τ_p。于是

p²S mod p=−τ_p(q)P_k。                            (5)

若 τ_p(q)≠0，p²S unimodular，所以

Λ_p=p⁻²O_p^k，Λ₀,p=O_p^k。                       (6)

这是实际 combined module 新增的完整 two-layer cost，不是分别估计 S、ZU_q 产生的假 cost。若 τ_p=0，(5) 只给 top layer 消失；不推断 next layer 或 Λ_p。

τ 可由固定 M 的有限数据计算，不需 size-p inverse。写 A_q=Σ_(a=0)^(M−2) A_a u^a。对 a 令 h_a∈{1,…,M−1} 满足 h_a p≡a+1 mod M。则

τ_p(q)= [Σ_a A_a c^(h_a−1)]/(1−c^M) mod p，       (7)

只排除 denominator 1−c^M 的固定 primes。证明：在 quotient 中
(1−u^M)⁻¹=Σ_(j=0)^(p−1)u^(Mj)/(1−c^M)，
唯一给 u^(p−1) 的 term 满足 a+Mj=(p−1)+(h_a−1)p。

因此每个 p mod M class 对应一个固定 algebraic linear form in original q，其零方向必须保留。式 (7) 还可写为 ν_p σ_p(R_q(c))，用原 sine coefficient 的 weighted equivariance；这里 σ 只作用于 algebraic rational-function value R_q(c)，绝不 conjugate numerical period relation。

## 4. 无需数值扫描的实际 noncancellation example

M=3，Q=1，F=1+u+u²，唯一原 direction q=1。对每个 p>7，(2) 中 F(c)=21/16 非零。由 (7)，

τ_p=+16/21 若 p≡1 mod3，
τ_p=−16/21 若 p≡2 mod3。

所以对所有 p>7、D=p、6K₀<p，(6) 精确成立。integer polynomial coordinates 与 integer full Hilbert inverse 并不推出 combined module 的 cross denominators 全部消失。

## 5. 精确范围及仍缺的全局结果

(3)–(7) 对任意原 q 和全部满足 (2) 的 primes 成立，τ zeros explicit；example 只反驳 automatic unimodular cancellation，M=3 的正 period 当然不是 hypothetical original relation。

在 D=p 一条 diagonal 上，若 τ_p(q) 在每个 prime ideal over p 都非零，则实际新增 finite-place cost 为 2kr log p（所有 primes over p，含 residual degrees；排除 ramification），若 k=Θ(D) 仅 O(D logD)。所以它本身不阻碍 D² exterior-error budget。要得 global obstruction 或 winning upper，仍需同一个固定 D 的正密度 moving-prime band 的完整 combined-module profile。不能把 D=p 的 identity 擅自扩展到 D/p≠1，也不能把 (7) 的 algebraic zero directions 丢掉。

## 阅读导航

[独立审读与准确范围](BROWN_BIVARIATE_COMBINED_MODULE_FROBENIUS_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#15-r36实际frobenius层字段门槛与条件carry递归)。
