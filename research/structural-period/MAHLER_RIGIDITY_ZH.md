# Mahler 零量刚性路线：全分母精确编码及正周期约束

2026-09-30。只研究一般结构；没有有限扫描、PSLQ 或误差预算。

**结论：得到任意 N、任意有符号整数方向 q 的精确 Mahler 编码；但它是圆分系数有理函数，不是可使用 Kronecker 刚性的整数多项式。对这一具体三角形族，清分母、增加一个 Jensen 变量和取系数域范数三种标准修复的失败都可严格证明。没有证明所有潜在几何实现都不可能，也没有完成 Milnor 猜想。**

## 1. 文献中真正可调用的结构

Boyd 的多变量 Kronecker 定理刻画非零整数 Laurent 多项式的 m(P)=0：除符号与单项式外，P 是一元圆分多项式在单项式上的乘积。原论文为1981年，陈述另经作者1998年 §1A 核对。这个定理不适用于一般有理函数或仅指定嵌入下的代数系数多项式。[S1]

Boyd–Rodriguez-Villegas 的二重对数公式把 Mahler 量写成几何指定链的 regulator：Jensen 所选链来自 |y|=1、|x|≥1，端点符号由进出方向决定。它并非允许任意有符号 Bloch 类自由指定为正 Jensen 链。[S2]

2026年的 Hokken–Mehrabdollahei–Ringeling，Theorem 4.1、Remark 4.2，给出奇二次角色的圆分系数有理函数实现；Remark B 明确区分仍开放的整数系数弱/强 Chinburg 问题。[S3] 以下将其三角形思路写成任意 q 的全分母公式，并独立证明核心恒等式。

## 2. 一个自足的三角形 Mahler 恒等式

对 0<s<2，令 G(s)=m(x+y+s)。Jensen 给

\[
G(s)=\frac1{2\pi}\int_0^{2\pi}\log^+|s+e^{it}|\,dt.
\]

置 s=2sinθ，0<θ<π/2。积分的正区间为 |t|<β=π/2+θ。边界处 integrand=0，所以对 s 微分没有边界项。利用

\[
\frac{d}{dt}\arg(s+e^{it})
=\operatorname{Re}\frac{e^{it}}{s+e^{it}},
\]

及 arg(s+e^{iβ})=π/2−θ，得到 G′(s)=2θ/(πs)。再用 G(0)=m(x+y)=0，以及 D(e^{2iθ})′_θ=−2log(2sinθ)，得

\[
\boxed{G(2\sin\theta)=\frac{2\theta}{\pi}\log(2\sin\theta)
+\frac1\pi D(e^{2i\theta}).}\tag{1}
\]

这也是 Cassaigne–Maillot 三角形公式的等腰情形；以上推导不依赖其一般版本。特别地，G(s)>0：在 x 接近1的开弧上 |s+x|>1。

## 3. 任意有符号 q 的精确全 N 实现

令 N≥3，I_N={a:0<a<N/2,gcd(a,N)=1}，q∈Z^{I_N}。有理 q 先清除共同分母。取

\[
s_a=2\sin(\pi a/N)>0,\quad K=\mathbb Q(\zeta_{4N}),\quad H_a(x,y)=x+y+s_a,
\]

\[
\alpha_q=\prod_{a\in I_N}s_a^{-2a q_a},\qquad
\boxed{R_q(x,y)=\alpha_q\prod_{a\in I_N}H_a(x,y)^{Nq_a}\in K(x,y)^\times.}\tag{2}
\]

由 (1)、m 的加法性和 D(ζ_N^a)=2Λ(πa/N)，所有额外对数项精确抵消：

\[
\boxed{m(R_q)=\frac N\pi\sum_aq_aD(\zeta_N^a)
=\frac{2N}\pi\sum_aq_a\Lambda(\pi a/N).}\tag{3}
\]

所以假定关系确实蕴含 m(R_q)=0。这里没有缺少标量或隐藏对数项。

然而，对任何非零假定关系 q，由 Λ(πa/N)>0 可知 q 同时有正、负坐标。s_a 在 I_N 上严格递增，因而 H_a 是两两不同的不可约线性因子。于是 (2) 的负指数不能相互约掉：R_q 既不是多项式，也不是 Laurent 多项式。

写 R_q=P_q/Q_q，其中

\[
P_q=\alpha_q\prod_{q_a>0}H_a^{Nq_a},\qquad
Q_q=\prod_{q_a<0}H_a^{-Nq_a}.
\]

零关系只给 m(P_q)=m(Q_q)。而 Q_q 非常数，且每个 G(s_a)>0，所以 m(Q_q)>0。清分母没有得到零量多项式。

一个更简单的普遍警告是 m((x−2)/(x+2))=0，但这个整数系数有理函数不是圆分对象；两个多项式的 Mahler 量都等于 log2。甚至 (x−2)/(2x−1) 在单位圆上处处模长1，仍有非圆分零极点。零有理函数量没有 Kronecker 型多项式刚性。

## 4. 增加变量强制正性：准确出现的是绝对值修正

对任意非零多项式 P,Q（可有多个原变量），新增变量 z。直接对 z 用 Jensen，归一化 Haar 测度记为 μ，得

\[
m(P-zQ)=m(Q)+\int\log^+|P/Q|\,d\mu
=\frac{m(P)+m(Q)}2+\frac12\int|\log|P/Q||\,d\mu.
\tag{4}
\]

若 m(P/Q)=0，那么

\[
\boxed{m(P-zQ)=m(Q)+\frac12\int|\log|P/Q||\,d\mu.}\tag{5}
\]

“有符号积分为0”没有让右端绝对值项消失；需要强得多的逐点模长恒等式。

### 三角形族中修正项对每个非零 q 都严格正

R_q 只依赖 w=x+y，且作为 w 的有理函数，在 w=−s_a 处的阶为 Nq_a。q≠0 保证它非常数。

映射 T²→C，(x,y)↦x+y，像是闭圆盘 |w|≤2。每个内部非特殊点都有非空开集逆像，Haar 推前在圆盘内部具有正密度。若 |R_q(x+y)|=1 几乎处处，则连续性先使 |R_q(w)|=1 在避开有限零极点的某个开圆盘上成立；开映射定理迫使 R_q 为常数，矛盾。

因此

\[
\boxed{q\ne0\Longrightarrow
\int_{T^2}|\log|R_q||\,d\mu>0.}\tag{6}
\]

在假定关系下，(5) 不仅不能证明零量，反而严格给 m(P_q−zQ_q)>m(Q_q)>0。这完整排除了对 (2) 使用“清分母后加一个变量制造正 Jensen 链”的修复；结论对所有 N 和 q 成立。

对有负坐标的 q，即使进一步对 P_q−zQ_q 取系数域范数，各共轭的 Jensen 公式也至少包含 m(σQ_q)>0，因此仍不能获得零量。清整数分母再乘正整数只增加其 Mahler 量。

## 5. 系数域范数不是忠实的单实周期下降

设 d=[K:Q]，r=|I_N|，S_0=Σ_aq_a，S_1=Σ_a a q_a。对所有 σ∈Gal(K/Q)，

\[
|\sigma(s_a)|^2=2-2\cos(2\pi ua/N),
\]

所以 |σ(s_a)| 均匀遍历 {s_b:b∈I_N}，每个出现 d/r 次。且 m(x+y−s)=m(x+y+s)。由 m(∏σR_q)=Σσm(σR_q) 精确得到

\[
\boxed{
m\!\left(N_{K/\mathbb Q}R_q\right)
=\frac dr\left[N S_0\sum_{b\in I_N}G(s_b)
-2S_1\sum_{b\in I_N}\log s_b\right].}\tag{7}
\]

它只保留 q 的两个整数统计 S_0,S_1；一般 r>2 时，远不足以忠实保留原方向。指定 m(R_q)=0 并不蕴含 (7)=0。

更强的是反向信息丢失有严格无穷族反例：对任意素数 N≥7，取 q_1=−1、q_2=2、q_3=−1，其余为0。则 S_0=S_1=0，所以范数后的 Mahler 量为0。但 Λ 在 (0,π/2) 严格凹，因为 Λ″(θ)=−cotθ<0。因此

\[
2\Lambda(2\pi/N)-\Lambda(\pi/N)-\Lambda(3\pi/N)>0.
\tag{8}
\]

也就是说，范数零量甚至发生在一个已知严格非零的原周期组合上。对这一族，取系数域范数无法作为“零量 iff 原关系”的检测器。

## 6. 正 Jensen 链与任意有符号 Bloch 类的区别

通常的两变量 Jensen 分解，把一个整数多项式写成关于一变量的根分支，给 m(领先系数)+Σ∫log^+|根分支|。每项非负，选入的弧及定向由几何决定。regulator 边界上的 ± 符号来自这些弧的进入与离开，不能逐项自由指定。[S2]

对特别的 P(x,y)=p(x)y−q(x)，其中 p,q 是互素圆分多项式，置 f=log|q/p|。因为 m(p)=m(q)=0，Jensen 直接给

\[
m(P)=\frac12\int_{T}|f|\,d\mu.\tag{9}
\]

因此零量要求 |p|=|q| 在圆上恒成立。p,q 的非零根全在圆上，互素性排除零极点抵消；任何这样的根都会使 |q/p| 趋于0或∞，与模长恒1矛盾。故仅剩单项式比值 ±x^k，对应广义圆分多项式。这是此类中的真实零到形式刚性，但其前提是已经得到正 Jensen 量 (9)，不是任意有符号 dilogarithm 和。

Boyd–Rodriguez-Villegas (I), Proposition 1 的端点是 |q/p|=1 的奇重数交点，环上次序导致交替符号；§6 进一步说明可用分子、分母和交点位置受到限制。[S4] 因此论文的正向计算公式不是任意有符号 q 的逆实现定理。

乘积、多项式正整数幂和 torus 单项式变量代换保持非负 Mahler 量；负系数通常要求取商。不存在对全体 q 可加、保持 m(P_q)=正固定倍数·ev(q) 的非平凡整数多项式赋值：对 q 与 −q 同时使用非负性即矛盾。非线性或仅在特定 cone 上的实现不被这一简单论证排除，但必须另证。

## 7. 真正尚缺的实现定理

若这条路线要完成 Milnor 猜想，需要不依赖未知周期值的全 N 构造，至少同时保证：

1. 从固定有符号 q 的假定关系，得到一个非零整数 Laurent 多项式 P_q 的 **单个** Mahler 量为0；不能只是 m(P)=m(Q)
2. 构造对应几何所需的正 Jensen 链，不是任意有符号 regulator cycle
3. 若 Kronecker 刚性使 P_q 广义圆分，则可从构造反推 q 是形式分布零类；否则 P_q=1 的无信息构造也会满足“零量”
4. 系数域下降不丢失指定实坐标，且所有标量/对数修正被准确计入

本轮没有得到满足这些条件的新构造。以上只严格排除三角形编码的标准修复及未经证明的加性正实现，不声称排除任何未来 Mahler 几何方法。

## 8. 原始来源与核查范围

[S1] David W. Boyd, *Kronecker’s theorem and Lehmer’s problem for polynomials in several variables*, Journal of Number Theory 13 (1981), 116–121，DOI https://doi.org/10.1016/0022-314X(81)90033-0 。原始元数据/摘要已核对，未声称全文审读。定理陈述另从作者 *Mahler’s Measure and Special Values of L-functions*, Experimental Mathematics 7 (1998), 37–82，§1A 印刷页40核对：https://www.emis.de/ft/51918 。

[S2] Boyd–Rodriguez-Villegas，附录 Dunfield，*Mahler’s Measure and the Dilogarithm (II)*，arXiv:math/0308041v2，2005-11-21。已读 §2，PDF页5–7，公式(4)–(17)、Theorem1；Jensen链是 |y|=1、|x|≥1 的几何链：https://arxiv.org/pdf/math/0308041 。未声称任意 Bloch 类都能反向实现。

[S3] David Hokken, Mahya Mehrabdollahei, Berend Ringeling，*Relating Mahler measures and Dirichlet L-values: new evidence for Chinburg’s conjectures*，arXiv:2603.20820v2。首版2026-03-21，v2上传2026-04-27，PDF内文日期2026-04-29。已读 RemarkB、§4 Theorem4.1及其证明（PDF页8–9）；其圆分系数有理函数特例启发本文(2)，不是整数多项式实现。https://arxiv.org/pdf/2603.20820 。

[S4] David W. Boyd, Fernando Rodriguez-Villegas，*Mahler’s Measure and the Dilogarithm (I)*，Canadian Journal of Mathematics 54(3) (2002), 468–492。已读 Proposition1（印刷页470，PDF页3）与§6交点限制（页475–476）：https://frvillegas.github.io/pdf/frv-mahlers-measure-and-the-dilogarithm-i.pdf 。

正文(1)–(9)的相关全参数推导均已写出；不存在从网页摘要或数值表推断全 N 结论的步骤。不主张文献优先权。独立审定已完成：另一审定者逐项核对(1)的Jensen导数与积分常数、(2)–(3)的标量抵消、(4)–(6)的严格正修正、(7)的均匀Galois绝对值轨道和(8)的严格凹性反例，确认成立。审定也确认结论仅排除这些标准修复与加性正实现，不扩大为所有Mahler方法不可能。
