# 实际 remainder 的 Frobenius top layer：独立复核

结论：PASS，源无需修改。2026-10-01。

源 BISECTOR_DENSE_FROBENIUS_REMAINDER_ZH.md
SHA256：4ab56637477ad1f606b7933198b9ebeda8fb6ff411ac3c580644e900c7703dc0。

## 1. Primary 文献及 comparison 边界

已直接读取 Besser, Finite and p-adic polylogarithms，Proposition2.1、Corollary2.2：https://arxiv.org/pdf/math/0006051 。原文的 purified function 正是 Li_n(z)−p^−n Li_n(z^p)，其在 unit discs 上整；对 prime-to-p roots，Corollary2.2 给 Li_n(α)∈p^nW 及所写 inverse-Frobenius 有限 polylog residue。源的 n=2 符号与分母一致。

已直接读取 Besser–Buckingham–de Jeu–Roblot，Proposition4.17 与 Remark4.18：https://arxiv.org/pdf/0707.3682 。它们处理相应 Abelian Artin-motive idempotents 的 regulator/L-value statements；不提供把一个指定实 regulator 坐标的零直接运输为 Coleman 坐标零的规则。源保留了这个必要边界。

实际 partial fractions 在 |z|_p<1 给同一 finite algebraic B，再 Coleman continuation；z 与 z^−1 的 evaluation 组合不是对未知实关系取共轭。Q 的 reciprocal/parity normalization 给 WΞ_p+D。p∤M 时 δ 为单位，W integral，故 Ξ_p∈p²W 仅说明 E_p^real−D∈p²W。N=0 的 D₂=−1/V 已明确否定把 D 自身宣布为 p²-integral 的推理。

## 2. 完整 Lucas 分解

N=pn+r、5r<p、5n<p 时，4N<p²，且 binom(4N,pJ+j) 先排除 j>4r。保留下来的 j≤4r 满足 r+j≤5r<p、5r−j≥r≥0，因此后两个 binomial 的低位没有 carry/borrow；高位也小于 p。p 奇使符号准确分解为 (−1)^(J+j)。由此得到所有 residues 的完整 Lucas factorization，包括 support 外的零。

centered moment coefficient 模p为 (2r−j)^s，而 gauge z^(2N−pJ−j)=z^(2r−j)(z^p)^(2n−J)，所以 QF 的两个因子及次序正确。

对完整 B 乘 p² 后，仅 harmonic indices pℓ 存活。因 4N<p²，ℓ<p；对 pole index pJ+j，有 floor((pJ+j)/p)=J，故其 harmonic cutoff 恰好是 ℓ≤J，没有端点遗漏。j>4r 的 residues 即使原 harmonic tail 有 p² 分母，也在乘 p² 后因 residue 被p整除而消失。余下双和精确分解为 Q_(r,s)^g(z) B_(n,0)^g(z^p)。

所有 polynomial quotient coefficients 是 integers；在 p∤M 处其 rational Li_0、Li_−1、Li_−2 tails 的固定 root denominators 为单位，所以乘 p² 后全部消失。小 index n 的 s=0 state 本来没有 polynomial part。BF 因而是完整实际 B 的式子，不只是 proper harmonic 部分。

作为支持性独立检查，用已审 monic-division helper 对 (p,n,r,N)=(7,1,1,8),(11,1,2,13),(13,2,1,27) 的全部五个完整 Q/B coordinates 计算，QF/BF 均 PASS。此检查保留 polynomial tails；一般结论由上述 digit 与 cutoff 证明给出。

## 3. 实 odd projection 与全部理想

对 even s，Q_r^g=W_r；对 odd s，Q_r^g=δW_r，施加原 S normalization 后两者都变成 W_r。小 index Q_n^g(z^p)=H_n(X_p) 是实 coefficient，因此 QF 的下降无额外因子。

对 B 的相同操作后应用 ℓ，必须将 z^p 处的 normalized difference 换回当前 δ；恰得到 δ_p/δ=ν_p(z)。故 RealF 的额外因子不可省略，原文保留正确。δ 与 δ_p 在每个非conductor prime 处为单位。由两个 vector congruences 得 pair minor 的 p² top-layer cancellation，但不意味着 D 的每个 coordinate 少一个 p 分母。

固定 n 后 H_n(X_a)>0，故其 norm 非零。除掉固定 norm primes 可在所有 ideals 上反解。row b_N 在所有 𝔭|p integral 的条件保证所有 σ_a(b_N) 在当前 branch 也 integral，因此 period-one identity 可合法模p约简并得到 Forced。没有对可能有 coefficient poles 的 row 作非法模p乘法。

## 4. 原 ν、q 与非零固定 index

已审 DENSE_CRITICAL_BLOCK_INDEPENDENCE 对同一实际 s=0 pair 证明 F_n(q) 不会最终为任一固定代数数；特别不会最终为0。因此每个原非零 rational q 可选定一个 n≥1 使 F_n(q)≠0，并在 N→∞ 时保持 n 不变。该引用不依赖 period irrationality，也没有把多角系统压成一个低维 state。

ν_a=δ_a/δ_1 给逐项恒等式 ν_a ν_p(ζ^a)=ν_p(ζ)ψ_p(ν_a)。D_n/H_n 由同一 rational real functions 给出，故 ψ_p 将其变成在 X_pa 的值，rational q_a 保持不变。求和得到 OriginalQ，作用的是已知代数数 F_n(q)，不是原未知 Ξ_q 关系。

排除固定 q 分母、H_n norm、F_n(q) numerator/denominator norm 与 conductor primes 后，右端在每个 ideal 上为单位。p∤M 无 ramification，因此实际 A_N 的 valuation 恰为−2；不只是一个下界或单个 embedding 的结果。

## 5. 整段 primes 与 normalization

区间 N/(n+1/5)<p≤N/n 精确保证 floor(N/p)=n、0≤r<p/5；N 充分大时也有 p>5n 和 p>3。固定例外最终离开此区间。若选择的 row 在该区间全部 primes 的全部 ideals 上 integral，则 denominator ideal 在每个 p 上贡献2h log p。PNT 对两个固定正比例端点给原文正的 linear rate 2h(1/n−1/(n+1/5))。它适用于满足 row-integrality 条件的所有充分大 N；没有把一个 moving prime 的 O(log N) 证据误称为线性 rate。

在此 digit window，a_(N,0)≡a_(n,0)a_(r,0) 为单位，因为5n、5r都小于p。因此 g_N|a_(N,0) 亦为单位，primitive normalization 同除 period 与 remainder 不改变 forced ratio 或 row integrality。

## 批准范围

批准完整 finite-field Q/B/Frobenius identities、原 ν-weighted q residue，以及明确 row p-integrality 假设下的正线性 actual denominator lower bound与非零结论。源没有免费排除 moving coefficient poles；若使用有 poles 的 row，lower layers 的消去及其 global coefficient costs仍需另证。未运输实关系至 Coleman periods，未证明主 conjecture 或无条件排除所有 scalar filters。
