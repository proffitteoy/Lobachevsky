# Hurwitz 导数与 Barnes 乘法刚性：全分母精确审查

日期：2026-09-30。范围：每个整数 N≥3，不作有界分母、系数或数值搜索。研究基线为 Lobachevsky 仓库 main `db6fb3869148e83b35b1c2adc78c43cc46242e50` 所述问题及本地结构性桥梁报告。

**结论：没有得到 Milnor 猜想的证明，也没有得到独立于原猜想的新的必要算术约束。** 本文给出不改变有理系数域的 Hurwitz/Barnes 精确翻译、一个所有分母通用的整数指数乘积，以及剩余特殊值刚性的完整量词。核查的普通 Gamma、函数方程与 Dirichlet L 非消失定理均不填补这一缺口。这里只判断实际审查的定理适用范围，不宣称所有可能的 Barnes 方法均不可能。

## 1. 保留 Q 关系的 Hurwitz 恒等式

记 Λ(t)=−∫₀ᵗ log|2 sin u|du，并在 0<x<1 上定义

\[
D(x)=\zeta'(-1,x)-\zeta'(-1,1-x).
\]

### 定理 1（经典恒等式的本地推导）

\[
\boxed{D(x)=\frac{\Lambda(\pi x)}{\pi}.}\tag{1}
\]

特别地，对任意 N≥3、I_N={a:0<a<N/2,(a,N)=1} 及 q∈Q^{I_N}，

\[
\sum_aq_a\Lambda(\pi a/N)=0
\quad\Longleftrightarrow\quad
\sum_aq_aD(a/N)=0.\tag{2}
\]

这是所有坐标同乘 1/π；没有任何代数系数矩阵替换。

证明：由 Hurwitz Fourier 公式，在 s=−1 的邻域有

\[
\zeta(s,x)-\zeta(s,1-x)
=4\Gamma(1-s)(2\pi)^{s-1}\cos(\pi s/2)
\sum_{n\ge1}\frac{\sin(2\pi nx)}{n^{1-s}}.
\]

这一邻域内右侧级数及其一次 s 导数正常收敛。s=−1 时 cosine 因子为零，其导数为 π/2，所以右侧导数为

\[
\frac1{2\pi}\sum_{n\ge1}\frac{\sin(2\pi nx)}{n^2}
=\Lambda(\pi x)/\pi.
\]

来源：NIST DLMF 25.11.9（Hurwitz Fourier 公式）；本文直接微分推导 (1)，不依赖 Barnes 特殊值猜想。

### 分布关系没有额外余项

对整数 m≥1，0<x<1，Hurwitz 分布公式及其导数给出

\[
\sum_{j=0}^{m-1}\zeta'\left(-1,\frac{x+j}{m}\right)
=\frac1m\zeta'(-1,x)+\frac{\log m}{m}\zeta(-1,x).
\]

对 x、1−x 相减，利用 ζ(−1,x)=−B₂(x)/2=ζ(−1,1−x)，得到

\[
\boxed{D(x)=m\sum_{j=0}^{m-1}D((x+j)/m).}\tag{3}
\]

以 (1) 周期延拓后，这就是原来的奇二阶分布关系。特别是这里的 log m 修正项严格消失；不能将它误当成原关系额外产生的对数约束。

## 2. Barnes G 的整数指数编码

取标准 Barnes 函数 G(1)=1、G(z+1)=Γ(z)G(z)，在正实数上取实对数。Gosper–Vardi 恒等式为

\[
\zeta'(-1,x)=\zeta'(-1)-\log G(1+x)+x\log\Gamma(x).
\]

将 x 和 1−x 代入并使用 G(2−x)=Γ(1−x)G(1−x)，得到

\[
D(x)=\log\frac{G(1-x)}{G(1+x)}
+x\log[\Gamma(x)\Gamma(1-x)]
=\log\frac{G(1-x)}{G(1+x)}+x\log\frac\pi{\sin\pi x}.\tag{4}
\]

这是标准反射公式，并不是数论上的反射刚性定理。两个 ζ′(−1) 项相消，故 Glaisher 常数不会留在目标反对称块中。

来源：Adamchik, *Contributions to the Theory of the Barnes Function*, arXiv:math/0308086v1（2003-08-08），印刷第 2 页公式 (2)、第 5 页公式 (13)。其参考文献 [31] 为 Vardi, SIAM J. Math. Anal. 19 (1988), 493–507；本轮实际审读的是 Adamchik 原作者论文，不冒称已经审读 Vardi 全文。

定义正实数

\[
H_{N,a}:=\frac{G(1-a/N)^N}{G(a/N)^N}
\Gamma(a/N)^{a-N}\Gamma(1-a/N)^a.
\tag{5}
\]

### 定理 2（全分母、整数指数、无分支）

对每个 N≥3 和 a∈I_N，

\[
\boxed{H_{N,a}=\exp\left(\frac N\pi\Lambda(\pi a/N)\right).}\tag{6}
\]

因此 Milnor 的固定分母猜想恰等价于

\[
\forall q\in\mathbb Z^{I_N}\setminus\{0\},\qquad
\prod_{a\in I_N}H_{N,a}^{q_a}\ne1.\tag{BR_N}
\]

证明：(4) 乘 N，再用 G(1+x)=Γ(x)G(x)，即为 (5) 的实对数。正实数上的 exp 单射，所以乘积等于 1 与原线性关系双向等价；有理关系清除分母即可。这里没有引入 2πi 整数，也没有对超越数擅用代数共轭。

**准确的研究边界：** (BR_N) 的陈述更适合检索乘法关系文献，但目前只是原问题的逐方向等价表述，不是一个已验证的弱化缺口。

### 代数系数域的另一种精确写法

设 B_{N,a}=G(1−a/N)/G(1+a/N)，A(q)=∑a q_a，并设

\[
\alpha_{N,q}=\prod_{a\in I_N}\sin(\pi a/N)^{a q_a}
\in K_N^\times,\qquad K_N=\mathbb Q(\zeta_{4N})^+.
\]

此处 q 为整数向量，α 是指定实嵌入下的正数。由 (4)，原关系等价于

\[
\boxed{\pi^{A(q)}\prod_aB_{N,a}^{Nq_a}=\alpha_{N,q}.}\tag{7}
\]

K_N 是一个充分的显式系数域，不声称最小；因为 i 与 ζ_{2N} 均属于 Q(ζ_{4N})，各正实 sine 值位于其最大实子域。证明原猜想只需排除 (7) 中这个指定 α，不能偷换为排除所有代数值。若 A(q)=0，π 因子消失，但剩下 Barnes 比值的代数性仍没有落入 Baker 的代数数对数定理。

## 3. L′(−1,χ)：精确字符域和真正仍缺少的结论

设 U_N=(Z/NZ)^×，φ=φ(N)，e 为 U_N 的指数，E_N=Q(ζ_e)。给 q∈Q^{I_N} 定义奇函数 h:U_N→Q：h(a)=q_a、h(−a)=−q_a。定义

\[
F_q(s)=\sum_{a\in I_N}q_a[\zeta(s,a/N)-\zeta(s,1-a/N)].
\]

每项的 s=1 极点抵消，故 F_q 整函数，且 F_q(−1)=0 恒成立。其字符展开是

\[
c_\chi=\frac1\varphi\sum_{u\in U_N}h(u)\overline{\chi(u)}
=\frac2\varphi\sum_{a\in I_N}q_a\overline{\chi(a)},
\qquad
F_q(s)=N^s\sum_{\chi(-1)=-1}c_\chi L(s,\chi).
\tag{8}
\]

因此

\[
F_q'(-1)=\frac1N\sum_{\chi(-1)=-1}c_\chi L'(-1,\chi)
=\frac1\pi\sum_aq_a\Lambda(\pi a/N).\tag{9}
\]

这里 cχ∈E_N，而不是一般的 Q。它们满足

\[
\sigma(c_\chi)=c_{\sigma\chi}\quad(\sigma\in\operatorname{Gal}(E_N/\mathbb Q)).\tag{10}
\]

反之，任何满足 (10) 的 E_N 系数族，经 h(u)=∑χ cχχ(u) 重建一个 Q 值奇函数，故恰来自一个 q。证明只需将 σ 作用在有限代数数和上；这一步**没有**将 σ 作用于 L′ 的超越值。

于是原猜想的等价 L 版本是：对于所有 N、所有非零且满足 (10) 的系数族，(9) 中的和非零。它不是所有 L′ 值在 E_N 上线性无关的断言，也不能以字符变换可逆为由取消 (10)。

### 每个单独字符的非消失确实无条件成立

若 χ 由导子 f|N 的本原奇字符 χ* 诱导，则

\[
L'(-1,\chi)=\frac{f\tau(\chi^*)}{4\pi i}
L(2,\overline{\chi^*})
\prod_{p\mid N}(1-p\chi^*(p))\ne0.\tag{11}
\]

本原公式由 Dirichlet 函数方程在 s=−1 的一阶项得出。非本原 Euler 因子在此点都非零，且 L(2,barχ*) 的绝对收敛 Euler 乘积非零。公式 (11) 的代数系数位于 Q(ζ_{4lcm(N,e)})，因 τ 和 i 需要同时包含。

来源：NIST DLMF 25.15.2–6；本地推导一阶项与非本原修正。特别可得 ∑_{a∈I_N}χ(a)D(a/N)=L′(−1,χ)/N≠0；当 χ 为实奇字符时，这排除了一个具体的有理方向。

**但是**每个数非零并不排除满足 (10) 的混合线性组合为零。对 (9) 的数值关系施加 Gal(E_N/Q) 并声称得到全部扭曲关系，正是尚未证明的特殊值运输步骤。也不能把 F_q(−1) 的自动平凡零必为单零从单个 L 函数移植到 L 函数的线性组合。

可将剩余问题准确叫作：上述每个非零 Q 值奇系数的 F_q 在 −1 的自动零必须是单零。由 (9) 可知，这个“单零命题”仍与原猜想等价。

## 4. 已审查的可能刚性输入为何不闭合

1. **普通 Gamma 的乘法关系。** Waldschmidt 的 *AWS Lecture 5* PDF 第12页Conjecture 5.25 明确将普通 Euler Γ 有理点值的相应完备性作为 Rohrlich 猜想。那里用到的 G 符号是归一化 Gamma 分布，不是 Barnes G。本轮不假设该猜想；即便假设它，也不能直接应用于含 Barnes G 的 (5)/(7)。

2. **Koblitz–Ogus 的正向代数性判据。** 它是普通 Gamma 乘积在明确条件下为代数的结论；不能推导 Barnes 乘积没有额外关系。正向构造某些关系与分类全部关系是不同命题。核查证据为 Rivoal 等作者论文《Hadamard Products of Algebraic Functions》§3 对 Koblitz–Ogus 正向判据的明确转述；没有冒称本轮读过 Koblitz–Ogus 原文全文。

3. **反射、平移、乘法公式。** 这些是已证解析恒等式，提供 (1)–(6)。Hurwitz 反对称后的全部分布修正严格如 (3) 所示。它们没有陈述特殊值映射单射。不能从函数方程给定函数的唯一性推出有限多个有理点值无关；两者的逻辑对象不同。这里也不宣称已经分类了 Barnes 所有可能函数恒等式。

4. **Baker。** (4) 虽然是对数，但其 Barnes/Gamma 底数不已知为代数。将 log G(r) 当作代数数的对数会漏掉定理前提。单个关系 (7) 使整个乘积为代数，并不逐项证明其因子代数。

5. **微分代数性。** Kurokawa–Wakayama, *Differential Algebraicity of Multiple Sine Functions*, Lett. Math. Phys. 71 (2005), 75–82，公开摘要的对象是有理周期参数下的函数所满足的代数微分方程，不是有理自变量处数值的代数独立性。本轮仅核查摘要，不能当作已经审读其证明。即使完整函数定理成立，单点数值结论仍需另外的特殊化定理。

6. **正特征函数域 Gamma 关系定理。** 2026 年 Inventiones 论文 *Algebraic relations among special gamma values and the Chowla–Selberg phenomenon over function fields* 的 Corollary 5.4.8 处理正特征函数域 Gamma。其公开正文定理对象与此处复 Barnes G 不同，不能跨特征移植。这里只用于排除检索中容易产生的同名误读，不把它当作本问题的否定结论。

## 5. 下一次在此路线继续的验收条件

一个真正推进的 Barnes 输入至少应独立证明以下之一，而不是将其命名为新猜想：

- 对全部 N 和任意非零整数 q，禁止 (7) 的**指定**代数值；或者
- 从一个假定 (7) 导出独立可检验的额外约束，再证明该约束与某个已证定理冲突；或者
- 对 (8) 中所有满足精确有理下降条件 (10) 的非零混合方向，证明 (9) 非消失。

目前只已证所有公式、变换的系数域和单字符非消失。没有额外算术约束，故不应把本报告作为接近完成的证据，也不应据此重写主证明为已闭合。下一步若没有新的特殊值定理，继续反复展开 Barnes 乘法公式不会自动增加信息。

## 来源与实际阅读范围

- NIST DLMF, [25.11.9](https://dlmf.nist.gov/25.11.E9)、[25.11.15](https://dlmf.nist.gov/25.11.E15)、[25.15](https://dlmf.nist.gov/25.15)：本轮审读显示公式；版本 1.2.8，2026-09-15。
- V. S. Adamchik, [arXiv:math/0308086v1](https://arxiv.org/pdf/math/0308086)，首次提交 2003-08-08：本轮审读 pp.1–6 相关公式及参考文献 [31]；没有声称此预印本日期是正式发表日期。
- M. Waldschmidt, [AWS Lecture 5](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/AWSLecture5.pdf)，Conjecture 5.25 周边原文：普通 Gamma 关系审查；该 PDF 此轮未确认正式出版年份。
- [Hadamard Products of Algebraic Functions 作者版](https://rivoal.perso.math.cnrs.fr/articles/algcoef.pdf)，§3：核查普通 Gamma 的 Rohrlich 猜想及 Koblitz–Ogus 正向结果的原作者转述。
- N. Kurokawa–M. Wakayama, [DOI:10.1007/s11005-004-5921-8](https://doi.org/10.1007/s11005-004-5921-8)，2005：仅公开摘要与书目信息。
- [Inventiones 2026 函数域 Gamma 原文](https://link.springer.com/article/10.1007/s00222-026-01406-8)，Cor.5.4.8–Remark 5.4.9：仅所列定理段落，用于区分正特征与复数情形。

本文所有有限维 Fourier 展开、归一化、系数下降及整数指数等价为显式本地推导；不存在 PSLQ、有限扫描或误差常数优化。
