# Bivariate bilinear Hilbert block：独立复核

2026-10-01。结论：通过。作者已补入 §1 full-range eventual nonzero 所需的 adaptive-degree bound；独立核对删除该段恰恢复初始源 hash，确认无其他修改。

被审文件：`BROWN_BIVARIATE_BILINEAR_HILBERT_BLOCK_ZH.md`。最终冻结 SHA256：`11efa268995aba1d2d40bc7a523aa51d2a9123822581081f5ef9c35b5f55d880`。

初始 SHA256：`61766f4b2f2f5b2ff213576dfe0efb271c66d9e6c7796f66199758c6acc99e98`。

已审 closure 源：`BROWN_BIVARIATE_EXACT_PERIOD_FORMS_ZH.md`，SHA256 `1893a2114babc6d67a0f2dfbcfd4fe792d3dbbe9499f049eae418d3f2df688c8`。

## 1. 精确双侧 pairing 与原 period

rows 为 e_a、F u_i，columns 为 R_q e_b、u_j，所以四块分别是 ∫R_qe_ae_b、∫e_au_j、∫Q_qu_ie_b、∫Fu_iu_j。两个 cross blocks 一般不同，不能把它们当 positive Gram 的转置。C 则是 positive rational F-weight moment matrix，与 q 无关。

已审 coefficientwise product closure 给 period block恰为 diag(P_k,0)，保持完整原 q、ν 和反权重 unit pairing。其他三块及 G_E−Ξ_qP_k 全在同一 K 中。

在 Fdxdy 下，f_a=e_a/F、g_b=Q_qe_b/F；U 上的 projection pairing精确等于 V C^−1 U_q。因此残差是正文 (1)，真正包含两侧投影误差。两函数均在未碰 F roots 的 ellipse 内对 u=xy 解析，允许对两侧分别逼近，故这里确实得到两倍 exponent。无需也没有声称残差矩阵正定。

## 2. Degree 费用与 full-range nonzero 的补充

统一 degree n=D−1−MK₀ 的逼近落入实际 low rectangle；组合 k 个 residual 的 Cauchy–Schwarz 给 ||S_G||≤Ckρ^−2(D−MK₀) 及 determinant upper。在 MK₀/D≤η<1 的最终预算范围内，该 bound直接趋于零。

但只假设 MK₀<D 时，D−MK₀ 可保持有界，显示的统一 bound 本身不推出 ||S_G||→0。因此初稿 §1 的 full-range eventual invertibility 需要额外一步，不能直接从 (2) 读出。可保留原范围并如下修复。

对每个 e=x^(Mℓ) 或 y^(Mℓ) 单独使用 degree D−1−Mℓ 的逼近。实际投影误差的平方 norm至多

Cρ^−2(D−Mℓ)/(2Mℓ+1)，

因为 F 有界且 ∫∫e²=1/(2Mℓ+1)。两侧的 constants 分别允许依赖固定 Qσ。把 ℓ≤D/(2M) 与 ℓ>D/(2M) 分开：前半部分为指数小量的至多 O(D) 项；后半部分 denominator≥D，而其 geometric numerator sum一致有界。因此所有 representatives 的平方 residual norm之和为 O(1/D)，均匀适用于 MK₀<D。

把两侧 residual vectors 看成 Hilbert-space operator，operator norm≤Hilbert–Schmidt norm，故实际 ||S_G||=O(1/D)。这严格给出 full-range eventual invertibility 所需的小量；不是用 fixed-η 范围偷换原范围。

## 3. 全部 embeddings 与 regulator-based nonzero

已审 Clausen regulator 的 weighted Galois equivariance适用于原 rational q，因此非零 q 的所有 actual Ξσ 不可能同时为零。这里使用的是可逆的整张 real period matrix；没有把某一 scalar relation作 Galois 共轭。

在某个 Ξσ≠0 的 embedding，S_A=S_G−ΞσP_k。P_k 为正交 permutation，uniform ||S_G||→0 给最小 singular value至少 |Ξσ|/2，故该 embedding 的 S_A 对充分大 D 可逆。detA 是代数数，任何一个 embedding 非零便证明它本身非零，并证明所有 embeddings 的 detS_A非零。

特别若 designated Ξ_q=0，则该 embedding 的 S_G=S_A 虽不一定正定，仍由上述代数 nonzero argument可逆。其他 zero embeddings 也保留各自的两侧误差 bound；非zero embeddings 的 log absolute determinant是 klog|Ξσ|+O(k||S_G||)=O(k)。只知道一个 zero embedding 时不能擅自使用其他 decay。

## 4. 全 Hilbert inverse 与整数 complementary block

F monic、degF=d。F(xy)x^iy^j 的 leading exponent为 (i+d,j+d)，正好填满 [d,N−1]²；其余 monomials 填满 a<d 或 b<d 的 complement。按总次数排列，低阶项均在 leading term 之前，所以 B 整数 unimodular。

full Hilbert H_N⊗H_N 的 inverse 是整数，故 T=B^−1H^−1 整数。C 在 HB 中是 low moment rectangle I 与前 D² basis columns 的 minor；其 inverse complementary minor恰为 remaining basis rows与 J columns，即 P。Jacobi identity精确给 detP=±detC/detH≠0，P 为 h×h 整数矩阵。

对 e∈U，b=B^−1coeff(e) 整数，HBb 是其全 moment vector。允许调整 J moments以消除 remaining basis coefficients，调整量是 −P^−1b₁，留下的前 D² coefficients 为 b₀−T₀P^−1b₁，严格得到 (4)。MK₀<D 确保全部 e_a 属于 U。

这说明 Z=VC^−1 的非整部分通过 P^−T 分解。O_K^k+ZO_K^(D²) 对 O_K^k 的 quotient 是 P^−TO_K^h/O_K^h 的一个 subgroup 的 quotient；后者阶为 |detP|^r。所以 −logcovolΛ₀≤rlog|detP|，没有额外 k 因子。该论证直接处理完整 module，不只逐 entry 清分母。

## 5. Exact module identity 与完整安全 clearing

A 的 retained rows对应 period unit P_k，所以 period constraints等价于 x_E∈O_K^k。block inverse的前 k 行为 S^−1(I,−Z)。故 AΓ⊂O_K^(k+D²) 的 quotient由 S^−1Λ/O_K^k 给出。相对 covolume因此准确满足正文 (6)；不需要 O_K 为 PID。

U_q 的每个 entry是固定 Q coefficient乘两个 ordinary moment denominators，其最大正参数≤D+MK₀+d−2。A_E 的 diagonal root sums截止≤2MK₀，off-diagonal项还含 b−a，但两个因素各自都≤2MK₀<D+MK₀+d。因此 δ·lcm(1,…,D+MK₀+d)² 同时清除全部 U_q、A_E。固定 δ包含原 partial-fraction weights及 Q coefficients，下降回 K 时仍为 O_K 整数。

由于 S=A_E−Z U_q，δL·S O_K^k⊂O_K^k+ZO_K^(D²)=Λ₀。其余 generators也满足 δL·Λ⊂Λ₀。因此 covolume inclusion 给

−logcovolΛ≤−logcovolΛ₀+rklog(δL)，

即正文 (7)。这里 δ 在 rank-k module 上产生 rklogδ；固定 q 不意味着该项为 O(1)。当 k=O(D)，它是 O(D)，不影响所列 D² coefficient但必须保留。

本族 V 是 ordinary polynomial moment vector，前述 inverse identity不含 log projection。不能把旧 −log auxiliary 的 intrinsic harmonic denominator theorem移植到这里。

## 6. Named safe certificate 的范围

固定 MK₀/D→η∈(0,1)，k∼2ηD/M。PNT给 logL=2(1+η)D+o(D)，所以 safe cross-LCM contribution为 (4rη(1+η)/M)D²。一个 known zero embedding 的 bilinear error贡献为 −(4η(1−η)logρ/M)D²，其他 nonzero-Ξ embeddings仅 O(k)。这精确得到 (8)，并保留非负的 rlog|detP|。

对 r≥2，logρ<log(3+2√2)<2，故即使把 P 成本删为零，r(1+η)−(1−η)logρ仍严格正。这个结论只排除所命名 safe-cross-LCM upper证书，不是 actual cost 的下界；实际 Λ 中 S、U_q、A_E 可能有尚未计算的 cancellation。没有证明这层 LCM intrinsic，也没有证明此 family 永远失败。

## 7. 独立精确检查

脚本 独立精确核算（辅助脚本指纹见本轮来源记录；正文证明自足），SHA256 `8157e3d47f1e77110f1139925765e67a0c378dca8dffe793c180f9c76c0b759b`。

精确检查 (M,D,K₀)=(3,2,0)、(4,2,0)、(3,4,1) 的 full B/H complementary minor、projection inverse formula及 Z 分母。用整数 Hermite normal form计算实际 rational module Λ₀/O^k 的阶，验证它整除 |detP| 本身而非仅其 k 次幂；最后一个例子包含 rank3 complement。普遍 Dedekind-field结论仍由 §4–5 的 module proof给出，不由有限例子外推。

认证范围：最终源已补明本复核 §2 的 full-range error步骤，因此精确 bilinear period、全部 embeddings、eventual algebraic nonzero、integer complementary block、一次 detP charge及 exact module均成立。当前安全预算仍然失败；实际 cofactor-module cancellation与最终算术收益未解决。
