# Prime affine transported low-log 接口独立复核

结论：PASS（冻结版本及原文限制）。2026-10-01。

源 EULER_PRIME_AFFINE_TRANSPORTED_LOW_LOG_INTERFACE_ZH.md
SHA256：1a8a302e98e2f469bcf2e8ce903dd93ee81b27236335c233fe35f83e6100c1ac。

直接核对 REPORT §6、PRIME_AFFINE_BERNOULLI_NEUTRAL_KERNEL、EVEN_DYADIC_COMPLETE_ORIGIN_ROW_CRITERION，并使用既有 faithful torsion basis 与 general half-mode 结论。审查期间作者增加了全 cyclic module 的符号 sector 证明及 p=3 的独立边界说明；未更改主公式。

## Fricke 与 exact distribution

在 REPORT 的同一上半平面 q-series branch，axis S 式给 pτF_d(−1/(pτ))=−pE_d^aff(τ)−pτη_d−C_d：其中 sum d_b E_(0,−b/p)(pτ)=−pE_d^aff(τ)，相应 S 后常数为 C_d=−π²B₁[d]/3。因此 (1.1) 的负号、1/p 及 η 的原 normalization 均正确。将三个尺度代入，η_d 与 η_Dd 的线性 coefficients 各自恒等消掉，剩余 C row 由已知 Bernoulli kernel 消掉，得到 (1.2)。这是定义处的恒等式，没有把 transported periods 置零。

普通 E 的分布 E_(a,b)(Lτ)=LΣ_j E_((a+j)/L,b)(τ) 可直接从 Fourier 的 m≡0 mod L 选择验证；quadratic correction 两边都是 −(2π²/3)L²B₃(b)τ²。故 (2.2) 无隐藏 H、τH correction。所有 forcing relations 在这组原点无常数、无 τ 项的 E columns 上也严格成立：二阶导数为零只留下 affine polynomial，原 normalization 将它排除。

最高4倍尺度经 primitive mod4 projection 的系数是16/4=4，p numerator 为4b，故得到 β_(D²d)。一般 base 的对应系数−8给出 (2.4)。最终源已明确证明全 input 的 X^p=1、S^p=−1，并利用 CRT 中心性延伸到整个 cyclic module；不能只由某个投影非零推出此事。该事实排除了 Fix(S)，故后文 pvec=Sk 确实有效。

## 原 p-root period 列

u₄=2p+1 的 mod4 值为−1、modp 值为1，且与 finite monodromy commuting。a 奇时 u₄a=a+2p mod4p，故 averaged η 是 η_(a/2p)/4。再用 η_x+η_(x+1/2)=η_(2x)/2，得到 θ_a/8−θ_((a+p)/2)/4。a=2c 奇 c 时 average 不改变列，同一次 duplication 给 θ_c/2−θ_((c+p)/2)；a=4r 直接给 θ_r。退化 indices 按 oddness 得零。这是 known distribution，完全没有对未知原关系取 Galois conjugate。

## 全原作用与四条 low-log 行

REPORT 的 U₂ cocycle 给 (4.1)：H 行为 C_p+4D_a−C_(a,b+2a)，τH 行为 −2C_p+C_(b,−a)−4D_a−C_(b+2a,−a)。除以 π² 后与原文逐项相同。X 的两个 homogeneous coefficients 都为 −8B₃(b)/3。取 u₄ 平均时 axis κ=−Λ·θ，非axis κ 纯有理 Bernoulli，故 (4.2) 完整保留所有 η coefficients。

上三角 block products 的 off-diagonal 对 periods 仅线性，因此原文 rational arrays 对任意正负整数 word 都成立；σ 可在明确参数域中计算，不出现 η²。该结论须在实际 forcing quotient 与其 normalized E section 上使用。

L_C=L_S L_X，直接相乘得到 (I−L_C)^−1=[[1,1/2],[−1/2,0]]。固定 lift 的方程 (I−L_C)hρ=U_C pvec 给出 (6.1)。F3 的 homogeneous 部分精确是 (L_S−I)hκ+U_S k−(I−L_X)hρ+U_X pvec，故最后 U_X 项为正。ordinary E 的 origin Hc、Tc 常数为零，f₂=(2/3)Σ coefficient·B₃(v)，因此 Q_h 的两个坐标及 h_a 的 T 坐标确实给出 (6.3) 两行。结合已审 E1–E4，这是完整实际 low-log iff，而非仅最高 log 条件。

## 单关系与 kernel 范围

由单一 η_c=0 出具线性形式证书时，须 rational constant 为0且 θ coefficient row 在完整 c 的一维 span；参数域可以是明确的 σ-field。此处未声称实际 θ 独立，也未允许把 c 的 character projections 分别置零。两条 homogeneous 坐标加最后两条标量行，仍需实际检查全部四行。

三点支撑 basis 的和为0，代入 a(p−2a) 的第二约束亦为0；首系数4a+6−p为非零奇数，阶梯首支撑证明独立。维数公式仅 p≥5，p=5空基；p=3 kernel 为零；p≥7 才有非零输入。最终源已明确该边界。

批准 exact transported-period 接口及完整原关系证书规则。没有解出共同 kernel，没有新的 scalar-fixed loop，也没有 capacity 或收益结论。
