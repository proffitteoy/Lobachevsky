# 原题与当前 auxiliary route 的逻辑审计

2026-10-01。此为 foundational audit，不是新的 conjecture proof。已冻结 local counterexample；它只反驳一个无 relation 条件的 local unit claim。

## 1. 原题：一个指定实值，而不是整个 regulator

Milnor 在 Thurston 第7章 printed p159 的 A/B 明确为等价表述：每个固定 M，本原正半区 Λ(πa/M) 对 Q 线性无关。
Primary: https://library.slmath.org/nonmsri/gt3m/PDF/7.pdf ，PDF p4，printed159。

Neumann–Yang §4 指出 primitive cyclotomic classes 是 B(Q(ζ_M))⊗Q 的基；因此原题是一个指定 embedding 的 D₂ map 在该 rationalized Bloch group 上单射。该文 §2 的 Borel regulator 使用全部 complex-pair coordinates，其 kernel 只有 torsion。它给整个向量非零，不保证指定 coordinate 非零。Proposition4.2 以一个 embedding 已经单射为前提，再推其它 embeddings；不是把一个未知 scalar zero relation 共轭成全部 zeros。
Primary: https://www.math.columbia.edu/department/neumann/preprints/cs2.pdf ，§2 PDFp4–5、§4 PDFp8（printed9）。保留 tensor Q，不能把 torsion 隐去后说 integral group 单射。

正确 quantifier 是：固定 M，再固定任意 nonzero rational q，证明指定实值不为0；auxiliary threshold 可以依赖 M,q。原题未要求全部 q、全部 D、全部 primes 同时满足 unit/rank 条件。

## 2. Normalization 是真正等价，没有改变 rational q

R_q(u)=Σ_a q_aν_a/(1−2cosθ_a u+u²)，θ_a=2πa/M，ν_a=sinθ_a/sinθ₁。则

Ξ_q=∫∫ R_q(xy)dxdy
    =(1/sinθ₁)Σ_a q_a Cl₂(θ_a)
    =(2/sinθ₁)Σ_a q_a Λ(πa/M)。                    (A)

这是非零 common scalar，故 Ξ_q=0 与原 homogeneous rational relation 等价。q_aν_a 一般不 rational，不能把它们当作新 arbitrary rational coordinates。

M=4、q=1 时 θ₁=π/2，sinθ₁=1，Ξ_q=Cl₂(π/2)=G，恰为 Catalan constant，不是2G。Milnor 在该 rank-one case 只要求 G≠0。

## 3. 当前 route 中 relation 假设实际在哪里使用

- CYCLOTOMIC_FIXED_SIGN_CORRECTION_ZH.md §§2–3：对所有 nonzero q 构造 R_q^+=R_q+一个固定 algebraic polynomial。Gram positivity 可在所有 embeddings 建立；原 Ξ coefficient 保留，algebraic shift 进入 A。这是合法 construction，不是把原 q 变成 positive q。
- ORTHOGONAL_BOUNDARY_PERIOD_LATTICE_ZH.md lines17–22 / formula(1)：G=A+Ξ_q B 是全部 q 的 exact identity。只有指定 Ξ_q=0 后才有 S=S_G，从 positivity 得 detS≠0，并把 algebraic determinant 识别为 small Gram determinant。
- 同文件 lines52–71 / formula(5)：stack/covolume identity 是 auxiliary quantity 的等价计算；不是 Milnor conjecture 的等价表述。
- ORTHOGONAL_BOUNDARY_EMBEDDING_CONTROL_ZH.md lines35–53：all-embedding upper 保留未知 Ξσ 与 zero-count z，只以 target relation 得 z≥1；没有 conjugate numerical relation。
- 同文件 lines55–60 的 −logcovol𝒥<C_*D² 是一个 method-specific sufficient certificate。没有证明原猜想真时该 particular auxiliary family 必然满足它，因此“唯一剩余障碍”只可理解为这条证明路线的剩余目标。
- CYCLOTOMIC_BILINEAR_HILBERT_AUXILIARY_ZH.md §§2–3 的 regulator determinant 只证明 finite algebraic approximants eventually nonzero/Q-basis；不证明指定实值的 Q-independence。
- RELATION_CONDITIONED_FIRST_RESIDUE_ZH.md §3 是少数真正提前使用 relation 的结果：若 support size=k 且 Ξ_q=0，则 first nonzero c_H 满足 H≤k−1。它是一条必要条件，不是 equivalence，也不决定 actual local Schur rank。

full determinant rank、arbitrary-q local units、所有 embeddings 同时 positivity，都不是原题直接要求。positivity 若可构造且 exact shift 留账，并不排除真正 relation；但把 q 改成别的 positive vector 只可作 diagnostic，不能作为原反证对象的 WLOG。

## 4. 关键诊断：当前 module 对 algebraic translation 的不敏感性

精确来源：ORTHOGONAL_BOUNDARY_PERIOD_LATTICE_ZH.md lines19–20、68–71。令 k=2D+1，m=D²，

𝒥(S,T)=O_K^k+SP⁻¹O_K^k+(SP⁻¹Q−T)H⁻¹O_K^m。

对固定 c∈K，置 S_c=S+cP，T_c=T+cQ。直接代入：

𝒥_c=O_K^k+(SP⁻¹+cI)O_K^k+(SP⁻¹Q−T)H⁻¹O_K^m。   (B)

若 c∈O_K，𝒥_c=𝒥 exact。一般取 positive integer b 使 bc∈O_K，则

b𝒥_c⊂𝒥，b𝒥⊂𝒥_c，
|logcovol𝒥_c−logcovol𝒥|≤[K:Q]·k log b=O_(K,c)(D)。 (C)

现在假设 Ξ_q=c，而不是0。仍有 G=A_c+(Ξ_q−c)B，target S_c=S_G positive，detA_c≠0。其它 embeddings 中

T_E^(−T)σ(S_c)T_E⁻¹=G'_σ−(Ξσ−σ(c))J。

因此现有 analytic argument 的全部 hypotheses 不变：fixed c 只改变 constants；target normalized determinant 仍有 −C_*D²+o(D²) rate，其他 places 仍可用 polynomial operator upper。这里使用的是同一 embedding-control lemma；该 supplement 目前未独立审读，translation 本身不新增 analytic 假设。

所以：若能对该固定 q **不依赖 Ξ_q=0** 证明

−logcovol𝒥_q≤(C_*−ε)D²

沿一个无穷 subsequence，则 (B),(C) 与同一 norm/index contradiction 会排除每个固定 c∈K，即证明 Ξ_q∉K。对于 M4q1，这将证明 G irrational，比原题 G≠0 强。

必须保留限定：若未来 arithmetic lemma 真正依赖 Ξ_q=0（例如利用 relation-specific sign/moment restriction），它不必在 Ξ_q=c 下成立；此时不能由 translation identity 推出 irrationality。此次诊断针对此前追求的 arbitrary-q/unconditional unit-and-cost bounds，不是证明所有 determinant 方法必然过强。

## 5. 结论与修正后的研究目标

没有发现原 A/B 题目陈述被改写错误，也没有在上述 frozen identities 中找到“自动共轭 relation”的一步。真正的问题是方法目标的强化及进展措辞：大量工作研究的是 arbitrary-q auxiliary nondegeneracy；cofactor certificate 若 unconditional，甚至足以解决更强 algebraic-value exclusion，而非仅原 homogeneous independence。

下一步只应问：同一个 fixed rational q 的 Ξ_q=0，能提供什么没有被 general Ξ_q∈K 共享的有效约束？目前已证的 mixed-sign/sign-change 与 support-sensitive first-residue lemma 是必要条件，但尚未把 actual relation kernel 区分到足以控制 cofactor arithmetic。不能把 local counterexample、regulator full rank 或普通 positivity 当作这个缺口已缩小的证据。

## 6. 独立复核范围及显式矛盾链

本稿的平移代数、双向 b-包含、covolume 因子、M=4 归一化与下述条件性蕴含已独立复核。此复核不构成对尚未独立审读的全部解析估计的完整认证。前文所列 construction 文件名用于标识研究来源，部分补充稿尚未纳入仓库；本节结论须读作带明确解析前提的逻辑诊断。

固定 M、q、c∈K 和 ε>0。假定所列 target determinant rate、其它嵌入 upper 及无条件的同一 𝒥_q 算术 gap 成立，则在 Ξ_q=c 下，

0 ≤ log[O_K^(k+m):A_c Γ_c]
  ≤ −εD²+o(D²)+O_(K,c)(D)。

沿无界 D 子序列矛盾。这里 index 为正整数；Γ_c={x:A_cx∈O_K^(k+m), [P,Q]x∈O_K^k}。只需 S_c 正定可逆，不要求未平移的 S 无条件可逆。结论是 Ξ_q 不属于该固定系数域 K，并非排除所有代数数。
