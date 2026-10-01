# GENERIC_P_STEP 独立审读

2026-09-30。审读对象 `PRIMITIVE_GENERIC_P_STEP_ZH.md`，源 SHA256：
`d85fecc030f82aa18f76b2a1145cf3fb5f889f15c359b49278c92c2e08b29f79`。

## 裁决

全文主链通过。它给同一 circle quotient 的 generic p 步精确谱以及实际整数参数的共振失配，不给 triangle raw 的非零密度。§0.1 的“无重谱点”建议写成“g 的互异根”；W(x_i) 可以重复，半单性仍成立。

## 独立核验要点

1. 对 ∇=∂+aℓ，特征 p 的 p 次交换子恒等式给 ∇^p 与所有乘法算子交换，故为乘法；其乘子是 a 的 degree≤p 多项式，首项 ℓ^p a^p。a∈F_p 时，在 y²=A 可分扩张中作 (yf)^a gauge，∂^p=0，因此乘子正是 (a^p−a)ℓ^p。没有把 t 超越的情形误作零 p-curvature。
2. 在 k(X)/k(X^p) 的 p 维空间上，det∇ 的 p 次幂等于该标量的 p 次幂；Frobenius 单射给 det∇ 本身等于该标量。乘 F 的纯不可分 norm 为 F^p，得到 det T=−(a^p−a)g(Z)。符号为负，p 奇是关键。
3. generic t 下最高项 −(k+d(2t+1)) 不为0，逐 degree 消元证明同一 quotient 的基为1,…,X^(d−1)。p 阶 k[Z] presentation 的 Smith invariant factors 乘积为 monic g/d，故乘 Z 的特征多项式如此；并未把线性像误作多项式理想。
4. F W′/W=−2g，所以 T_t(WQ)=W T_(t+1)(Q)。列矩阵的真实复合顺序是 A(t)A(t+1)…A(t+p−1)。其作用为乘 W(X)^p=W(Z)，故 characteristic polynomial 是所写 resultant。
5. 独立约分 Dixon determinant：两个线性因子的 F_p 周期乘积各给2(t^p−t)，分母2d个因子各给2d(t^p−t)。总常数是4^(d+1)/(2d)^(2d)=4/d^(2d)，再乘 V³Δ²。该运算仅在有理函数域，不能先取实际整数 t 做0/0。
6. 实际 a∈F_p 时可在原有理域取 H=A^e f^a，2e=a，T=F H^−1∂H。∂ 的核是 F_p(X^p)，所以 rank p−1。cokernel 至少有自由 k[Z] rank1，其 F_p 维数无限；generic d 维 quotient 不是普通特化的完整对象。
7. t=b+ε 给 a^p−a=2(ε^p−ε)，det T=2ε(1−ε^(p−1))g(Z)。只在倒 g 后可直接读为 ε-adic determinant valuation1。正文没有从 determinant 猜完整 lattice、minors 或原指定 raw 向量赋值。

## 引用及结论边界

Katz 原文 Theorem7.2 的 relative 指基底 Frobenius twist。这里核心公式已有自足证明，引用不承担尚未构造的 triangle pair 边界运输。§5对已审 circle exact / nonkernel 桥与正在建立的 relative forcing 的使用保留了对象和边界；没有用 generic eigenvalue 非零替代 q 方向真实配对。

因此本稿可作为后续 ε-Smith 与带源系统的准确输入。它不证明第一/第二 copy 的一般密度，也不改变主猜想未证的状态。

## 最终状态版读回

已读回源 `dbd26869c18707bcceb1fad7d5b9f522dad54666f66e000296743838c7b11ddb`。仅改审定状态/链接与 g 的互异根措辞；数学正文保持上述审定结论。源审成对冻结。
