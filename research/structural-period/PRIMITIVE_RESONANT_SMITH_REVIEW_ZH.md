# 整格共振 Smith 与 Bockstein：第二次逐式审定

2026-09-30。审读正文 PRIMITIVE_RESONANT_SMITH_INDEPENDENT_ZH.md，SHA3308cbe7eae928e3fc06a468f7e203df706e3da1faf5b7bceda229698a4a2b67；全文数学通过。其自检实例已从正式正文移除，证明不依赖有限扫描。

## 1. 本原 kernel 与左泛函

α=[−c/2]_p、β=[−c]_p 给 Q′/Q=cg/(Af)，所以 T_bQ=0。Af 平方自由保证 Q 和 M 的各几何根重数均小于p，故其 F_p[Z] 坐标没有非恒定公因子。这里确实需要完整整格本原性，而非只在 F_p(Z) 上找到一个水平解。

MP=P^p/Q 导出 M T_b(Y)=(MPY)′，Cartier coefficient 杀掉 derivative，所以 ℓT=0。ℓ(X^i)=m_(p−1−i) 没有遗漏 wrap 项：i+j≤2p−2，只有 i+j=p−1 可被读取。因此 M 本原使 ℓ 满射。

c=0 时 H=Q=1 但 M=P^(p−1)；正文单独保留这一点，避免用 H/P 的 rational gauge 丢掉 P(Z) 的整格因子。

## 2. 全闭纤维的 rank

在 Z=a^p 纤维 P(a)≠0 时，单位 gauge 到 derivative 给 rank p−1。在 P(a)=0 时，先在原 u-adic 分式域中由 Q=u^m v 和 TQ=0 得单位 gauge，再约化 u^p，算子成为 wv(u∂−m)。其 p 个对角值 i−m 中恰有一个零。因此所有闭纤维 rank 恒 p−1。

由 PID 上 determinantal ideal/Smith 分解，所有 (p−1) 阶子式共同生成单位理想，cokernel 为自由 rank1。与满射 ℓ 合并给 exact sequence。正文没有把“共同生成单位理想”误说成每个指定余子式都是单位。

## 3. Bockstein 与完整 determinant

系数算子满足 C(h^(p−1)h′)=h′(Z)。正文的对数导数分裂域证明在一般 h 上成立；本对象可直接分 A、f 两项使用，不需 disc(g)。因此 C(gP^(p−1))=g(Z)，给 ℓ(T′Q)=−2g(Z)。

关于参数 c 的 determinant degree≤p，在全部 c∈F_p 上有核，最高项为−g(Z)c^p；于是完整 determinant 是−(c^p−c)g(Z)。它与 GENERIC_P_STEP 的独立 p-curvature/norm 推导一致。

伴随矩阵在整格上写成 λqℓ，需要 q、ℓ 均本原；正文已满足。Jacobi 导数给 2g=−2λg，故 λ=−1。这个符号和最终逆矩阵极部−qℓ/(2gε) 一致。

## 4. ε 完成环，而不是实际 p 格

常数项的整格 Smith 形保证可先取得 I_(p−1) 块。其 ε 形式逆存在于 F_p[Z][[ε]]；Schur 补的一阶系数是−2g，但仅此仍不够证明 exact εg 正规形。正文另外调用完整 determinant=2ε(1−ε^(p−1))g，才推出 Schur 补是 εg 乘形式单位，并将该单位吸收。这一关键逻辑已经完整。

未倒 g 时 cokernel 为 R/(εg)；倒 g 后才得到唯一 ε 因子。R=F_p[Z][[ε]] 不得无证据换成 F_p[[ε]][Z]，正文明确保留了完成环区别。

coker Bockstein=F_p[Z]/g 的维数d与乘Z特征多项式g/d无须 disc(g)；disc(g)只影响半单性，临界值 W(x_i)本身仍可重复。

本结果是特征p的参数形变。实际混合特征还出现 ∂(X^p)=pX^(p−1)，所以 ε-Bockstein 与真正除p后的系数 Bockstein 不是同一个运算。正文保留的 raw/lift/relative 边界限制是必要的，未由此给出 primitive raw valuation 或密度。

## 5. 文献定位

已核读 Katz 1970 §§5.0–5.1 与 Theorem7.2 的规范。该文的零 p-curvature descent 仅覆盖 Af≠0 的 gauge 开集，不自动提供本文跨 Af=0 的多项式格；正文通过所有闭纤维的 rank 补齐此点，适用范围准确。

最终读回：正文仅更新审定状态与本审稿链接，数学未变。最终正文 SHA256：bd3bc88b9421ae6579eec79195409f9203cd3d08126e4733efd4841dcc8b57af。全文通过并冻结。
