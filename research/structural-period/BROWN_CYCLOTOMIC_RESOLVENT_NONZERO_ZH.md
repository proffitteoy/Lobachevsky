# Rational resolvent at 1/4：原 q 的无例外 algebraic nonvanishing

2026-10-01。已独立审读通过。M≥3，ζ=e^(2πi/M)，a 遍历 primitive upper representatives，ν_a=(ζ^a−ζ^(−a))/(ζ−ζ⁻¹)。令

R_q(u)=Σ_a q_a ν_a/[(1−ζ^a u)(1−ζ^(−a)u)]，q∈Q^r。

## Theorem

R_q(1/4)=0 当且仅当 q=0。等价地，所有 ν_a/[(1−ζ^a/4)(1−ζ^(−a)/4)] 构成 real cyclotomic field K 的 Q-basis。

## 1. 一个 fixed primitive prime

取 ℓ 为 4^M−1 的 primitive prime divisor，故 ord_ℓ(4)=M，ℓ≡1 mod M，ℓ∤M，且 ℓ>5。存在性可直接用 Bang–Zsigmondy（base 4，M≥3 没有 exceptional pair）。

也可只使用 primary source 的 elementary cyclotomic lemma：Glasby–Lübeck–Niemeyer–Praeger, “Primitive prime divisors and the n-th cyclotomic polynomial”, arXiv:1504.02598, Lemma 7(b)，说明 M>2 时 Φ_M(4) 的 primitive part 至少 Φ_M(4)/P，其中 P 是 M 的最大 prime factor。每个 primitive complex root 与 4 的距离严格大于3，所以 Φ_M(4)>3^φ(M)。又 φ(M)≥P−1，故 Φ_M(4)>P，primitive part>1。因此存在 ℓ；Lemma 5(c) 给 ℓ≡1 mod M。

Primary source: https://arxiv.org/pdf/1504.02598 ，§1，Lemmas 5(c), 7(b)。以上应用不依赖任何 Dirichlet-character Gauss sum 或 imprimitive factor。

## 2. 每个 q coordinate 被唯一 pole 检测

假设非零 relation R_q(1/4)=0。清 rational denominators 后令 q 为 primitive integer vector，gcd(q_a)=1。

因为 ℓ≡1 mod M，ℓ 在 E=Q(ζ) 完全分裂。对任意 upper representative a，选择 prime ideal 𝔩_a，使 ζ mod𝔩_a=4^(a⁻¹ mod M)。于是 ζ^a≡4 mod𝔩_a，且这个 residue 的 order 恰为 M。

在 summand a 中，1−ζ^a/4 有严格正 valuation，而 1−ζ^(−a)/4≡1−1/16=15/16 是 unit（ℓ>5）。同时

ν_a≡(4−1/4)/(ζ−ζ⁻¹) mod𝔩_a

是 unit：numerator=15/4，denominator 非零，因为 ζ residue 的 order M>2。因此第 a 个 kernel 有严格负 valuation。

其他 upper representatives b≠a 的两个 denominator 都是 units：若 ζ^(±b)≡4，则 ±b≡a mod M，与 upper representative 唯一性矛盾。其 ν_b 也 integral at 𝔩_a，因为共同 denominator ζ−ζ⁻¹ 是 unit。

若 ℓ∤q_a，第 a 项是唯一负 valuation 项，其余项 integral，不可能和为零。所以 ℓ|q_a。对每个 a 重复，得 ℓ 整除全部 integer q_a，与 primitive 性矛盾。这证明 theorem。

这里仅对假定为零的 algebraic value 使用 valuations；没有对未知 numerical Clausen relation 应用 Galois conjugation。

## 3. Actual combined module 的无 q-exception corollary

在 BIVARIATE_COMBINED_MODULE_FROBENIUS 中已经精确得到

τ_p(q)=ν_p σ_p(R_q(1/4)) mod p。

对每个固定非零 rational q，本 theorem 保证 R_q(1/4)≠0。排除其 algebraic numerator/denominator norm、固定 conductor，以及 F(1/4) 的有限 prime divisors 后，所有 τ_p(q) 在每个 prime over p 非零。

因此对所有充分大的 rational primes p，D=p、2MK₀<p，实际 combined module 满足

Λ_p=p⁻²O_p^k，而 Λ₀,p=O_p^k，k=2K₀+1。

不再需要 generic-q 条件，且若原 Ξ_q=0 仍适用。这个单 moving-prime 的额外实际 cost 是 2kr log p=O(D logD)，仍然 subleading，不能据此声称 D² norm budget 或原 conjecture 已解决。真正正密度 prime band 的 combined-module profile 尚未获得。

## 阅读导航

[独立审读与准确范围](BROWN_CYCLOTOMIC_RESOLVENT_NONZERO_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#15-r36实际frobenius层字段门槛与条件carry递归)。
