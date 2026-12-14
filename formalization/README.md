# Milnor 猜想 B 的 Lean 形式化

2026-12-14。按[问题定义](../docs/problem.md)取 $\Lambda(x)=-\int_0^x\log|2\sin t|\,dt$。`MilnorAt N` 表示 $0<a<N/2$ 且 $(a,N)=1$ 的这些 $\Lambda(\pi a/N)$ 在 $\mathbb Q$ 上线性无关。`MilnorB` 要求这对所有 $N\ge3$ 成立。

**已直接证明 `MilnorAt 3`、`MilnorAt 4`、`MilnorAt 6`。** 十二分角和一般分母的结论仍依赖外部输入。本工程核验[主线证明](../proof/MAIN.md)的部分推导，未处理猜想 A、[对称幂加强推论](../research/symmetric-powers.md)或 [Rodrigues 分母估计](../archive/rodrigues/BLOCKER.md)。

## 已核验的步骤

- [Integral.lean](Lobachevsky/Integral.lean) 证明含正弦零点的区间上对数仍可积，给出奇性、$\pi$ 周期性、$0<x<\pi/2$ 时的正性及 $0\le x\le\pi/2$ 上的倍角公式。[Periods.lean](Lobachevsky/Periods.lean) 中的 `small_denominators` 用正性处理只有一个代表的分母。
- [Words.lean](Lobachevsky/Words.lean) 的 `Words.recover` 在任意交换环上按前缀切分计算非交换级数乘积，证明[稿件 §3.3](../proof/MAIN.md#geometry) 的式 (8a)。这一步只涉及字系数。由此构造几何子商及验证三种实现的相容性仍在 Lean 之外。
- [Orbit.lean](Lobachevsky/Orbit.lean) 对任意特征零域上的二维上三角扩张证明 `Extension.nonsplit_on` 和 `Extension.orbit_span`。若特征核上的平移全为零，比较 $gt$ 与 $tg$ 可构造分裂。故非分裂时有非零平移。任意有限指数子群都包含它的某个正次幂，特征零保证该平移仍非零。平移前后的两行之差与原行一起张成整个对偶。
- [Twelve.lean](Lobachevsky/Twelve.lean) 取 $A=\Lambda(\pi/12)$、$B=\Lambda(5\pi/12)$。由 $2(A-B)=\Lambda(\pi/6)>0$ 及 $B>0$，得到 $\det R_{12}=4(A-B)(A+B)>0$。`milnorAt_twelve_iff_irrational` 证明十二分角命题等价于 $6(A+B)/(4(A-B))$ 无理。未形式化几何体积公式。

## 条件定理还需要什么

[Periods.lean](Lobachevsky/Periods.lean) 中的 `milnorB_of_periods` 要求每个分母的实矩阵 $R_{b,a}=2\Lambda(\pi ab/N)$ 行列式非零，并要求为每个非零有理列 $q$ 提供 `PeriodData`。`milnorAt_twelve_of_periods` 已用 `regulator_twelve_pos` 消去前一项。

`PeriodData` 使用抽象群 $G$ 和 $\mathbb Q_2$ 上的二维表示。两个求值映射都从 $\overline{\mathbb Q}^2$ 到 $\mathbb C$，在同一组有理标记坐标中比较。下列字段是待提供的前提。

| 字段 | 数学内容 |
|---|---|
| `compare`、`conjugate` | 在标记向量 $(0,1)$ 上，[路径积分](../proof/MAIN.md#words)给出 $2i(Rq)_b$，共轭嵌入的求值为其复共轭。 |
| `split_eq` | 若原域上的 $2$ 进表示分裂，则共轭两侧的求值映射相同。要补入[实现的单射性](../proof/MAIN.md#etale)和比较的自然性。 |
| `fixed_line` | 若归一化行在每个有限指数子群上的轨道都张成对偶，则指定嵌入的求值映射核为零。这里需要[固定直线判据](../proof/MAIN.md#test)及其几何适用性。 |

给定这些数据，`PeriodData.extensionRegulator_eq` 从共轭求值之差的虚部除以 $2$ 得到 $2Rq$。若表示分裂，则所有分量都为零，与调节子可逆及 $q\ne0$ 矛盾。再由轨道张成和 `fixed_line`，指定嵌入不能消去 $(0,1)$。一般分母的谱公式及上述数据的构造尚未形式化。[原稿列明了文献版本及审读范围](../proof/MAIN.md#sources)。

[纸面证明的待核验条件](../proof/BLOCKER.md)说明这些参数来自哪些外部结果。抽象群的有限指数子群结论用于有限扩域时，只需要取相应的开子群。轨道张成本身不会提供 `fixed_line`。

## 复核

在本目录用 Lean 4.36.0 和 [锁定的 mathlib](lake-manifest.json) 运行。首次配置时先取依赖缓存。

```sh
lake exe cache get
lake build -q --log-level=info
lake env lean -DautoImplicit=false -DwarningAsError=true Checks.lean
```

[Checks.lean](Checks.lean) 先显示小分母、十二分角、`PeriodData` 的比较与判据字段、指定嵌入非零性和条件定理的参数，再检查主要结论的公理依赖。本次本机复核复用了与锁文件逐项匹配的 WSL 缓存。输出只涉及 `propext`、`Classical.choice`、`Quot.sound`。外部数学输入列在定理参数中，须连同这些参数一起阅读。
