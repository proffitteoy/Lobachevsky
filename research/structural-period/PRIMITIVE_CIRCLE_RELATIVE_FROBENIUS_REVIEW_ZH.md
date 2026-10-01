# Circle Frobenius 桥与相对边界：独立审定

2026-09-30。正文 §§1–6 数学通过。审读版本 SHA256：d055b7e6ca14cf13c41a06046afbe3008b8657f35530b264eef3df9657c5f20a。没有从绝对 circle Cartier 推出 raw 单位或任何新一般密度。

## 1. 同一余式的 Bridge

对 H=f^(2n+1)D^n C 直接算

𝒟(H)=f^(2n)D^n[Df C′+(2n+1)(Df′+Xf)C]
      =−(−1)^n W^n𝒯_n(C)。

Θ 的定义是核项减 H，故 𝒟Θ 的号为 +(−1)^n。pQ_n=p+𝒟(pP_n)，约化后 p 常数消失，得到 W^n(pS_n)= (−1)^nW^n𝒯_n(C)。W 非零，多项式环消去合法；不在任何根值上求逆。pS_n 的 p 整性来自首项 ±1 的 W^n 长除。于是 Bridge 的对象和号均正确。

圈 exact 恒等式中的 AfCw_n=A^(n+1/2)f^(2n+1)C；逐项导数确给 𝒯_n(C)w_n。此步骤没有三角形弦边界信息。

## 2. 全参数 central-carry 矩阵

b=h+1+c 时 2b−1=p+2c、2b=p+2c+1，故 Carry 没有缺一个 y、f 或符号。半线性 Cartier 系数选取 ep−1；若使用到 Frobenius twist 的线性版本，零条件相同。

R=2r、d=2r+1 时，G=A^c f^(2c+1)S 是偶多项式，只有奇 e 可读。degree≤2dc+2R，c≤(p−3)/2 给 degree≤dp−R−3<dp−1，所以 e 只能是1,3,…,2r−1，至多 r 行，对 r+1 个偶系数。系数公式 H(j,l) 的 −2l 移位正确。degree<p−1 时整个矩阵为零，所述比例窗是严格整数窗的闭内子区间，不能仅当有限例外。

M=4 时 f=X，S 常数；G 奇，故 e 必偶。degree=4c+1≤2p−5 排除首个可能指数2p−1，因此整个 central-carry 圈算子确为零。

## 3. 完整 raw 边界与奇异步

§3 完整双层公式与已审 LARGE_PRIME_PROFILE 的 TopPrimitive 一致，径向小和 S_H 与圈多项式 S_n 已区分。Rem 的商项在圈上 exact，但不是经验证可丢弃的完整弦项。没有漏掉方向 q_aν_a 的最后配对。

由原 r(n) 的分子 ((2n+1)(2n+2))^(R+2)/(n+1)^2，及分母 j=1 对应 n+1/2、j=d+1 对应 n+1，约分后指数恰为 R+1、R−1。其余2d−2个分母因子在排除固定坏素数、p>2d 后互异，也不同于两个零点。R=1 时 n+1 指数0，正文已注明。完整 p 步轨道必碰到这些显示的零/极点；由此指出普通逐步模p相乘失效是正确的，但不排除另选整格。

## 4. prime L 的同一归一化与 M4 反例

prime L 下 f=U_(L−1)(X/2)，故 W(2cosθ)=4sin²(Lθ)。每一原 interval 的 sin^(2n) 平均都是 b_n；S_n=1/binom(2n,n) 恰满足全部 moment 条件，由原 uniqueness 得同一个 Hermite Q_n。平面上 h_M=2H_L，所以按 actual degree 齐次化后 F_n=4^nH_L^(2n)/binom(2n,n)=H_L^(2n)/b_n。

积分分解原式为 J_old=b_n ξ−A_old，除以 b_n 后才是 period coefficient 1 的 primitive 分解，故 A_primitive=A_old/b_n，没有更换 period 或 raw 归一化。

已读回 GEOMETRIC_FIRST_LAYER_INCREMENT_ZH.md §3：给定窗口内完整旧 raw 的唯一二层增量项推出 v_p(A_old)=−1，而 n<p≤2n 给 v_p(b_n)=1。因此同一 primitive raw 恰−2；不是把归一化增量的−2误报旧 raw。相同 n 又落 central-carry 的圈零矩阵窗，严格反驳该圈判据决定 raw 双层的推论。固定 n 的素数窗口与 (2/3)n+o(n) 的 PNT 账本正确，范围仅 M4。

## 5. 一手文献与术语

已读 Katz 原文 *Nilpotent connections and the monodromy theorem* §§5.0–5.1、Theorem7.2。光滑仿射 conic（p≠2）上的 Cartier exact-killing 与 Frobenius 提取满足其假设；本文亦给了直接系数证明，没有借用未核的 Gauss–Manin rank 或密度定理。

建议正文补明：Katz 的“relative Cartier”是相对于 base Frobenius 的术语，不自动构成三角形与其边界作为 pair 的 relative de Rham 运输。正文核心论证已保持这一界限，属于措辞澄清。

最终读回：正文仅更新审定状态/链接及 Katz 的 relative 术语澄清，符合审稿要求；最终正文 SHA256：8aa6fd0af424ef30afa2856450f7d6fa4e72588334720a4ba8d4680ab96fa876。数学审定通过并冻结。
