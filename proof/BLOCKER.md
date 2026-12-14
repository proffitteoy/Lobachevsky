# 圆分路径证明还需要核验什么

**2026-12-14 · 条件证明，待独立审读。** [主稿 §§1–6](MAIN.md) 已写出从两项预印本输入到 Milnor 猜想 B 的推导。以下逐项列明接受这一推导所需要的证据。旧稿中的[分母理想命题 B](../archive/rodrigues/BLOCKER.md)只属于 Rodrigues 构造。

## 固定对象和目标

任取 $N\ge3$ 和 $0\ne q\in\mathbb Q^{I_N}$，固定 $F=\mathbb Q(\zeta_N)$ 及 $\zeta_N\mapsto e^{2\pi i/N}$。在同一个扩张

$$
0\longrightarrow\mathbb Q(0)\longrightarrow W_q
\longrightarrow\mathbb Q(-2)\longrightarrow0
$$

中，常数线的标准元为 $1$，商的标准元由 $f_q$ 提升。令 $e=\gamma_1|_{W_q}$ 为直线路径行。需要在这个指定嵌入上证明

$$
e(c_1^{-1}f_q)=4i\sum_{a\in I_N}q_a\Lambda(\pi a/N)\ne0.
$$

按 [§2](MAIN.md#words)，$q\ne0$ 保证字向量 $f_q\ne0$。向量非零与它在某条路径上的值非零之间，正是下列判据发挥作用的地方。

<a id="fixed-line"></a>

## 一、固定直线判据的适用条件

**外部输入 [M]。** OpenAI，*Monodromy and algebraic relations among periods*，推论 7.2，连同 §§5.3、8.1 的兼容表示条件。[固定版本和核读边界](MAIN.md#sources)

对允许的系统，若一个整 Betti 行在每个有限扩域 $L/F$ 上的 $G_L$ 轨道都张成 $2$ 进对偶，则这个行经逆比较在代数 de Rham 向量上的核为零。核验时需要同时确认两件事。

- [§3，式 (7)–(8a)](MAIN.md#geometry) 构造的张量子商属于 [M] 允许的几何系统。要检查普通端点、多穿孔相对上同调、光滑七维簇、切向端点的三字恢复，以及取像、取商和饱和格的相容性。
- [§1](MAIN.md#test) 使用的是同一条有理行 $e$。先用 $e(1)=1$ 和每个有限扩域上的非分裂证明轨道张成，再清分母。只能在原嵌入上假设求值为零。主稿回溯到命题 7.1 的计算仍依赖其上游估计。

<a id="realization"></a>

## 二、两个构造必须给出同一扩张类

**外部输入 [Z]。** OpenAI，*Algebraic independence of odd zeta values*，引理 3.1 及附录 A。[文献索引](../literature/README.md#cyclotomic-fixed-line)

[§4，式 (9)–(10)](MAIN.md#nonsplit) 用共轭嵌入计算 $r_\infty(W_q)=2Rq\ne0$。这只说明动机扩张非分裂。要得到 [M] 所需的算术结论，还须核验下列比较。

1. 在数域 $F$ 上比较 [§3](MAIN.md#geometry) 的有限上链图表及总复形。Betti、过滤 de Rham 和算术 $2$ 进实现应保留同一子商、常数标记及商标记。单独比较各个分次会丢失扩张类。
2. 在 [§5，式 (11)–(12)](MAIN.md#etale) 中，整动机类模 $2^m$ 的像应与该几何表示扭转后扩张类的相应整倍数逐层相符。要核对权二、任意圆分域、有限生成和系数约化。这里不能直接套用仅处理普通多重 $\zeta$ 值子范畴的结论。
3. 单射给出原域上的非零类。任意有限扩域上，先限制再余限制等于乘 $[L:F]$，在 $\mathbb Q_2$ 中可逆。这样得到的非分裂才能用于上述每个 $L$ 的轨道。

**同日的独立算术推导。** [模 $2^m$ 分裂稿 §§2–3](../research/dyadic-splitting.md#arithmetic)通过经典比较研究整类的算术像，另给出本原类的最小分裂次数。该稿还需要独立审读。它没有比较 §3 的整张几何图表和路径标记，也未从指定嵌入上的零关系推出[过小的分裂次数](../research/dyadic-splitting.md#boundary)。主稿保留 [Z] 的相容性前提。

## 怎样判断审读完成

请分别记录外部定理所用版本、适用假设与本地对应式、尚未检查的依赖，以及对同一扩张两种实现的核对结果。两份手稿的版本、已核读段落及经典输入见[主稿来源](MAIN.md#sources)。若任一项无法成立，应标出受影响的推论，保留已独立核实的部分。

[Lean 工程](../formalization/README.md)把一般分母的 $\det R\ne0$ 和每个非零有理方向的 `PeriodData` 列为参数。纸面上有谱公式的推导，Lean 尚未形式化一般谱公式。对 $N=12$ 已消去行列式前提，仍须构造相容数据。机器核验与独立数学审读分别记录。

[有理 Bloch 类对照](MAIN.md#bloch)和[对称幂加强推论](MAIN.md#stronger)可分开审读。Milnor 猜想 B 的收尾只使用式 (10) 中的扩张本身。
