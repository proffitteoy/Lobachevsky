# FIRST_LAYER_INCREMENT 独立审定

本组属于原 H_L^(2n) 正幂族：[第一层增量](GEOMETRIC_FIRST_LAYER_INCREMENT_ZH.md)、[M4端点有限和](GEOMETRIC_FIRST_LAYER_ENDPOINT_ZH.md)。不与另一 primitive W^nS_n 的实率交叉拼成范数证书。

2026-09-30。对象：[GEOMETRIC_FIRST_LAYER_INCREMENT_ZH.md](GEOMETRIC_FIRST_LAYER_INCREMENT_ZH.md)，SHA256 `6ca4acd98e682f169285003efc268c98af4a24c4d834700e436ff33ed119522e`。

**裁决：通过。** 全 M 的 period-free 增量成立；M=4 的完整单和、移动素数窗口及 raw valuation −1 成立。后者只涉及旧 H_L^(2n) 族，不可与 primitive-signed-saddles 的实率交叉拼接。一般 M 第一层的非零问题仍未解决。

## 1. 全 M 的微分恒等式及 period 消去

直接微分给 V(UH^(2n+1))=L(2n+1)T^L H^(2n)−L(2n+2)H^(2n+2)。另一方面 dP∧dT=−2V(P) dx∧dy，故 d[−P dT/(2g)]=V(P) dx∧dy/g，符号为正。

原三角形以 0→1→ζ→0 为正向边界；弦参数 v 由 1 指向 ζ。T=1−αv(1−v)，因此 −dT/(2g)=(1−2v)dv/[2v(1−v)]，与稿件 C 的规范一致。两径向边 H=0；顶点 H 的消失阶足以使截去小弧的贡献趋零。弦上的 H^(2n+1) 含 v(1−v)，所以完整弦被积式是多项式，n=0 亦如此。

Stokes 后除以 L(2n+2)，再用 T^L/g=1/g−Σ_{j<L}T^j，得到

J_(n+1)=[(2n+1)/(2n+2)]J_n−[(2n+1)/(2n+2)]ΣM_nj−C_n/[L(2n+2)]。

由于 b_(n+1)/b_n=(2n+1)/(2n+2)，除以 b_(n+1) 后 J_0 的系数恰相消，留下稿件 Inc。这里确实核了最终操作后的原 period 系数，不是仅核尾积分。完整 A_n/b_n 由 A_0=0 的增量求和确定。

## 2. M=4 的全部常数

此时三角形为 x,y≥0、x+y≤1，H=2xy。标准 simplex 矩给 I_n=4^n(2n)!²/(4n+2)!，并给

M_n0=I_n，M_n1=(2n+1)I_n/(4n+3)。

弦上 x=1−v、y=v、U=1−2v。故 C_n=4^n∫₀¹v^(2n)(1−v)^(2n)(1−2v)²dv=2(2n+1)I_n/(4n+3)。代入 Inc，括号因子为 2(3n+5/2)/(4n+3)，再除 b_n，恰得到 D_n=16^n(2n)!(n!)²(6n+5)/(4n+3)!。归一化 n=1 为 −5/6；raw A_1 则为 −5/12，两者没有混淆。

## 3. 唯一双层项和真实 raw 单层

在给定窗口中 j<n<p，且全部 factorial 参数小于 p²。忽略线性分子只可能低估 valuation，factorial 部分的赋值为 floor(2j/p)−floor((4j+3)/p)。

- j<(p−1)/2 时，4j+3<2p，赋值至少 −1
- j=(p−1)/2 时，赋值为 −2，分子 6j+5=3p+2 是单位
- j>(p−1)/2 且 j<n 时，2j≥p、4j+3<3p，赋值至少 −1

最后一个严格界由 n≤ceil((3p−3)/4) 对 p mod4 的两种情况分别直接得到。因此完整和不可能消掉唯一 −2 项。

写 h=(p−1)/2。Wilson 给 16^h≡1、(2h)!≡−1、(h!)²≡(−1)^(h+1)，而 (2p+1)!/p²≡2，所以 p²D_h≡(−1)^h。窗口内 b_n 的 valuation 恰为 1，故

pA_n≡−(−1)^h(b_n/p)≠0 modp。

这证明的是未除 b_n 的 raw valuation −1。固定非零整数关系系数只须排除其有限素因子。对固定 n，窗口端点相差的 O(1) 不影响 PNT，真实分母下界为 (2/3)n+o(n)。这段中央 carry 已消去 raw 双层，故没有重复计算第二份素数成本。

## 4. Frobenius 缺陷与范围

令 a=1−ζ，z=1−av。在未分歧素数处 σ_p(ζ)=ζ^p。由 binom(p,j)/p≡(−1)^(j−1)/j，交叉项贡献 −L_p(av)；最高项之差为 [1−ζ^p−a^p]v^p/p≡L_p(a)v^p。因此稿件有限 logarithm 恒等式正确。

它只是完整求和前的精确中间项，不能据此宣布最终第一层等价于某个 Fermat quotient，更不能假定其非零分布。原文保留了这个限制。该审定没有为一般 M 或新的 primitive 辅助数填补算术预算。

## 最终状态版读回

正文仅更新审定状态及链接，数学未变。已读回最终源 SHA256 `045aee98a92097d27c0a98110c5506fd50aef26ec06e6b02657896ae3dd5e63b`，上述裁决保持。
