# FIRST_LAYER_ENDPOINT 独立审定

本组属于原 H_L^(2n) 正幂族：[第一层增量](GEOMETRIC_FIRST_LAYER_INCREMENT_ZH.md)、[M4端点有限和](GEOMETRIC_FIRST_LAYER_ENDPOINT_ZH.md)。不与另一 primitive W^nS_n 的实率交叉拼成范数证书。

2026-09-30。对象：[GEOMETRIC_FIRST_LAYER_ENDPOINT_ZH.md](GEOMETRIC_FIRST_LAYER_ENDPOINT_ZH.md)，SHA256 `dbee2d24f0ab43eab2aa9c6db5ef7b4144047df31c1ed13cac62a24a96fe363e`。输入为已核 [FIRST_LAYER_INCREMENT](GEOMETRIC_FIRST_LAYER_INCREMENT_REVIEW_ZH.md)。

**裁决：通过。** Endpoint 是旧 H_L^(2n) 族、M=4、raw A 的完整精确同余。没有得到其对无限素数非零或正密度非零的定理。

## 1. 截断和 Wilson 符号

设 p≥5、h=(p−1)/2。j<h 时，2j<p，4j+3<2p，故 D_j 至多一层 p 分母。贡献 pA_h 的范围恰为 j≥ceil((p−3)/4)。换元 k=h−j 得 1≤k≤floor((p+1)/4)，没有遗漏边界项。

四个 factorial 同余逐项成立：

- 16^(h−k)≡16^(−k)，由 16^h=2^(2p−2)≡1
- (p−1−2k)!≡−1/(2k)!，由 Wilson 且 2k 偶
- (h−k)!≡h!(−4)^k k!/(2k)!，由 h−r≡−(2r+1)/2
- (2p+1−4k)!/p≡1/(4k−2)!

最后一式可写 m=p+1−4k，则 factorial 除 p 后是 −m!；Wilson 又给 m!≡−1/(4k−2)!，两个负号相消。所有逆元参数严格小于 p。

线性分子 6(h−k)+5≡2−6k。将它与 (2j)! 的负号合并，得到

pD_(h−k)≡2(h!)²(3k−1)(k!)²(4k−2)!/((2k)!)³。

原 A_h 还有 −b_h 因子。由 (h!)²≡(−1)^(h+1)、b_h≡(−1)^h，最终 −b_h(h!)²=1，故稿件 Endpoint 的整体正号和因子 2 均正确。

## 2. 完整和与 valuation 的等价

逐项恒等式

2(3k−1)(k!)²(4k−2)!/((2k)!)³
=(3k−1)/(2k²)·binom(4k−2,2k−1)/binom(2k,k)

直接约去 (2k)!=(2k)(2k−1)! 即得。各分母为 p 单位，但这不证明求和非零。由于原 A_h 已知 valuation≥−1，完整残余为零当且仅当 A_h 在 p 处整；残余非零当且仅当 valuation=−1。这是精确局部判据，没有无限素数结论。

## 3. 文献的实际输入与对象限制

独立打开并核读 [Mattarei–Tauraso, arXiv:1012.1308v6](https://arxiv.org/html/1012.1308v6) 的引言式 (2) 及 §§5–6 的构造说明：其输入为完整 p−1 截断的中心二项式倒数和，通过 Dickson polynomial 恒等式再化为有限 polylog。本文残余带有额外 binom(4k−2,2k−1)，截断约为 p/4。尚未给出保持边界项的精确转换，故不能直接套用该论文来宣称 Fermat quotient、Euler 数或有限 dilogarithm 的特殊值识别及非零分布。

这里只核查引用的适用范围，并非证明不存在进一步转换。

最后，旧 H_L^(2n) 和 primitive-signed-saddles 的 W^nS_n 是不同辅助数。后者在 p≤2n 时需重新计入随 n 变化的 S_n 系数及局部分母；p>2n 的整性不能跨过该窗口。两稿保留了这一界限，不能将本端点或增量窗口与新族的实率拼成净量。

## 最终状态版读回

正文仅更新审定状态及链接，数学未变。已读回最终源 SHA256 `126b48c3c6c8e290902d3f1dd78b7aac72f45eacb6780d79c48ebfc30e3eb832`，上述裁决保持。
