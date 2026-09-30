# M4 首层端点的完整有限和及文献适用边界

本组属于原 H_L^(2n) 正幂族：[第一层增量](GEOMETRIC_FIRST_LAYER_INCREMENT_ZH.md)、[M4端点有限和](GEOMETRIC_FIRST_LAYER_ENDPOINT_ZH.md)。不与另一 primitive W^nS_n 的实率交叉拼成范数证书。

2026-09-30。独立补充，已通过独立审读，见 [GEOMETRIC_FIRST_LAYER_ENDPOINT_REVIEW_ZH.md](GEOMETRIC_FIRST_LAYER_ENDPOINT_REVIEW_ZH.md)。不改已提交 FIRST_LAYER_INCREMENT。以下是原 raw A 的精确剩余同余；尚无非零分布结论。

## 1. 完整端点公式

设奇素数 p≥5，h=(p−1)/2，沿用增量稿的

A_h=−b_h Σ_{j<h}D_j，D_j=16^j(2j)!(j!)²(6j+5)/(4j+3)!。

此时 b_h 为 p 单位，D_j 只有单层分母。真正贡献 pA_h 的项是 ceil((p−3)/4)≤j<h。令 k=h−j，则 1≤k≤floor((p+1)/4)，Wilson 逐项给

pD_{h−k} ≡ 2(h!)² (3k−1)(k!)²(4k−2)!/((2k)!)³ mod p。

证明所需四式为

16^{h−k}≡16^{−k}，
(2h−2k)!≡−1/(2k)!，
(h−k)!≡h!(−4)^k k!/(2k)!，
(4h−4k+3)!/p≡1/(4k−2)!。

最后 (h!)²≡(−1)^{h+1}、b_h≡(−1)^h，故整个 prefactor 消去：

**pA_{(p−1)/2} ≡ 2 Σ_{k=1}^{floor((p+1)/4)} (3k−1)(k!)²(4k−2)!/((2k)!)³ mod p。** (Endpoint)

各分母均为 p 单位。这是完整和，包括原来所有同阶项，不允许由逐项单位断言总和单位。等价项形为

2(3k−1)(k!)²(4k−2)!/((2k)!)³
 = (3k−1)/(2k²) · binom(4k−2,2k−1)/binom(2k,k)。

因此 endpoint 的 raw v_p(A)=−1 当且仅当 (Endpoint) 右侧非零；右侧为零时原 A 在 p 处整。本文没有证明其对无限素数非零，更没有密度断言。

## 2. 一手有限 polylog 文献的实际覆盖范围

已读 Mattarei–Tauraso, *Congruences for central binomial sums and finite polylogarithms*, arXiv:1012.1308v6，特别引言及 §§5–6：
https://arxiv.org/html/1012.1308v6

其核心输入是完整 p−1 截断的 pΣ t^k/[k^d binom(2k,k)]，用 Dickson 多项式恒等式转成有限 polylog；本文残余另外含 binom(4k−2,2k−1)，且截断约 p/4。尚未构造一个保持全部边界项的变换将其送入该定理。故不能把这里的有限和直接识别成 Fermat quotient、Euler 数或 finite dilog 特殊值，亦不能援引这些对象的分布来填满第一层。

## 3. 与实率稿配对时的对象限制

LARGE_PRIME_PROFILE 与 SECOND_LAYER_DENSITY 当前处理 H_L^{2n} 族。primitive-signed-saddles 则处理 W^n S_n 的实际次数齐次化。对于 p≤2n，后者 S_n 的 n 依赖系数与其局部分母必须一起进入 profile；仅用 p>2n 的 primitive 整性不能覆盖这一段。两个族各自的精确结论不能交叉拼成同一辅助数的净量。
