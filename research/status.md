# 当前研究状态

更新：2026-09-30。目标为一般有理角的 Milnor 猜想 B。此前五轮及新增算法整合轮均已接入[人类可读的方法总览](methods-overview.md)和[数学推进接口](../docs/research-main-direction-action.md)。**主猜想仍未证明。**

## 已完成的条件性证明链

[MAIN](../proof/MAIN.md)给出有理约化、固定 Rodrigues 完整代数和、所有实嵌入的误差、关系假设下最终非零性，以及非零整数理想范数反证。唯一主线待证命题仍是 [BLOCKER](../proof/BLOCKER.md) 中：每个固定可能关系方向的完整分母理想净量沿同一无限子列趋零。

全阶推导、有限实现复算和独立审定证明分别记录。此次整合没有得到满足 BLOCKER 的全阶算术估计。

## 新材料改变了哪些判断

| 对象 | 现在已有的输出 | 剩余接口 |
|---|---|---|
| [原 Rodrigues 算术](routes/rodrigues-arithmetic.md) | 完整分子与归一化的任意精度局部算法，整基多层 Smith 精确恢复分母；标量归一化另有固定素数自动机 | 对全部移动素数及归一化支持建立同一无限子列的总成本估计 |
| [Hankel 与带边框归一化](routes/combined-tail-hankel.md) | 非零子式、完整两层 Smith 上界、单列分母归一化；关系差额只有线性阶 | 估计同一全局归一化对象的完整成本减去关系差额 |
| [一维合流矩](routes/mellin-constructions.md) | 显式整数多项式、全阶矩消去、误差、完整分母上界、最终统一非零 | 完整求和的额外理想约消、更强真实余项或不同辅助对象 |
| [二维 Mellin](routes/mellin-constructions.md) | 原域且保持唯一周期的 Bézout 正则化、共同理想成本、内部较小 Smith 因子保留界及首极点层 Hankel 分解 | 支付新族全部高度，控制保留因子的全阶分布与完整净量 |
| [整基联合投影](routes/cutoff-projection.md) | 群谱非零性、固定维有理 Gram 与独立分母 | 联合控制投影距离及真实理想公因子 |

一维合流矩的当前 LCM 加一致逼近证书已经有全阶发散证明；该障碍还覆盖代数系数、系数理想约消和最优一致逼近下的同类证书。Hankel 的公共二次衰减也不能被当作无条件关系收益。后续验收应直接使用接口中的完整净量。

新增算法整合轮把两条路线的有限算术对象明确到可直接调用的程序。原域正则化解决扩域及周期保持问题，但高度较大；共同理想恒等式没有额外创造收益，首层 Hankel 分解也不能独立提升到高层。23 个新族有限净证书均未小于 1。完整 Rodrigues 算法仍未给出随阶数变化的有界状态表示或总成本定理。

## 其他可复用路线

[Legendre](routes/legendre.md)、[Chebyshev](routes/chebyshev.md)、[整数矩阵与 Gram](routes/integer-matrices.md)、[holonomy](routes/holonomy.md)、[超几何](routes/hypergeometric.md)和[regulator](routes/regulator.md)保留各自的结构结果与停点。固定有限种子 Laurent 和自然镜像接法的无限阶限制见 [Mellin 路线](routes/mellin-constructions.md)；这些局部方法限制没有决定主猜想的真假。

## 证据与维护

六轮原稿和复算边界集中在[实验索引](../experiments/README.md)，来源、哈希与容器退役记录集中在[历史页](../history/README.md)。当前证明与方法页面按一般目标维护，具体有限实例留在原始证据中。

新贡献先核对固定对象、系数域、依赖与无限量词，再更新对应接口。足以完成另一条构造时，应给出整条依赖链并同步更新唯一主证明、缺口和本页。
