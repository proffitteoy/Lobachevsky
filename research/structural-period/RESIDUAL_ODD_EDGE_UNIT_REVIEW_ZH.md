# 奇素数边缘 residual 的无限 unit 子族：独立审定

同一 Catalan residual：[奇素数Gram模型](RESIDUAL_ODD_PRIME_BLOCK_MODEL_ZH.md)、[精确退化因子](RESIDUAL_ODD_HYPERGEOMETRIC_BOUNDARY_ZH.md)、[无限边缘unit子族](RESIDUAL_ODD_EDGE_UNIT_ZH.md)。一般Q(1)、高层Smith及二次规模奇部收益仍未证明。

2026-09-30。全文 §§1–4 通过。结论为每个素数 p≥41、B=(p+1)/2、S=1、p∤q 时，原同一 qR_{0,1} 的赋值恰−1。证明不依赖有限素数扫描。

## 1. 原窗口与归一化

p≥41 给 B≥21、S≤B/20；clean 窗不等式化成 p>5。d=1、n=h−1、γ=h−1、α=h−3，代入已审 Gram 归约恰为正文 D。原 residual 的全部被提出因子在 p 处均为单位，所以 D 非零确实意味着 v_p(qR_{0,1})=−1。

triple-binomial 的三个顶分别为 h+2、h、p−2。利用 binom(p−2,t+h)=(-1)^{t+h}(t+h+1)，外部 (-1)^{A+h} 变成 (-1)^A；所以正文 (2.3) 的精确符号及全部阶乘常数正确，而不只是非零等价。

## 2. 两个卷积及常数

C 的系数展开即 Σ(-1)^t binom(h+2,t)binom(h,t+1)。将 t binom(h+2,t) 写成 (h+2)binom(h+1,t−1)，可得加权部分为 −(h+2)C₂，故 E=(h+1)C−(h+2)C₂。

当 h=2k 时，目标奇数次只来自 (1−x)² 的 −2x 项，故 C=−2(-1)^{k−1}binom(h,k−1)，C₂=(-1)^{k−1}binom(h,k−1)。于是 E=−(3h+4) 倍该单位。h=−1/2 mod p 给 −5/2，正确。

当 h=2k+1 时，C=(-1)^k[binom(h,k)−binom(h,k−1)]，C₂=(-1)^k binom(h,k−1)。比值 binom(h,k−1)/binom(h,k)=k/(k+2)。代入 h=−1/2、k=−3/4，系数为 1/2−2·(−3/5)=17/10，正确。

两个分支所有 binomial 的阶乘参数都小于p，且 p≥41 排除2、5、17，所以所得值均为单位。原归约因此证明整个无限子族，没有 residue generic 假设。

## 3. 不能外推的范围

当前机制使用 d=1、S=1，使第三 binomial 退为一次多项式，其余两顶只差2。没有证明 d、S 与 B 同步增长的 unit 性，没有覆盖较宽窗口的 Cauchy-pole 边界，也没有估计一般 Q(1) 或高层 Smith 数据。故此无限非消去子族不能自动产生或排除 B² 奇部收益，更不决定 Catalan 或一般 Milnor/Lobachevsky 猜想。

数学审读版本 SHA256：1b9a8fe03cd623d03ddd8c37a0e44f1523c18589b04159edc3388d1aad7d72b0。

最终读回：正文仅更新审定状态/链接；BLOCK 另补同对象 tail-shift 差分步骤并修 (5.4) 乘法间隔，数学结论未变。最终正文 SHA256：3659ab79ce06d4aff91348e806cc6fc69f3a8a985907da8aee299108faf57b60。全文审定通过并冻结。
