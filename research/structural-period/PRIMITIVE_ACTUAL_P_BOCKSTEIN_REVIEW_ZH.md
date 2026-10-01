# ACTUAL_P_BOCKSTEIN 独立审读

2026-10-01。审读源 `PRIMITIVE_ACTUAL_P_BOCKSTEIN_ZH.md`，SHA256：
`cc8956de4c53625ec95c9063ad0b2009cbc53c6c745a51a3cda24858342e9b58`。

## 裁决

全文通过。真实除 p 的 Bockstein 包含 F U′，降参恰在整数/半步两个算子间闭合。它与形式 ε 的乘法型 Bockstein 有明确区别，不能互代。本文没有把圈算子闭合误认为完整 triangle period/log 配对已闭合。

## 逐式核验

1. 模 p 的 kernel 生成元 Q=A^αf^β 满足 Q′/Q=−uA′/A−vf′/f。M=A^(p−1−α)f^(p−1−β) 给 MQ=F^(p−1)，且 MT(B)=(MFB)′，所以 coefficient Cartier 的 ℓ 确杀 image。
2. 对每个闭纤维，若 F 非零，整数指数 gauge 到普通 derivative；若在 F 的简单根处，unit gauge 后为 s∂−m，m∈{0,…,p−1}，在 k[s]/s^p 上 rank p−1。Q、M 在各根的指数均小于 p，故为本原向量。由此 kernel/cokernel 整个 F_p[Z] 格均自由rank1，所写正合列不只在分式域成立。
3. 改 lift Y→Y+pZ₀，只使 T(Y)/p 增加 T(Z₀)，被 ℓ 杀掉。这证明 Bockstein 的 lift 独立性，且没有把它误说成 F_p[Z]-线性。
4. 实际乘积微分中 ∂X^p=pX^(p−1)；乘M后第一项是 F^pX^(p−1)U′(X^p)，Cartier 恰给F(Z)U′(Z)。这正是形式参数 deformation 中不存在的导数项。
5. 另外两项由 C(A^(p−1)A′)=A′(Z)、C(f^(p−1)f′)=f′(Z) 给出。这是 Cartier 固定 logarithmic differential 的系数形式；提出另一因子的 p 次幂不加相位或符号。
6. δ=0：低b≤h有 α=h−b、β=p−2b−1，得到 a+1/2、2a+1；高b>h有 α=(3p−2b−1)/2、β=2p−2b−1，得到 a+3/2、2a+2。
7. δ=1：低b≤h−1有 α=h−b−1、β=p−2b−2；高b≥h有 α=(3p−2b−3)/2、β=2p−2b−2。b=h与b=p−1两端均单独核准。统一阈值正是 δ′=1_(b+δ>h)，没有遗漏末位carry。
8. 对 w=A^(n−1/2+δ)f^(2n+δ)，(FYw)′/w 的 A′f 与Af′系数恰为 n+1/2+δ、2n+1+δ。这核定半步权重是原低阶整步权重乘Af，而不是自动拥有原 primitive 端点及period coefficient1的对象。

## 算术与周期范围

圈 Bockstein 的两态闭合是严格的有限算子接口。triangle 降参后仍可能有 P(X_a)不为0，因而原完整公式中的 (2−H_m−log(2−X_a))P(X_a) 必须保留。正文明确列出 period系数、log端点、代数/harmonic与弦资料，也没有共轭未知period关系。

形式重复低阶算子本身不是高阶 Bockstein spectral sequence 全部 differential 的证明。本文保留了 lift比较、实际齐次化、forcing及原q方向配对的验收条件，因此可以作为下一步同对象完整Cartier系统的输入；不提供尚未证的 nonkernel密度或第一copy非零分布。

## 终版精确读回

最终源 `ac14c00a867e1adf28014ecc0a114df2d8d95dcf82d693e19286046790eead48` 已读回。将首段日期与审定状态句恢复原文后，SHA256 恰回到上述 `cc8956de…`，故数学正文逐字不变。源审成对通过并冻结。
