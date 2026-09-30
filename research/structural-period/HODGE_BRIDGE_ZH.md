# 实关系真正新增了什么：权重二 Hodge 分裂与有限处之间的缺失箭头

日期：2026-09-30。依据用户最新要求，停止把核扫描、误差改善或有限实例当作主要推进。本页只核查固定有理关系本身的结构后果。**没有证明一般 Milnor 猜想，也没有获得由实关系推出完整分母理想小预算的定理。**

## 1. 系数域必须区分

原代数逼近使用实子域 K=Q(ζ_M+ζ_M^{-1})；Bloch 符号 [ζ_M^a] 则定义在完整圆分域 F=Q(ζ_M)，[F:Q]=2r。以下动机、K₃、Hodge 调节子均首先在 F 上讨论，系数始终为 Q。

固定 0≠q∈Z^{I_M}、指定嵌入 ζ_M=e^{2πi/M}。记

\[
L_q=\sum_{a\in I_M}q_a\operatorname{Li}_2(\zeta_M^a),\quad
b_q=\sum_aq_a[\zeta_M^a],\quad
c_q=\sum_aq_aB_2(a/M)\in\mathbb Q,
\]

其中 B₂(x)=x²−x+1/6。这里 b_q∈B(F)⊗Q 是有理 Bloch 类，不是 Rodrigues 的 b_m。不能误读为单个 [ζ^a] 已自动属于整 Bloch 群；在未张量 Q 前，乘以 M 才由根单位的阶直接保证边界消失。

## 2. 从假设 ξ_q=0 得到一个明确的有理 Hodge 分裂

绝对收敛 Fourier 级数直接给出

\[
\operatorname{Li}_2(e^{2\pi ix})
=\pi^2B_2(x)+2i\Lambda(\pi x),\qquad0\le x\le1.
\]

所以原共同归一化 ξ_q 满足准确恒等式

\[
\boxed{L_q=\pi^2c_q+i\sin(2\pi/M)\,\xi_q.}\tag{1}
\]

因此

\[
\xi_q=0\iff L_q\in\pi^2\mathbb Q
\iff [L_q]=0\in \mathbb C/(2\pi i)^2\mathbb Q,\tag{2}
\]

而不是“仅仅某个未知实部被忽略”。在这里所选 raw-Li₂ Tate 代表下，分裂时的有理系数为

\[
L_q/(2\pi i)^2=-c_q/4\in\mathbb Q.
\]

这个 −c_q/4 是所选 raw-Li₂ 代表的坐标，不是脱离分支/框架选择后仍不变的“规范分裂系数”；不变量是商 C/Q(2) 中类为零。

根的单位性质也给 Bloch 边界为零：ζ^a 在 F×⊗Q 中是零，故 ζ^a∧(1−ζ^a)=0 于 ∧²(F×⊗Q)。因此 b_q∈B(F)⊗Q 有权重二动机模型。

为严格固定 Hodge 周期的归一化，直接使用 [DG] 的圆分深度一映射，而不从一般 Rogers 修正项作省略。设 E₂ 是以全部 η∈μ_M 标号的有理空间，ι:(u_ω^{ab})₂→E₂ 是 Theorem 6.8 的映射。对偶映射 ι^∨ 给权重二扩张类。选择有理泛函 ℓ_q，使其在标号 η=ζ^{-a} 上取 q_a，其余标号取零，令 e_q=ι^∨(ℓ_q)。

DG 的式 (6.10.1) 在标号 η 的坐标是 Li₂(σ(η^{-1}))，所以这个 **ζ^{-a} 标号选择** 正好使 ℓ_q(d_σ)=Σq_aLi₂(σζ^a)。由 (6.7.1)、(6.10.2)，d_σ 与动机深度一 period 向量之差属于 (2πi)²E₂。因此对偶后的指定有理 Hodge 扩张

\[
0\longrightarrow\mathbb Q(2)\longrightarrow E_q
\longrightarrow\mathbb Q(0)\longrightarrow0
\]

在 Ext¹_MHS_Q(Q0,Q2)=C/(2πi)²Q 中由 [L_q] 表示。于是式 (2) 确实等价于这个已固定归一化的 E_q 的指定 Hodge 实现分裂。采用 ζ^{a} 而非 ζ^{-a} 标号会给共轭/反向符号；零性不变，但这里不混用两者。

也可以用反对称 Li₂ 组合，其 raw 周期为 4iΣq_aΛ(πa/M)，实 Tate 项完全消去。**不能仅由 logζ∈2πiQ 就删去一般的 logζ·log(1−ζ) 项**；本页识别依据是上述已核对的深度一对偶公式，而非这种错误省略。

**已得到的关系依赖结论：** 假设 ξ_q=0，确实产生指定嵌入上的有理 Hodge 分裂。这比无条件地重算某个代数分母更贴近所缺信息；但到这里仍未产生任何跨实/有限处的新约消。

## 3. 为什么已有 fully faithful 定理没有给出所需推广

[DG] 的 Proposition 2.14 确实是全忠实定理，但目标不是一个嵌入的 MHS。其 §2.13 的 RH_F 同时包含：一个 F 上的 de Rham 对象、**所有**嵌入的有理 Betti 对象，以及全部比较同构。证明在 n>1 使用完整 Borel 调节子的单射性；n=1 时才特别指出一个嵌入已足够。不能删去 §2.13 中的量词再引用 §2.14。

在本题中，全调节子向量为

\[
\mathcal R(b_q)=\left(\sum_aq_aD(\sigma\zeta^a)\right)_\sigma\in\mathbb R^r,
\]

D 是 Bloch–Wigner 函数，单位圆上 D(ζ^a)=2Λ(πa/M)。仓库已证明相应群矩阵非奇异，因此 q≠0 时 b_q≠0，且全向量不能为零。假定关系只使一个坐标（连同其复共轭符号坐标）为零。

全调节子单射不禁止非零向量有一个零坐标。于是 [DG] 的全忠实性只能处理**整个实现系统已有分裂**的情况，不能把式 (2) 的单坐标分裂提升为动机分裂。

若有人引用“所有实关系都是动机关系”，需要指出其所用的具体单嵌入 period/fullness 定理及适用系数域。把这句话作为前提会重新引入本题所缺的点值信息。本文不把它改名为一个已证明引理。

## 4. 有限处的一个实质边界：有理非分歧并不是新增收益

[DG] 式 (2.1.3) 对 n≥2 给出

\[
\operatorname{Ext}^1_{MT(\mathcal O_{F,S})}(\mathbb Q(0),\mathbb Q(n))
=K_{2n-1}(F)\otimes\mathbb Q,
\]

右端与有限集合 S 无关。特别我们的权重二扩张在有理动机意义下本来就已经非分歧；该性质不是 ξ_q=0 才产生。

这点也可由 K 理论局部化理解：有限剩余域的 K₂ 为零，K₃ 为挠群，故 K₃(OF)⊗Q→K₃(F)⊗Q 为同构。这里仅用作上述 Ext 事实的解释；没有把积分 K 群的挠信息抹掉后再声称控制了具体整数分母。

因此下列推理没有新内容：

“实关系成立 ⇒ 类非分歧 ⇒ 辅助数有特别大的理想约消”。

第一项后的非分歧早已对所有 q 成立；从非分歧到 Rodrigues 或新核具体分母的增长估计也没有给出。动机在有限处非分歧，与某个有限级数截断或 Padé 逼近的分母大小是不同对象。

同理，p-adic 比较定理比较同一个实现的适当标量扩张，并不把任意一个复杂嵌入上的有理 Hodge 分裂自动变成 Galois 等变的 p-adic 分裂。所需的是分裂的算术兼容性，而不是仅存在一套比较同构。

## 5. 最新结构定理仍需与数值 period 映射分开

2026-08-26 的 Kupers–Rudenko–Sierra 预印本 [KRS26] Theorem A 证明 Goncharov Lie 余代数到 mixed-Tate motivic Lie 余代数的同构。其 §7.1 另外定义 Hodge/real period 映射；Corollary C 给出含所有嵌入的调节子行列式。这些陈述没有断言指定单嵌入数值映射单射。

因此即使使用该最新结构同构，也仍有不同的两步：

圆分符号／动机类 → 单嵌入 Hodge 实现 → 指定数值调节子。

Theorem A 确定第一项的符号模型，不消去第二步点值核。本文只核对该文 Theorem A、Corollary C、§7.1 及相关证明入口，没有复审其 67 页全部证明。

## 6. 精确的停点与下一次研究的验收条件

本轮没有找到由 (2) 无条件推出新的有限处消去的定理。能够正确写出的链是：

1. ξ_q=0 ⇒ 指定圆分权重二扩张的有理 Hodge 类分裂（式 (1)–(2)，已核对）
2. q≠0 ⇒ 对应全调节子/Bloch 类非零（已有群谱非退化）
3. 已有多嵌入全忠实性和有理非分歧不能把 1 与 2 变成矛盾
4. 缺少的跨实现步骤是：在本圆分类上，指定 Hodge 分裂如何获得动机/全实现的算术兼容性，或如何直接迫使同一全局辅助对象的有限处约消

第 4 项不是新证明，也不能仅因为形式更短就宣布问题被约化得更容易。继续研究必须给出比“这个映射应当单射”更多的独立输入，例如对本特殊根单位类成立的可证明绝对 Hodge 性、或一个具有额外量化信息的跨实现定理；否则只是重新陈述原困难。

## 7. 来源、日期与核对范围

[DG] P. Deligne, A. B. Goncharov, *Groupes fondamentaux motiviques de Tate mixte*。预印本首次提交 2003-02-21，所审为 arXiv:math/0302267v2，修订 2003-02-27；正式发表 ASENS 38 (2005), 1–56。本轮实际读取 arXiv PDF 的 §§1.6–1.7、式(2.1.3)、§§2.13–2.15、§§6.7–6.12；PDF 页码分别约 10–11、15、20–22、72–75，与印刷页码不同。
https://arxiv.org/pdf/math/0302267v2
https://www.numdam.org/item/ASENS_2005_4_38_1_1_0/

[KRS26] A. Kupers, D. Rudenko, I. Sierra, *Mixed Tate motives over number fields*, arXiv:2608.26392v1，2026-08-26 首次提交，当前所核对版本为 v1，尚未据此声称正式发表。
https://arxiv.org/html/2608.26392v1

[Zagier91] D. Zagier, *Polylogarithms, Dedekind zeta functions and the algebraic K-theory of fields*，作者提供扫描本。其“Rational independence of polylogarithm values”段明确区分全嵌入调节子格与单嵌入有理无关问题，并指出根单位的权重二情形为 Milnor 问题。本轮取得该段检索文本，PDF 图像工具未提供可读图像，故不冒称逐页审读全文。
https://people.mpim-bonn.mpg.de/zagier/files/scanned/PolylogsDedekindZetaAndKTheory/fulltext.pdf

本文无数值扫描。式 (1) 的 Bernoulli Fourier 恒等式及第 4 节对非分歧/具体分母的区别为直接数学核对。结论是定位已核对定理的实际边界，不是证明主猜想。
