# Near-prime weighted carry recursion：独立审查

2026-10-01。结论：通过，原稿无需修改。认证仅针对下列冻结版本；

- 源稿：`BROWN_BIVARIATE_NEAR_PRIME_CARRY_RECURSION_ZH.md`
- SHA256：`ac33b4a61e794fd6ae3a3ae8c62305bafaf6e52fe33cd49ee4a947b73f27b291`
- 依赖 `BROWN_BIVARIATE_COMBINED_MODULE_FROBENIUS_ZH.md`：`9d80703427ebb43b30ce4f123959059845bbb3db0c62eae2f1a468b968041e77`
- 依赖 `BROWN_CYCLOTOMIC_RESOLVENT_NONZERO_ZH.md`：`37d69d4812a072ec60b5ac2952422ab7ec0ace2ecfa793390abe6f3a0db6fe0b`

## 1. 假设与实际基

保留全部假设：固定原 conductor M、F=Φ_M、d=deg F、原 q 与 ν 权，D=p+e、e≥0、p>max(M,d+1)、2e+d<p、2MK₀<p，以及源稿列出的有限坏素数排除。p 为奇素数；论证逐个 p 上的素理想成立。两个 determinant 条件是实际额外条件。

一元基的新增向量 x^(p+r)−x^r/2 有首项系数 1，故在 Z_(p) 上确为 unimodular；张量基也如此。e=0 按空 determinant=1 处理，退回 D=p 结论。J_e 与 C_e 的分母均小于 p，确为 p-integral。

## 2. 全部 mixed block 的精度

记 A⊗A 为第 0 块，两个单 W orientation 合为第 1 块，W⊗W 为第 2 块。对带单 W 的一元矩，n=i+r+a+1<2p：当 n=p 时 1/(n+p)−1/(2n)=0 是精确消去；其余 n 与 n+p 均为 p-unit。带双 W 时 n=r+s+a+1<p，三个分母都为 p-unit，模 p 的和为 1/(4n)。因此源稿的 block valuation 表确为真实矩阵的逐项界。

写 C₀₀=p⁻²U，U 为 unit 矩阵。第一轮真实 Schur 消元给出：

- C₁₀C₀₀⁻¹C₀₁ 为 integral；
- C₁₀C₀₀⁻¹C₀₂ 属于 pO；
- C₂₀C₀₀⁻¹C₀₂ 属于 p²O。

消元乘子 C₁₀C₀₀⁻¹、C₂₀C₀₀⁻¹ 分别属于 pO、p²O，故这也是合法 integral unimodular congruence，而非仅计算 determinant。

第 1 块两个 orientation 互配为 integral。其 p⁻¹ 主项分别是 (1/4)ℓ_x(a b J_e(F(x·)))。代数 κ[x]/(x^p−1/2) 的唯一 maximal ideal 为 (x−1/2)，因为 1/2 属于素域。矩阵 J_e(F(x·)) 在此 local algebra 上可逆，当且仅当其 residue J_e(F(y/2)) 可逆。再由 ℓ 的非退化 Frobenius pairing，得到完整 2pe 个 −1 层。

第二轮消元中已变换的 C₁₂ 仍 integral，C₁₁⁻¹ 属于 pO，因此对最后块的改动属于 pO。最后 Schur 的模 p 确为 C_e(F)/16。第二个 unit 条件给出 e² 个 0 层。连同首块的 p² 个 −2 层，这证明完整 Smith exponents，而不是由 determinant 或 unweighted rank 猜测。

## 3. 原 complement forcing、积分性与完整 residue

原 E 的指数 a≤MK₀。一个容易遗漏但成立的界是 MK₀+d<p：K₀=0 时由 d<p；K₀≥1 时由 d≤M≤MK₀<p/2。故带 Q（deg Q≤d−2）的 A cross moments 不会产生未经计入的 3p crossing。单 W cross 的 n=a+r+t+1<2p，可能的 n=p 仍精确相消。原 V 与 U_q 在三个块上的 pole orders 确分别至多 2、1、0；固定 q 的分母已排除。

消元后的 forcing 也保留这些界：第一轮从第 1 块减去 pO·p⁻²O，仍至多 p⁻¹；从第 2 块减去 p²O·p⁻²O，仍 integral。第二轮从第 2 块减去 pO·p⁻¹O，仍 integral。按 unit diagonal blocks 回代得到所有 solution coordinates integral，逆换基后仍 integral。因此实际 Z=VC⁻¹ 为 p-integral。

双边 Schur pairing 经同一消元分解后，第 1 块贡献最多 p⁻¹，第 2 块最多 integral。它们不能改变 p⁻² coefficient；首块则正是已审 D=p 的 F-weighted Frobenius 计算。A_E 的原 Li₂ remainder 亦因 2MK₀<p 而 integral。因此完整实际 S 满足

p²S ≡ −τ_p(q)P_k (mod p)。

此处没有把未知原 period relation 作 Galois 共轭。τ 的 transport 只涉及代数 resolvent 值。若 τ 在每个 p 上的素理想均非零，则当地 S=p⁻²(unit)，连同 Z integral，得到 Λ=p⁻²O^k、Λ₀=O^k。已审 resolvent theorem 仅为每个固定非零 q 排除有限 τ 坏素数；不能据此排除本稿随 e 变化的两个 minor 的零点。

## 4. 独立实际矩阵校验与范围

附 独立精确核算（辅助脚本指纹见本轮来源记录；正文证明自足）。脚本从精确有理 moments 建立完整加权矩阵与原 complement cross rows，在模 p⁷ 下进行含行列换位的实际消元；验证 p²C 的 invariant valuation 层数，条件成立时还回代真实 forcing 并检查全部 k×k residue 等于 τP_k。取 Q=1 的 M=3、4、6 均为合法原方向。

特别地，M=3、p=11、e=2 的 J₂ determinant=187/1280，确被 11 整除。实际 p²C 的层数为 121 个 0、42 个 1、6 个 2；不满足条件时不能套用预期的 121、44、4。该例直接说明第一个 minor 条件不能被实正性或尺寸不等式删除。

本稿仅给出两个明确 unit tests 下的 near-prime recursion 与实际 combined-module residue。未证明这两个 tests 对一段 moving primes 的密度、总坏素数成本、失败时一般 next layer，也未给出全局 D² arithmetic budget 或新的胜出判据。
