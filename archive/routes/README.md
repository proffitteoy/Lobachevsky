# 独立证明稿与程序归档

现行的[圆分路径证明](../../proof/MAIN.md)另行维护。本页保留其他构造的数学正文与复算入口。旧稿中的 MAIN 和 BLOCKER 分别指[Rodrigues 证明](../rodrigues/MAIN.md)与[原算术缺口](../rodrigues/BLOCKER.md)。

## 圆分路径的旁支

- [一般固定直线判据 (2) 与对称幂 (13)](symmetric-powers.md)。要证明代数无关性，还须处理任意次数的对称幂。主稿只需要二维系统中的一个向量。
- [有理 Bloch 类 (10a)](bloch-regulator.md)。核对反对称化产生的因子 $2$。主稿直接在带标记的扩张上计算 (10)。
- [权二扩张的最小分裂次数](dyadic-splitting.md)。沿用本原整类。由指定嵌入分裂推出[次数限制](dyadic-splitting.md#boundary)仍有缺口，十二分角的[两个素理想](dyadic-splitting.md#two-primes)也只检测有限层。

## 十二分角的几何构造

| 要查的构造 | 正文 |
|---|---|
| 在 Borromean 环补空间找总亏损趋零的正向整数闭链 | [闭链如何推出无理性](turks-head-volume.md#borromean-integral-cycles) → [边星外面的配对](borromean-star-face-matching.md) → [四条中心边的连通开放链](borromean-edge-length-balance.md#connected-four-stars) |
| 判断一个面配对变换是否属于 Borromean 群，复算已知闭链 | [群的矩阵判据与八块闭链](borromean-matrix-audit.md) · [运行方法与原表](../../experiments/README.md#borromean-eight-tetrahedra) |
| 用同一闭全测地曲面拼接两类双曲块，比较体积和与体积差 | [共同切面、变形与填充](common-closed-surface.md) · [闭流形上的小共轭体积](closed-small-galois-volumes.md) |
| 跟踪 Turk’s head 链环沿锥填充的体积与剪拼类 | [剖分与剪拼](turks-head-volume.md) · [锥角与两个标准端点](turks-head-cone-periods.md) · [既约分母](turks-head-reduced-denominators.md) |

## 一般分母的算术与周期

- [指定实嵌入的短区间非零估计](single-embedding-local.md) · [正积分与十二分角](single-embedding-local.md#measure) · [所有尺度的符号检验](single-embedding-local.md#all-scales)

- [原 Rodrigues 完整和的跨阶转移与候选阶计数](../../research/routes/rodrigues-spacing-20261212/README.md) · [有限复核](../../experiments/README.md#rodrigues-spacing)

- [有理双重级数与十二分角格点和](../../research/routes/gaussian-lattice-20261212/README.md) · [Hankel 行列式的素数赋值与解析限制](../../research/routes/gaussian-lattice-20261212/hankel.md) · [双侧逼近与最简分母](../../research/routes/gaussian-lattice-20261212/smooth.md) · [截断外相减与同时闭路](../../research/routes/gaussian-lattice-20261212/cycles.md) · [有限复算](../../experiments/README.md#gaussian-lattice)

原 Rodrigues 完整和的算术分析和 Mellin 商的构造各有独立正文。查其他候选方法及其适用范围，可按证明地图中的对象定位。[Rodrigues 算术](rodrigues-arithmetic.md) · [Mellin 构造](mellin-constructions.md) · [证明地图](ACTIVE_PROOF_MAP_ZH.md)

[原有的日期目录](../../research/routes/README.md)保存各批研究稿、程序和核验证据。按主题找一份原稿或它的审读记录，可从[结构研究目录](../../research/structural-period/README.md)进入。

## 早期方法与计算

- [Chebyshev](chebyshev.md) · [Legendre](legendre.md) · [超几何](hypergeometric.md) · [联合尾和](combined-tail-hankel.md)
- [截断与投影](cutoff-projection.md) · [整数矩阵](integer-matrices.md) · [Frobenius 分母](frobenius-denominators.md) · [导子提升](smooth-conductor-lift.md)
- [调节子](regulator.md) · [结构与周期](structural-period-bridge.md) · [解析延拓](holonomy.md) · [上确界范数](supnorm-vault-tools.md)
- [Turk’s head 分母因子](turks-head-denominator-factors.md) · [素数子列](turks-head-prime-descent.md)

## 复算 Borromean 八块闭链

从仓库根目录运行两条命令。脚本只依赖 Python 3.12 标准库，第二条自动读取[原始配面与顶点记录](../../experiments/README.md#borromean-eight-tetrahedra)。

```powershell
py -3.12 -B archive/routes/borromean_membership.py
py -3.12 -B archive/routes/verify_borromean_faces.py
```

[群成员判定](borromean_membership.py)检查模 4 状态与群词。[配面程序](verify_borromean_faces.py)检查 32 条有向记录、各边角和及定向。这是固定正亏损的实例。
