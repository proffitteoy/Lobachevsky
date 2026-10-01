# R_q(1/4) 的全原 q 非零性：独立复核

2026-10-01。结论：通过，正文无需修改。

被审文件：`BROWN_CYCLOTOMIC_RESOLVENT_NONZERO_ZH.md`。
SHA256：`37d69d4812a072ec60b5ac2952422ab7ec0ace2ecfa793390abe6f3a0db6fe0b`。

## 1. Primary primitive-divisor 依据与全 M 范围

已实际阅读 Glasby–Lübeck–Niemeyer–Praeger 原文 v4 的 §1、Definition 1、Lemma 5(c)、Lemma 7(b)及其证明：
https://arxiv.org/pdf/1504.02598

Lemma 7(b) 对 M>2 给 primitive part等于 Φ_M(4) 或 Φ_M(4)/P，其中 P 为 M 的最大 prime divisor。故正文所用 lower bound准确。其余估计可以直接重证：每个 primitive complex root ζ≠1 都满足 |4−ζ|>3，所以 Φ_M(4)>3^φ(M)；写 M=P^a n、P∤n，便有 φ(M)=P^(a−1)(P−1)φ(n)≥P−1，而 3^(P−1)>P。故 primitive part>1，必有 primitive prime divisor。

这已经给出全部 M≥3 的完整证明，无须在 Zsigmondy例外上猜测。原文 §1 的 q^n−1 theorem在 n>2 的例外为 q=2,n=6；这里 base为4，不属于例外。n=2 的 Mersenne型情况也不在当前 M≥3 范围内。

Lemma 5(c) 的 order argument给 ord_ℓ(4)=M、M|(ℓ−1)。因此 ℓ∤M且 ℓ>5：2不除4^M−1，3的order为1，5的order为2。没有遗漏小 conductor 3、4、6。

## 2. Unique pole 与全部 coordinates

在 E=Q(ζ_M) 中，ℓ≡1 modM 且 ℓ∤M，故 cyclotomic polynomial模ℓ完全可分裂。对每个 primitive upper representative a，4^(a^−1 modM) 是一个 primitive M-th root，确定合法 split prime ideal 𝔩_a。

此处 ζ^a≡4，故 1−ζ^a/4 的 valuation严格正。它在 characteristic zero 不是零数，故 valuation有限。另一 denominator的 residue为 15/16，是 unit。ν_a 的 numerator residue为15/4，分母 ζ−ζ^−1 非零，因为 ζ residue具有 order M>2。因此 ν_a 本身是 unit，第 a 个 kernel严格有 pole。

对另一个 upper representative b，任一 denominator非unit都迫 ζ^(±b)=ζ^a，等价于 ±b≡a modM。这与 distinct upper representatives矛盾。其 ν_b 至少 integral（事实上也为 unit），因为共同分母是 unit。因而除第 a 项外全部 summands都 integral。

清 rational denominators并除去共同 gcd 后，可将任何假定非零 relation写成 primitive integer q。如果 ℓ∤q_a，则第 a 项是唯一负 valuation项，不可能与其余 integral terms求和为零。于是每个 a 都满足 ℓ|q_a，矛盾。不同 a 使用不同的 split prime ideals是合法的；ℓ始终是同一个 rational prime，因此确能得到整向量的共同 ℓ 因子。

该论证不需要 pole valuation恰为1，也不需要 q的符号或 genericity。所有 kernels属于 real cyclotomic field K，数量为 r；Q-linear independence遂给所述 Q-basis。

## 3. 与 actual Frobenius module 的连接

上一稿最终源 SHA256 为 `9d80703427ebb43b30ce4f123959059845bbb3db0c62eae2f1a468b968041e77`。其 τ=ν_pσ_p(R_q(1/4)) 是对 algebraic value的恒等式。现在 R_q(1/4)≠0，固定其 numerator与denominator norms，排除其 prime divisors，以及上一稿全部 fixed coefficient/conductor/4^M−1 exclusions。对所有剩余 sufficiently large p，这个值及所有 Galois conjugates在每个 prime ideal上均为 unit；ν_p也为 unit。因此 τ在全部 𝔭|p 非零。

由前稿实际 local matrix计算，D=p、2MK₀<p 时 Λ_p=p^−2O_p^k，而 Λ₀,p=O_p^k。此结论对每个固定非零 rational q 成立，包括假设原 Ξ_q=0 的方向；不对该 numerical relation作 Galois共轭。

当前定理在用于 pole检测的固定 prime ℓ处允许 resolvent有分母；在 Frobenius corollary中这种 fixed prime被排除并无矛盾。一个固定 M 的 nonzero algebraic value只带有限个坏 primes，故“全部 sufficiently large p”的量词成立。

## 4. 成本与严格边界

全部 local two-layer成本之和为 2krlogp。D=p且2MK₀<p使 k=O(D)，所以这只是 O(DlogD)，不能合成为 D² lower bound。固定 D 的正密度 moving-prime band还没有获得，也不能把一个 diagonal specialization扩展为 D/p≠1。

本稿证明的是 rational resolvent kernels 这些代数数的 Q-linear independence/basis结果，不是 Clausen scalar periods 的 Q-independence。没有 actual error lower bound、全家族不可能性或最终猜想结论。

独立脚本 独立精确核算（辅助脚本指纹见本轮来源记录；正文证明自足）（SHA256 `2efc51c8e95cbe8bf83241a17eac25573cd9eb64a4476adf42c0d515246b12bb`）另对 M=3,…,30 检查 primitive prime existence、split residues以及每个 upper coordinate的唯一 matching pole。普遍存在性与全 M证明以上述 primary lemma和 valuation argument为依据，不是有限扫描外推。
