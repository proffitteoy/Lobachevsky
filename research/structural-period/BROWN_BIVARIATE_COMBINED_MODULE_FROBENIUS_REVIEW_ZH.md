# Combined module 的实际 Frobenius 层：独立复核

2026-10-01。结论：通过。作者已在最终源补入 p∤4^M−1，并在 global 2krlogp 成本前明确所有 prime ideals 上 τ 非零的条件。独立核对逆向删除这两处补充后逐字恢复初始源 hash，确认无其他修改。

被审文件：`BROWN_BIVARIATE_COMBINED_MODULE_FROBENIUS_ZH.md`。最终冻结 SHA256：`9d80703427ebb43b30ce4f123959059845bbb3db0c62eae2f1a468b968041e77`。

初始 SHA256：`acdd59d3627f36e80bb3c3f1a5b3301485f23b43bf40c0af729c6af6c1be3f92`。

依赖同一已审 bilinear source 最终 SHA256 `11efa268995aba1d2d40bc7a523aa51d2a9123822581081f5ef9c35b5f55d880`；没有换成一个只分别清除 cross blocks 的 module。

## 1. Exact combined quotient

Λ=Λ₀+SO^k 的定义立即给 Λ/Λ₀ 为 a↦Sa=A_Ea−ZU_qa modΛ₀ 的实际像。因此 Λ₀ 中已有的 Z generators 不自动使 ZU_q 所有列落入 Λ₀；U_q 的系数一般有分母。把 polynomial Qe 嵌入 full Hilbert 空间只约束右侧 projection，不能把另一侧 e/F 的 pairing误写成 ordinary polynomial bordered minor。正文 (1) 保留的正是需要计算的实际 cancellation。

## 2. D=p 的有限 Frobenius algebra

所有相关 ordinary moment 的 coordinate degree≤2p+d−2 或更小，在 p>d+1、2MK₀<p 下严格小于 3p−1。因此各 denominator 的 p-valuation至多 1，p times one-variable moment的 residue只在 n=p−1、2p−1 分别为 1、1/2。

在 𝒜=κ[x,y]/(x^p−1/2,y^p−1/2) 中，canonical reduction正好实现这个 residue rule。ℓ 是双 top coefficient，而低 monomial basis的未加权 pairing是 anti-diagonal单位矩阵：指数和≥p时 wrap 后至多 p−2，不会额外贡献 top term。

F∈Z[u]，所以在 characteristic p 中 F(xy)^p=F(1/4)。其非零使 F 成为 𝒜 的 unit，即使这个 Frobenius algebra并非 reduced ring。加权 pairing由一个可逆乘法算子得到，故 p²C integral unimodular。

设 Ĉ=p²C、V̂=p²V、Û=p²U_q，则 Z=V̂Ĉ^−1 p-integral。其 residue row是 ℓ(Fh u_j)=ℓ(e_a u_j) 的唯一解 h=e_a/F。因此 p²ZU_q residue严格为 ℓ(Qe_ae_b/F)，而非一个 generic-projection猜测。A_E 的全部 finite sums及 off-diagonal gap denominators小于 p，固定 root coefficients也 p-integral，所以 A_E 本身 p-integral。

## 3. Top coefficient 与完整 rank

在 κ[u]/(u^p−c)、c=1/4 中写 r=Q/F。由于 Q/F=A_q/(1−u^M)、degA_q≤M−2，coefficient relation在 j≥M 给 r_j=r_(j−M)。

e_ae_b 的两坐标 degree difference绝对值小于 p；其乘 r(xy) 后只有 difference=0 才能同时到达 x、y 的 top exponents。opposite weights给 u^(Mℓ)，top coefficient为 r_(p−1−Mℓ)。逐次使用上述 recurrence得到 τ=r_(p−1)。因此 p²S≡−τP_k，所有 k 个 retained modes同时保留；没有只检测 corner。

在某个 prime ideal上若 τ≠0，p²S为单位矩阵，SO_p^k=p^−2O_p^k。加上 p-integral Z 后准确有 Λ_p=p^−2O_p^k、Λ₀,p=O_p^k。若 τ=0，只知道最上层消失；next layer或实际 Λ_p 仍未确定。

## 4. 固定 M 公式、必要有限排除及 algebraic transport

当 1−c^M 非零时，(1−u^M)^−1=Σ_(j=0)^(p−1)u^(Mj)/(1−c^M)。对每个 0≤a≤M−2，唯一能落在 u^(p−1) 的项满足 a+Mj=h_ap−1，h_ap≡a+1 modM、1≤h_a≤M−1。wrap次数 h_a−1 正好给正文 c^(h_a−1)，因此 (7) 的指数与 normalization正确。

初稿共同条件 (2) 只写 F(c)≠0，不能保证此 denominator非零。明确反例是 M=6,p=7,K₀=0：F₆(c)=3 mod7，但 c^6=1。作者已在 shared hypotheses加上 p∤4^M−1；这是固定有限排除，不改变最终 sufficiently-large-prime 结论。

对原 q，A_a 是原 periodic sine coefficient a_(a+1)。重排 h_a 得 numerator Σ_(h=1)^(M−1)a_(ph)c^(h−1)。原 rational q 的 weighted equivariance给 a_(ph)=ν_pσ_p(a_h)，所以 τ=ν_pσ_p(R_q(c)) mod p。σ_p作用的对象是明确 algebraic rational-function value，绝非未知 numerical period。

p∤M 时 ν_p 在所有 𝔭|p 处为 unit：分母 ζ−ζ^−1 在这些 prime ideals不为零，且 numerator模 p等于其 p 次幂。故后续可用 nonzero R_q(c) 的固定 numerator/denominator norm统一排除所有可能 τ zeros；本第一稿本身仍必须保留它们。

## 5. Global cost 的准确量词

只有当每个 𝔭|p 的 τ 都非零时，才可把完整新增层相加为 2krlogp。p>M 自动避开 cyclotomic ramification，且 Σf_𝔭=r；或用 Norm(pO_K)=p^r 统一表达。只在部分 prime ideals 非零时应只对那些 local factors使用 two-layer结论。

确有非零 q 在某个 exceptional prime上使 τ为零。例如 M=5,p=19、q=(12,3)，在 √5↦9 的 real split residue place出现 τ=0；其倍数缩减 q=(4,1) 亦然。因此第一稿没有排除固定 numerator norms之前，global cost句子不能省去非零条件。

即使全部 local layers非零，D=p、k=Θ(D) 时也仅得 O(DlogD)。这是一条 moving-prime diagonal，不是同一固定 D 下的 dense prime band。没有 D² cost lower bound，没有 actual-family obstruction，也没有 winning upper。

## 6. 独立 exact checks

脚本 独立精确核算（辅助脚本指纹见本轮来源记录；正文证明自足），SHA256 `2efc51c8e95cbe8bf83241a17eac25573cd9eb64a4476adf42c0d515246b12bb`。

在 (M,p,K₀)=(3,11,1)、(4,11,1)、(6,17,1)，直接从 ordinary rational moments约化完整 p²C、p²V，作有限域解方程并核对所有 Schur entries等于 τP_k。另检查 canonical quotient coefficient与固定 M 公式，以及上述非零 q 的 τ-zero exceptional case。对 M=3 的两种 prime classes，结果与 ±16/21 一致。

这些实际矩阵检查不替代 general Frobenius pairing证明，也不扩张到 D/p≠1。
