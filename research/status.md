# 研究状态 · 2026-12-14

**一般分母已有条件证明稿，待独立审读。** [主稿](../proof/MAIN.md)沿圆分路径的二维扩张推进，[待核验事项](../proof/BLOCKER.md)记录两项外部输入和本地应用。所有线性无关性均指 $\mathbb Q$ 上的关系。

| 问题 | 已有结果 | 仍需核对或补入 |
|---|---|---|
| [猜想 A 与 B](../docs/problem.md) | 形式分布关系给出有理约化，证明 B 足以得到 A | 一般分母的实际求值仍依赖下列论证 |
| [指定嵌入的周期](../proof/MAIN.md#words) | 原线性组合出现为同一有理标记的路径积分。三字恢复式 (8a) 已在 Lean 检查 | 从路径函数到光滑簇上同调子商的比较 |
| [扩张非分裂](../proof/MAIN.md#nonsplit) | 纸面谱公式给出完整矩阵可逆，扩张调节子为 $2Rq$ | [Z] 引理 3.1 在圆分域上对有限图表和整扩张类的相容性 |
| [回到第一行](../proof/MAIN.md#conclusion) | 有限指数子群上的轨道张成已在 Lean 证明 | [M] 推论 7.2 的假设和对指定行的应用 |
| [小分母与十二分角](../docs/N12_CURRENT_STATE.md) | Lean 已直接证明 $N=3,4,6$ 以及 $\det R_{12}>0$ | 十二分角的独立性仍要求相容周期数据 |

[Lean 条件定理](../formalization/README.md)另将一般分母的调节子可逆列为参数。可对照[证明地图](structural-period/ACTIVE_PROOF_MAP_ZH.md)、[检查文件](../formalization/Checks.lean)和[文献版本](../literature/README.md#cyclotomic-fixed-line)逐项阅读。

[权二扩张的有限层检验](dyadic-splitting.md)给出一项待审的独立推导。取动机上同调去挠格中的本原类，模 $2^m$ 的表示分裂所需最小扩域次数为 $2^m$。对 $N=2^a$ 或 $3\cdot2^a$，[只在唯一的二进处考察](dyadic-splitting.md#local)也有相同结论。十二分角在模 $2$ 时可用 [73 与 97 上的两个素理想](dyadic-splitting.md#two-primes)检出全部本原类。尚未从指定嵌入上的 Hodge 分裂推出[所需的次数限制](dyadic-splitting.md#boundary)，也未核完主稿 §3 的几何比较。

## 主线以外

- [对称幂加强推论](symmetric-powers.md)另需对所有对称次数验证适用条件，不参与主结论。
- 同日的[短区间估计](../archive/routes/single-embedding-local.md#result)独立于两份预印本。固定支撑大小 $d$，若宽度 $W\le(\log N)^\beta$、整系数绝对值之和 $Q\le(\log N)^\alpha$ 且 $2\alpha+d\beta<1$，稿件给出充分大 $N$ 时的非零性。另有[全尺度符号条件](../archive/routes/single-embedding-local.md#all-scales)。这些局部推导待审，未覆盖所有方向。
- [原 Rodrigues 构造](../archive/rodrigues/MAIN.md)的真实分母估计仍开放。[跨阶计数](routes/rodrigues-spacing-20261212/README.md)限制候选阶的数量，仍允许无限稀疏子列。圆分路径证明不使用这一估计。

<a id="borromean"></a>
<a id="auxiliary-methods"></a>

旧进展可按[几何补面](../archive/status.md#borromean)、[各类辅助方法](../archive/status.md#auxiliary-methods)或[归档目录](../archive/README.md)查阅。

<a id="n12-的整数-tensor-jacobi-候选2026-10-04"></a>
<a id="2026-10-04-已发布的完整辅助数研究"></a>

[2026-10-04 的两项历史登记](../history/docs/auxiliary-period-intake-2026-10-04.md)
