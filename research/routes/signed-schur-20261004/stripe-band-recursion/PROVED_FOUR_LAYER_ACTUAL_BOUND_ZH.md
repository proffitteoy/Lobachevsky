# 已证的 p≡1 全带四层实际分母上界

2026-10-04。以下是当前更强的直接算术结论，不改旧两层稿。

设 L=12k、s=2k+1，p=12m+1为素数，k=m+r，r≥0、m≥2r+1，p≠241。对每个𝔭|p，令 d_(i,j)为原 source D_i 的局部signed Smith指数，将全部source的 max(d_(i,j)−2,0)合成一个列表。则同一个实际 stripe Schur 辅助数满足

v_𝔭 den_K(b_q) ≤2s + 最大的至多s项之和。            (1)

等价地，对原p²D_i的非负Smith指数h，仅保留max(h−4,0)。这比原两层上界中保留max(d,0)严格强：原D的正Smith档1和2在完整边界配对中都不再产生额外分母费用。

证明链：

1. FROBENIUS_BAND_TWO_LAYER_CANCELLATION 证明第一image；
2. GENERAL_CORNER_EFFECTIVE_PAIRING证明全部中央角第二cross消失；
3. arm-next/EXACT_ARM_RADICAL_AND_SECOND_IMAGE穷尽其余第二radical，并证明其对全部原boundary的cross消失；r0由已审progression末端公式提供同一结论；
4. SECOND_IMAGE_FOUR_LAYER_INTERFACE的Cauchy–Binet引理直接给(1)。

这条链完全保留原B⁰、shared boundary、真实source权重、全部更深内部Smith指数以及所有新numerator primes。无需假定任何H_corner单位，无需另一个嵌入也满足周期关系，无需顶部R为单位。

全素数使用时，在此p≡1子带把(1)与旧完整理想upper逐place取min；其它剩余类可用已审全类两层upper或已另证的rank-t界，其余所有素数原样保留。惯性p29的第二image失败禁止把(1)不加证明地扩至全剩余类。

(1)的显示基项在p≡1子带仍合计8k²+o(k²)，但这不包含剩余max(d−2,0)、其它classes与带外素数，不能由8<8log2+2π宣称最终预算成功。原猜想及所需完整小分母上界仍开放。
