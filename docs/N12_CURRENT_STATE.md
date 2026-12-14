# 十二分角的核验范围

[主稿开篇](../proof/MAIN.md)以 $A=\Lambda(\pi/12)$ 和 $B=\Lambda(5\pi/12)$ 说明第一行的困难。[§6 的结尾](../proof/MAIN.md#twelve)给出与正理想四面体、八面体的体积比 $v_8/v_3$ 的关系。

[Lean 的十二分角文件](../formalization/Lobachevsky/Twelve.lean)分三步核验。

- `regulator_twelve_pos` 直接证明 $\det R_{12}>0$。
- `milnorAt_twelve_iff_irrational` 证明两值有理线性无关等价于 $6(A+B)/(4(A-B))$ 无理。[几何体积公式](../archive/routes/turks-head-volume.md)另见纸面论证。
- `milnorAt_twelve_of_periods` 已消去行列式前提。要得到无理性，仍需为每个非零有理方向构造[相容的周期数据](../proof/BLOCKER.md)。

<a id="geometric-capping"></a>

此前的[几何补面](../archive/n12/methods.md#geometric-capping)、[有限层检验和其他独立方法](../archive/n12/README.md)已归档。
