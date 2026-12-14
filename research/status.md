# 研究状态 · 2026-12-14

**一般分母已有条件证明稿，待独立审读。** [主稿](../proof/MAIN.md)沿圆分路径的二维扩张推进，[待核验事项](../proof/BLOCKER.md)记录两项外部输入和本地应用。所有线性无关性均指 $\mathbb Q$ 上的关系。

| 问题 | 已有结果 | 仍需核对或补入 |
|---|---|---|
| [猜想 A 与 B](../docs/problem.md) | 形式分布关系给出有理约化，证明 B 足以得到 A | 一般分母的实际求值仍依赖下列论证 |
| [指定嵌入的周期](../proof/MAIN.md#words) | 原线性组合出现为同一有理标记的路径积分。三字恢复式 (8a) 已在 Lean 检查 | 从路径函数到光滑簇上同调子商的比较 |
| [扩张非分裂](../proof/MAIN.md#nonsplit) | 纸面谱公式给出完整矩阵可逆，扩张调节子为 $2R_Nq$ | [四步实现比较](../proof/MAIN.md#realization)中，有限上链图表与权二整扩张类须给出同一表示 |
| [回到第一行](../proof/MAIN.md#conclusion) | Lean 已证明在非分裂前提下可选非零平移，以及由组内大小规则得到下界、由单向读数估计得到 (D) | 构造[双过滤状态](../proof/MAIN.md#sizes)，独立证明[跨组比较 (D)](../proof/MAIN.md#transfer) |
| [小分母与十二分角](../docs/N12_CURRENT_STATE.md) | Lean 已直接证明 $N=3,4,6$ 以及 $\det R_{12}>0$ | 十二分角的独立性仍要求相容周期数据 |

[Lean 条件定理](../formalization/README.md)另将一般分母的调节子可逆列为参数。可对照[证明地图](structural-period/ACTIVE_PROOF_MAP_ZH.md)、[检查文件](../formalization/Checks.lean)和[文献版本](../literature/README.md#cyclotomic-fixed-line)逐项阅读。

**后续工作。** 在相同的标记和网格上证明 [§6.4 的严格不等式](../proof/MAIN.md#transfer)。[§6.5](../proof/MAIN.md#distance) 给出了可独立检验的充分条件。

[其他结果与原始材料](../archive/README.md)

<details>
<summary>旧状态页的定位</summary>

<a id="borromean"></a>
<a id="auxiliary-methods"></a>

旧进展可按[几何补面](../archive/status.md#borromean)、[各类辅助方法](../archive/status.md#auxiliary-methods)或[归档目录](../archive/README.md)查阅。

<a id="n12-的整数-tensor-jacobi-候选2026-10-04"></a>
<a id="2026-10-04-已发布的完整辅助数研究"></a>

[2026-10-04 的两项历史登记](../history/docs/auxiliary-period-intake-2026-10-04.md)

</details>
