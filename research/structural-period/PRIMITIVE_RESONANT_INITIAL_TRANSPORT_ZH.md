# 同一 primitive 系数的首个 carry：固定初态与两极点逆传递

2026-09-30。独立新稿，已通过独立审读，见 [PRIMITIVE_RESONANT_INITIAL_TRANSPORT_REVIEW_ZH.md](PRIMITIVE_RESONANT_INITIAL_TRANSPORT_REVIEW_ZH.md)。结果是实际系数残量的精确有限维运输，不是把 circle Frobenius 秩当作完整 raw 分母判据。

## 0. 结果

令 d=R+1，A=4−X²，W=Af²。原已审 circle 矩阵为 𝔄(n)，S_{n+1}=𝔄(n)^−1 S_n。本文构造三个固定有理矩阵 B∞,U,V，证明

**𝔄(n)^−1=B∞+U/(2n+1)+V/(2n+2)，且 U 可逆。** (TwoPole)

因此逆传递的有限参数极点只有 −1/2、−1。原 𝔄 的其它 determinant 极点在逆系统中只是可能的秩下降。

令 h=(p−1)/2，ε=(−1)^h，F=Af。对 F 的每个根 α，首个 carry 之前的实际原系数满足

**S_h(α) ≡ ε F′(α)/F′(α)^p mod p。** (Initial)

这唯一确定 degree≤R 的 S_h mod p。它是一个只依赖 p mod lcm(4,T) 的固定有理多项式的约化，不需再做长度随 p 增长的 Hermite 余式。

因此首个 nonkernel 残量与随后整段运输为

**pS_{h+1}≡U S_h，
 pS_{n+1}≡B(n)(pS_n)， h+1≤n≤p−2。** (Transport)

固定矩阵与固定初态均显式；乘积长度仍随 p 增长，不能由此自动给素数密度或 fixed-degree 代数边界值。

## 1. 固定 degree Hermite 反解

把 degree<d 的多项式空间与其系数列等同。为避免与原权重 Q_n 混名，记新 CRT 商算子为 𝒬_n(P)。令 k=2n+1，

𝒯_n(Q)=AfQ′+k(Af′−Xf)Q，G=Af′−Xf。

要构造 degree<2d 的 𝒬 使

P−𝒯_n(𝒬) 被 W=Af² 整除。

在 f 的每个简单根 α 处，必须且只须

𝒬(α)=P(α)/(k A(α)f′(α))，

𝒬′(α)={P′(α)−k[A f″−3Xf′] (α)𝒬(α)}/[(k+1)A(α)f′(α)]。

在两个端点 β=±2，只须

𝒬(β)=−P(β)/(k β f(β))。

这些是 R 个双节点与2个单节点，共2R+2=2d 条独立 Hermite 条件。因 f 与 A 互素且平方自由，唯一 degree<2d 的解存在。所有节点与数据 Galois 相容，所以系数在 Q(n)。

更具体，定义固定线性算子 Q_0,Q_1：

- Q_0(α)=P(α)/(Af′)(α)，Q_0′(α)=0，Q_0(β)=−P(β)/(βf(β))
- Q_1(α)=0，Q_1(β)=0，
  Q_1′(α)=[P′−(Af″−3Xf′)P/(Af′)] (α)/(Af′)(α)

则

**𝒬_n(P)=Q_0(P)/k+Q_1(P)/(k+1)。** (CRT)

这直接核对全部值与一阶导数，不要求先猜矩阵的 pole 位置。

## 2. 两极点分解与 U 可逆

置

B(n)P=[P−𝒯_n(𝒬_n(P))]/W。

商是 degree<d 的多项式。逐 circle 区间积分 exact 项消失，得 M_n=M_{n+1}B(n)。与原 M_{n+1}=M_n𝔄(n) 及 M_n 可逆合并，B(n)=𝔄(n)^−1，初先对整数 n≥0 成立，再成为 Q(n) 恒等式。

展开 (CRT)，得到固定多项式线性映射

B∞P=[P−G(Q_0(P)+Q_1(P))]/W，
UP=−Q_0(P)′/f，
VP=[GQ_1(P)−AfQ_1(P)′]/W。

各分子确可整除：Q_0′ 被 f 整除；Q_1 在 A 和 f 的全部根为0，故 Q_1=AfZ，deg Z≤R−1，进一步

VP=𝒟(Z)=XZ−AZ′。

其余 B∞ 的整除性由整个 (CRT) 恒等式按 k 的部分分式比较得到。由此证明 (TwoPole)。所有固定矩阵的系数分母只涉及固定 Hermite 节点资料。

若 UP=0，则 Q_0(P) 为常数 c。在 f 根与端点的值条件合起来说明 P−cG 在 Af 的全部 d+1 个根为0。但 deg(P−cG)≤d，因此 P=cG。G 的最高项为 −dX^d，而 deg P<d，故 c=0、P=0。于是 **U 在整个 d 维空间可逆**，并在保持的偶子空间上也可逆。

本结论不声称 V 可逆或给其秩。det B 在 n=−1 的净 pole 阶并不等于 V 的秩，不能用 determinant 代替该问题。

## 3. 原 angular primitive 的精确增量

把原 S_n 代入构造，有

S_n=W S_{n+1}+𝒯_n(𝒬_n(S_n))。

故 Q_{n+1}−Q_n=−W^n𝒯_n(𝒬_n(S_n))。直接微分恒等式为

𝒟(fW^n Q)=−W^n𝒯_n(Q)。

而特征零的 𝒟 在多项式上核为0。因此

**P_{n+1}−P_n=fW^n𝒬_n(S_n)。** (PrimitiveIncrement)

这是同一原 primitive 的精确多项式恒等式。它给 relative triangle n-shift forcing 的固定 degree 商输入。要转成 raw A 的增量，还必须保留实际齐次化 m_n 的改变及径向/弦项；本文不将 angular 恒等式直接当作积分边界已消失。

## 4. 首个 carry 前的固定初态

取好奇素数 p∤2T，h=(p−1)/2，ε=(−1)^h。P_h 与 Q_h、S_h 在 p 处整：已审系数格只含 L_{p−1}；W^h 的首项是单位，所以除法不添 p。

在光滑 conic y²=A 上，

Q_h dX/y=dX/y−d(yP_h)。

Cartier 杀 exact，且

C_p(dX/y)=C_p(A^h dX)/y=ε dX/y，

因为 deg A^h=p−1，唯一可抽取的系数 [X^(p−1)]A^h=ε。另一方面，2h=p−1 给

W^h S_h dX/y=(yf)^p· S_h dX/(Af)。

所以

**C_p(S_h dX/F)=ε dX/F，F=Af。** (ResidueEq)

S_h/F 是真分式，F 平方自由。Cartier 在每个简单 pole 处把 residue 变为其 p 次根；等价地使用 Frobenius twist 不开根。比较 (ResidueEq) 在 α 处的 residue：

(S_h(α)/F′(α))^(1/p)=ε/F′(α)，

这正是 (Initial)。此论证在代数闭包中核验，再由 Galois 相容下降；不对未知 period 关系作任何共轭。

## 5. 特征零固定初态的显式定义与次数

固定一个类 β∈(Z/TZ)^× 及 ε∈{±1}，其中 ε 由 p mod4 决定。σ_β 是 cyclotomic 系数域上的相应自同构。定义 J_{β,ε}(X) 为 degree<R+2 的唯一插值多项式，其值为

J_{β,ε}(α)=ε F′(α)/σ_β(F′(α))， α遍 F 的根。

端点 ±2 固定。全部资料在 abelian cyclotomic 域内且相互 Galois 相容，故 J_{β,ε}∈Q[X]。又

Σ_α J(α)/F′(α)=ε Σ_α 1/σ_β(F′(α))=0，

最后等号是 deg F≥2 的基本简单分式恒等式 Σ1/F′=0。因此插值的最高 X^(R+1) 系数为0，

**deg J_{β,ε}≤R。**

同样由根集合的正负对称和 F′ 的奇偶性，J 为偶多项式。它在端点的值为 ε，所以不为0。

对每个给定剩余类的好 p，F 的根在 p 下不碰撞，F′(α) 为局部单位。Frobenius 给 F′(α)^p≡σ_β(F′(α))，于是

**S_h≡J_{β,ε} mod p。** (FixedInitial)

这里的 p 同余由同一 degree≤R 的多项式唯一性得到，不仅是部分节点上的相等。固定矩阵和 J 的有理系数可有效计算，必要时把其有限分母素数另列为固定坏集合。

## 6. 完整首段 nonkernel 系数运输

取 p 足够大，使 p²>2m_n+2 对 h≤n≤p−1 成立，并避开固定矩阵系数分母及 det U 的素数。已审系数格使这些 n 的 pS_n 全部整。

在 n=h 时，2n+1=p、2n+2=p+1。因此

p B(h)≡U modp，

从而 γ_{h+1}:=pS_{h+1}≡U J_{β,ε}。由于 U 可逆、J 端点非零，这给首个 nonkernel 状态的直接非零证明。

对 h+1≤n≤p−2，2n+1、2n+2 均不被 p 整除，所以原精确 recurrence 可以合法约化为

γ_{n+1}=B(n)γ_n。

这不需要原 𝔄(n) 在该点可约化或可逆；B(n) 可以秩下降，原对象由明确初态指定。完整 central-carry 分类已证明实际 γ_n 不为0，但这种非零只属于系数残量，不是完整方向 raw A 的非零判据。

**禁止越过的范围：** 步 n=p−1→p 再遇到 2n+2=2p，需额外局部格与 lift 数据；本文没有直接跨过。更高 base-p 高位 a 也不能仅把本首段周期复制过去。

## 7. 对下一步的具体意义

这使首段 nonkernel 的 circle 系数部分从随 p 增长的首一余式，变成：有限固定 J、固定三矩阵、合法有限维运输。再接同一 triangle 的 relative forcing，即能构造同对象的带源系统，而不是借旧 H_L 系统替代。

仍缺的真实算术命题是该带源系统的指定 q 方向边界配对在移动素数窗口中的非零分布。有限维并不蕴含该分布；CIRCLE_RELATIVE_FROBENIUS 的零矩阵窗口和实际双层反例继续适用。本文未得到一般 nonkernel 密度、完整第一 copy 密度或主猜想。
