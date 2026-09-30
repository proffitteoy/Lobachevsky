# 比例大素数真实 tail 赋值的独立严审

相关：[求和后2部](RESIDUAL_SUM_DYADIC_ZH.md)、[G₂同对象识别](RESIDUAL_G2_IDENTIFICATION_ZH.md)、[完整dyadic矩阵](RESIDUAL_MATRIX_DYADIC_SMITH_ZH.md)、[大素数真实tail](RESIDUAL_TRUE_TAIL_LARGE_PRIMES_ZH.md)、[真实termwise gcd](RESIDUAL_TRUE_TERMWISE_GCD_ZH.md)。各稿有对应独立审定。

2026-09-30。审定 [RESIDUAL_TRUE_TAIL_LARGE_PRIMES_ZH.md](RESIDUAL_TRUE_TAIL_LARGE_PRIMES_ZH.md)，初始 SHA256：460df7a14da80be8151465379c9083b4acf32d01cbe496a8be3495d8c1668c8c。全文通过。始终在固定反设 G=a/q、a,q互素正整数下，结论针对真实 Cauchy–Binet 项的最小赋值，不是最终总和的赋值。

## 1. 最高极点的统一非零

固定ε>0后，i≤U₀≤(2+1/20)B、p≥εB 给(2i+1)/p<5/ε。K_ε固定，D_ε是相应有限奇数的乘积；B充分大时可同时保证p∤q、p>D_ε²、p²>2U₀+1。这是先ε后B的合法阈值，不是对所有ε统一的估计。

乘p²后，真实有限部分和中只有分母lp（l奇）留下。χ₄(lp)=χ₄(l)χ₄(p)，结合 T_(i+1) 的外部符号，正文(1.2)的符号正确。有限交错和 A_L 严格为正且≤1；D_ε²A_L 是1到D_ε²之间的正整数，p>D_ε²保证其模p非零。所以每个真实极点都有 v_p(qT_(i+1))=−2，既无省略高层也无未证的 Wieferich 排除。

对 εB≤p≤4B，I_top 全部点均位于极点侧，且p²>X，故其真实tail恰达到粗floor的−2。使用该真实项上界最小项给 g_p≤E_p(I_top)，不要求 I_top 最优。

## 2. p>4B 的精确最小项

此时 p>U₀，全部 Pascal 阶乘与 Vandermonde 都是p单位。令h=(p−1)/2。i≥h 时，Π和Cauchy的奇因子都严格在p与3p之间且不是p，故不含p；真实tail恰为−2。

i<h 时tail为p整。因S≤B，Cauchy分母中的一个p必由Π对应因子的平方覆盖，净外部代价非负。因此任意项≥−2min(S,n_p)。

可达性是同一集合的构造：先取尽所需高端点；若需补点，在0≤i≤min(U₀,h−B−1)内所有Π/Cauchy因子均小于p。该区间至少有B个整数。将其中相邻点配对，递推右端 q/(2i+3)² 为p单位，且两尾都p整，所以每对至少一个tail单位。可选≥floor(B/2)≥S个单位点，且所有新Vandermonde及Pascal仍为单位。故(3.3)确为真实最小项赋值，包括无高端点时的0。

## 3. 范围

对固定ε，全部p≥εB真实termwise内容不超过同一I_top全层测试量；正文没有将此升级为p=o(B)总贡献自动可忽略，也没有界定总和后的额外消去。该范围准确，全文通过。

最终读回：正文仅修改审定状态及审稿引用，最终 SHA256：98be4e84ea07cf07bbef025a6f12076a5dd3ddd9e8bcba25d8c2f2cb7d58ed79。数学未变，全文通过并冻结。
