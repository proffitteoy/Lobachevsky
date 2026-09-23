# 首轮研究进展综述

**2026-09-23 N=12 新成果接收：** [接收记录](research-intake-n12-2026-09-23.md)按原报告 §10 的 A–D 分别整理四个未完成突破点：[最终整数线性形式与范数成本](N12_BREAKTHROUGH_A_INTEGER_FORM.md)、[全阶分母约消](N12_BREAKTHROUGH_B_DENOMINATOR_CANCELLATION.md)、[全阶非零性](N12_BREAKTHROUGH_C_NONVANISHING.md)、[全局连接矩阵与 holonomy](N12_BREAKTHROUGH_D_HOLONOMY.md)。已有三阶结构、显式同时逼近和有限证书，但四个完成条件均未闭合，$N=12$ 尚未解决。下文较早的“未复现”与原始预算描述为接收前快照。

**2026-09-23 主线更新：** 当前唯一主攻 $N=12$，等价目标为 $G/(\sqrt3K)\notin\mathbb Q$，又等价于 Sun–Zhou 特殊级数 $S_1/S_2\notin\mathbb Q$，其中 $K=L(2,\chi_{-3})$，且 [约化文档](N12_REDUCTION.md) 已证明 $S_2<0$。Sun–Zhou Theorem 1.2(b) 的两条恒等式已据 v3 PDF 第 3–4 页核对；比值无理性、低分母同时逼近及 arithmetic holonomy 适用性仍待证。[行动文档](research-main-direction-action.md) 现以分母算术和整数线性形式为优先研究任务。原方案中的数值预算未经本仓库复现，不能作为失败定理。下文保留历次研究综述。

**2026-09-23 补充：**[2026-09-23 新增研究资产](research-intake-2026-09-23.md)包括有限高度非零性、素数幂形式结构及跨领域几何笔记；提交者当时提供了证明和复现材料；原始正文及 ZIP 后由用户删除，现存来源记录、脚本与结果，完整证明尚未独立审稿。后续优先级见[行动文档](research-main-direction-action.md)。Milnor 猜想 B 的一般情形仍未解决。

2026-09-22 新接收的推导和计算结果见 [成果接收记录](research-intake-2026-09-22.md)；后续主线见 [行动文档](research-main-direction-action.md)。一般 Milnor 猜想仍未解决。本页其余部分保留首轮文献核查的原始结论。

**检索与核查截至：2026-09-22。** 研究对象见 [problem.md](problem.md)。文献编号对应 [文献导读](../literature/README.md) 与 [references.bib](../literature/references.bib)。

## 1. 当前判断

本轮核对了 Milnor 在 Thurston 讲义中的原始 A/B 陈述，并追踪了特殊 $L$ 值、Hurwitz zeta 值及双曲体积方面的近期文献。**未找到对所有 $N$ 证明或否定 Lobachevsky 猜想 B 的可靠来源。** 仓库暂按开放研究问题推进。

这一判断的限度是：本轮不是 MathSciNet/zbMATH 的系统全量引用检索；部分经典论文只核实了书目或借助后续论文核对结论。不得将“本轮未找到”改写为穷尽性结论。

从初等性质立即得到的情形为 $N=3,4,6$：此时 $\varphi(N)/2=1$，而 $\Lambda(\theta)>0$ 对 $0<\theta<\pi/2$ 成立。[证明见笔记](../notes/identities.md)。这属于本仓库对基础事实的整理，不是新的研究突破。$N=5$ 已有两个数，是按 $N$ 递增遇到的第一个非单元素问题；本轮没有找到对其比值非有理性的直接证明。

## 2. 时间线与结论边界

| 时间 | 文献 | 核查到的内容 | 对本仓库的意义 |
|---|---|---|---|
| 1978–1980 年前后 | [T] Milnor / Thurston，第 7 章 | §7.1 的 A/B、奇性、周期性、分布关系；小规模整数关系搜索 | 猜想的直接原始来源；印刷页 159 |
| 1983 | [M83] Milnor | 多重对数、Hurwitz zeta 函数和 Kubert 恒等式的经典论文 | 必读理论背景；本轮已核实书目，未成功取得全文，不填造具体定理结论 |
| 2011 | [GMR11] Gun–Murty–Rath | Chowla–Milnor 空间至少有 $\varphi(q)/2$ 维；相应“易侧”空间恰为此维数 | 相关问题的经典下界，不能记作 Lobachevsky 猜想已证一半；本轮由 [C12] 和 [LL] 交叉核查 |
| 2012（2013 上传） | [C12] Chatterjee | 给出 [GMR11] 一个跨互素模数结论的另一证明；使用 Okada 的余切导数无关性 | 帮助看清奇偶部分和系数域；不是全部猜想的证明 |
| 2024 | [P24] Papadopoulos | §7 回顾 Milnor 的体积工作及两项函数值猜想 | 历史与几何背景，不提供线性无关性新证明 |
| 2024 | [CDT24] Calegari–Dimitrov–Tang | Theorem A：$1,\pi^2,L(2,\chi_{-3})$ 在 $\mathbb Q$ 上线性无关 | 特殊 $L$ 值的重大突破；与 $\Lambda(\pi/3)$ 有明确归一化关系，但不解决一般 $N$ |
| 2025 首稿；2026-04-09 v2 | [LL] Lai–Li | Theorem 1.5：固定 $k\geq2$，困难部分的维数至少为 $(1/\log2-o(1))\log q$ | 当前值得优先研读的维数增长结果；先证明如何转移到本问题，不能直接套用 |
| 2025 预印本（PDF 标示 2026 SIAM 版权） | [CDT25] 同三位作者 | Theorem 5.1 给出 $L(2,\chi_{-3})$ 的有效无理性度量 | 特殊值结果从定性走向定量；本轮以 arXiv v1 为核查版本 |
| 2026-02-25 | [CLM+26] Chesebro 等 | 任意理想双曲反棱柱（drum）的体积公式 | 扩展 Milnor 的几何计算；不是本猜想的数论证明 |

初始年代采用讲义历史背景的近似标记。数字化讲义本身没有作为本轮核实的精确首次发表日期。[P24] 第 23 页提到 Milnor 1978 年手稿及 1994 年修订收入文集的关系。

## 3. 近期数论结果的准确表述

### 3.1 Calegari–Dimitrov–Tang：一个特殊 $L$ 值

令 $\chi_{-3}$ 为模 3 的非平凡二次特征，则

$$
L(2,\chi_{-3})=\sum_{m\geq0}\left(\frac1{(3m+1)^2}-\frac1{(3m+2)^2}\right).
$$

[CDT24] v2，Theorem A，PDF 第 3 页，证明

$$
1,\quad \pi^2,\quad L(2,\chi_{-3})
\quad\text{在 }\mathbb Q\text{ 上线性无关}.
$$

由 Fourier 级数直接得到

$$
\Lambda(\pi/3)=\frac{\sqrt3}{4}L(2,\chi_{-3}).
$$

因此可严谨推出 $1,\pi^2,\Lambda(\pi/3)/\sqrt3$ 有理线性无关。**不能仅凭这一句推出 $\Lambda(\pi/3)$ 本身无理**：非零代数数乘以无理数未必无理。

论文也给出 Hurwitz zeta / trigamma 值的无理性推论。[LL] Theorem 1.2 将其转述为 $1,\zeta(2,1/3),\zeta(2,2/3)$ 有理线性无关。这解决了相关 Chowla–Milnor 猜想的一个特殊参数情形，不能当成本仓库新增解决了 $N=3$；本仓库的 $N=3$ 原本只需非零性。

[CDT25] §5.1，Theorem 5.1，PDF 第 15 页进一步证明：除去有限且可计算的例外有理数 $p/q$，

$$
\left|L(2,\chi_{-3})-\frac pq\right|>\frac1{q^{24781}}.
$$

这是可核查的有效逼近界，不是最佳可能的无理性指数，也不等于本仓库数族的通用关系搜索界。

### 3.2 Lai–Li：困难奇偶部分的对数维数下界

为保持与本仓库 $V_N$ 的区别，记

$$
W_k^\pm(q)=\operatorname{span}_{\mathbb Q}
\left\{\zeta(k,a/q)\pm(-1)^k\zeta(k,1-a/q):
1\leq a<q/2,\ (a,q)=1\right\}.
$$

[LL] 第 2–3 页区分：

$$
\dim_{\mathbb Q}W_k^+(q)=\frac{\varphi(q)}2,
\qquad W_k^+(q)\subseteq(2\pi i)^k\mathbb Q(e^{2\pi i/q}),
$$

而困境在于 $W_k^-(q)$ 的维数和两个子空间的交。Theorem 1.5（**v2，2026-04-09**）为：固定整数 $k\geq2$，当 $q\to\infty$，

$$
\dim_{\mathbb Q}W_k^-(q)\geq
\left(\frac1{\log2}-o(1)\right)\log q.
$$

这里的 $\log$ 为自然对数，$k$ 固定；这是渐近下界，不能不加条件地代入小 $q$。方法是构造有理函数和整数线性形式，结合 Nesterenko 线性无关判据与鞍点法。

对 $k=2$，困难部分是 $\zeta(2,a/q)-\zeta(2,1-a/q)$。它与 Lobachevsky 函数值有代数系数的 Fourier 联系，但作者的定理没有直接声明 $\dim_{\mathbb Q}V_N$ 的同一下界。该转移问题应单独研究。

### 3.3 经典结果为何不能直接结束本题

[C12] 第 2–3 页所用的余切导数恒等式为

$$
\zeta(k,a/q)+(-1)^k\zeta(k,1-a/q)
=\frac{(-1)^{k-1}}{(k-1)!}
\left.\frac{d^{k-1}}{dz^{k-1}}(\pi\cot\pi z)\right|_{z=a/q}.
$$

它控制的是 $W_k^+$；在 $k=2$ 时是**和**，而本问题的 Fourier 公式涉及**差**。引用“已有一半维数”时必须标明这一区别。

## 4. 尚待完成的核查

1. 获取并精读 [M83] 全文，定位其与讲义 A/B 的确切逻辑关系；同时补齐 [GMR11] 原文。
2. 在 MathSciNet/zbMATH 或作者文献链中进一步检索对 $N=5,8,12$ 等固定分母的直接结果。
3. 调查圆分域 Bloch 群、Borel 调节子与周期猜想路线，辨明多嵌入调节子的无退化和单个实坐标有理线性无关之间的区别。本轮未将这些方向的未经核实断言列为已知定理。
4. 研究 [LL] 下界能否以保留 $\mathbb Q$ 结构的方式转移；不能用代数可逆矩阵代替所需证明。

5. 补充检索找到 [BG17] 的高阶算术交叉理论应用：第 66 页依赖 [M82] 第 21 页的 Milnor 猜测，涉及 $\mathbb Q(i)$ 中的二重对数值。[M82] 全文未取得，因此其与讲义 A/B 的关系仍待核实；目前只登记为延伸线索。

## 5. 本轮检索覆盖与证据质量

- 已使用 arXiv API 检索 `Milnor + Lobachevsky`、`Chowla-Milnor`、`Clausen + linear independence` 等组合，并追踪论文参考文献。
- 使用 DataCite 核实 [M83] 的 DOI；使用 Crossref 核实 [GMR11] 的期刊、日期和 DOI。
- 浏览器 Google 请求失败；Bing 返回结果明显偏题，未作为任何数学结论依据。广义 `Milnor conjecture` 命中大量同名其他问题，已排除。
- [M83] 档案下载被拒绝（HTTP 403，另一次返回空文件）；[GMR11] 期刊入口的 TLS 证书吊销检查失败；延伸线索 [M82] 的 AMS PDF 请求返回 HTTP 403。没有将失败响应充作 PDF，也没有禁用证书校验。
- 对已下载论文核查了与本项目有关的摘要、引言、定理陈述和参考文献；**未声称完整审计所有长篇证明**。PDF 文本提取可能丢失公式、上下标和版面；引用以 PDF 原文为准。

具体下载版本、页数和文件校验值见 [manifest.json](../literature/manifest.json)，检索原始记录见 [metadata](../literature/metadata/)。
