# 十二分角的独立方法

现行[十二分角算例](../../proof/MAIN.md#twelve)从一般分母的圆分路径条件证明出发。本目录保存此前分别寻求无理性证明的几条方法。

| 方向 | 正文与复算 | 当时的停点 |
|---|---|---|
| 几何 | [四轴开放链与补面](methods.md#geometric-capping) · [八块核验](../routes/borromean-matrix-audit.md) · [脚本与原表](../../experiments/README.md#borromean-eight-tetrahedra) | 已有完整闭链的亏损固定为正，仍需总亏损趋零 |
| 格点 | [格点与行列式](methods.md) · [有理约化](../../research/routes/gaussian-lattice-20261212/README.md) · [复算](../../experiments/README.md#gaussian-lattice) | 对数分母比实处衰减多一个对数因子 |
| 算术 | [9 月 23 日约化](N12_REDUCTION.md) · [9 月 25 日证明稿](N12_PROOF_WITH_GAP.md) | 缺乏独立的全阶整数分离估计 |

[模 $2$ 的两个读数](../routes/dyadic-splitting.md#two-primes)使用 $73$ 和 $97$ 上方的两个素理想。这里的坐标来自整类模挠后的本原化，不能直接把 $q_1,q_5$ 对 $2$ 取模。由复周期为零推出两个读数同时为零的步骤仍待证明。

[几何补面](methods.md#geometric-capping)沿正向整数闭链推进，仍缺总亏损趋零的完整闭链。格点逼近和旧算术证明各有独立的分母或分离问题。[八块闭链的代码与原表](../../experiments/README.md#borromean-eight-tetrahedra)可用于复算固定正亏损的样例。

原始报告与接收记录见[历史索引](../../history/README.md)。
