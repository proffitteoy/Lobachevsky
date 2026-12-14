# Milnor 猜想 B 的 Lean 形式化

2026-12-14。按[问题定义](../docs/problem.md)取 $\Lambda(x)=-\int_0^x\log|2\sin t|\,dt$。`MilnorAt N` 表示 $0<a<N/2$ 且 $(a,N)=1$ 的这些 $\Lambda(\pi a/N)$ 在 $\mathbb Q$ 上线性无关。`MilnorB` 要求这对所有 $N\ge3$ 成立。

**已直接证明 `MilnorAt 3`、`MilnorAt 4`、`MilnorAt 6`。** 十二分角和一般分母的结论仍依赖外部输入。本工程核验[主线证明](../proof/MAIN.md)的部分推导。猜想 A 的形式约化另见[问题说明](../docs/problem.md)。

## 已核验的步骤

- [Integral.lean](Lobachevsky/Integral.lean) 证明含正弦零点的区间上对数仍可积，给出奇性、$\pi$ 周期性、$0<x<\pi/2$ 时的正性及 $0\le x\le\pi/2$ 上的倍角公式。[Periods.lean](Lobachevsky/Periods.lean) 中的 `small_denominators` 用正性处理只有一个代表的分母。
- [Words.lean](Lobachevsky/Words.lean) 的 `Words.recover` 在任意交换环上按前缀切分计算非交换级数乘积，证明[稿件 §3.3](../proof/MAIN.md#geometry) 的式 (8a)。这一步只涉及字系数。由此构造几何子商及验证三种实现的相容性仍在 Lean 之外。
- [Orbit.lean](Lobachevsky/Orbit.lean) 对任意特征零域上的二维上三角扩张证明 `Extension.nonsplit_on` 和 `Extension.orbit_span`。若特征核上的平移全为零，比较 $gt$ 与 $tg$ 可构造分裂。故非分裂时有非零平移。任意有限指数子群都包含它的某个正次幂，特征零保证该平移仍非零。平移前后的两行之差与原行一起张成整个对偶。
- [Twelve.lean](Lobachevsky/Twelve.lean) 取 $A=\Lambda(\pi/12)$、$B=\Lambda(5\pi/12)$。由 $2(A-B)=\Lambda(\pi/6)>0$ 及 $B>0$，得到 $\det R_{12}=4(A-B)(A+B)>0$。`milnorAt_twelve_iff_irrational` 证明十二分角命题等价于 $6(A+B)/(4(A-B))$ 无理。未形式化几何体积公式。

## 条件定理还需要什么

[Periods.lean](Lobachevsky/Periods.lean) 中的 `milnorB_of_periods` 要求每个分母的实矩阵 $(R_N)_{b,a}=2\Lambda(\pi ab/N)$ 行列式非零，并要求为每个非零有理列 $q$ 提供 `PeriodData`。`milnorAt_twelve_of_periods` 已用 `regulator_twelve_pos` 消去前一项。

`PeriodData` 使用抽象群 $G$ 和 $\mathbb Q_2$ 上的二维表示。两个求值映射都从 $\overline{\mathbb Q}^2$ 到 $\mathbb C$，在同一组有理标记坐标中比较。下列字段是待提供的前提。

| 字段 | 数学内容 |
|---|---|
| `compare`、`conjugate` | 在标记向量 $(0,1)$ 上，[路径积分](../proof/MAIN.md#words)给出 $2i(R_Nq)_b$，共轭嵌入的求值为其复共轭。 |
| `split_eq` | 若原域上的 $2$ 进表示分裂，则共轭两侧的求值映射相同。要补入[实现的单射性](../proof/MAIN.md#etale)和比较的自然性。 |
| `comparison` | 先固定有限指数子群。对任给的一次非零纯平移，需要一份 `BandData`、[比较 (D)](../proof/MAIN.md#transfer) 及原周期为零时两组原行的负位段总量为零。 |

给定这些数据，`PeriodData.extensionRegulator_eq` 从共轭求值之差的虚部除以 $2$ 得到 $2R_Nq$。若表示分裂，则所有分量都为零，与调节子可逆及 $q\ne0$ 矛盾。`PeriodData.marked_ne_zero` 再从 `Extension.exists_translation` 选出一次非零纯平移，`row_snd_ne` 验证行的第二坐标改变。收尾只检验 $(0,1)$。

### 指定行的证明还需要哪些测量

1. [组内下界 (C)](../proof/MAIN.md#sizes) 的 `BandData` 记录实数大小。`mass` 是第 0 组的各负位段大小，`original`、`moved` 是其原行、平移行的像，`received` 是第 1 组原行的像。`BandData.lower` 在总量公式、非负位段上界、联合核所给不等式及原行总量为零的条件下证明平移行总量至少为 $2\eta$。此步不使用跨组比较。
2. `BandData.ImageBound` 单列跨组严格上界 (D)。`bound_of_comparison` 从 [M] 所给大小相等的一个方向推出 (D)。`transfer_of_readings` 则只需[一个时刻的读数估计 (E)](../proof/MAIN.md#distance)及商长度的上下界。两条定理都只做实数不等式推导。
3. `PeriodData.comparison` 要求上述事实对同一份数据成立。`PeriodData.period_ne_zero` 将矛盾传回周期。这里检验的是主稿的[指定向量 (2a)](../proof/MAIN.md#test)。

[一般谱公式、路径实现、状态及比较估计](../proof/BLOCKER.md)仍须另行构造或核验。`BandData` 只记录运算所需的数值性质，未在 Lean 内定义几何状态或由有限标记推出比较。

## 复核

在本目录用 Lean 4.36.0 和 [锁定的 mathlib](lake-manifest.json) 运行。首次配置时先取依赖缓存。

```sh
lake exe cache get
lake build -q --log-level=info
lake env lean -DautoImplicit=false -DwarningAsError=true Checks.lean
```

[Checks.lean](Checks.lean) 先显示小分母、十二分角、`BandData` 的大小与比较条件、`PeriodData` 的实现前提、指定嵌入非零性和条件定理的参数，再检查主要结论的公理依赖。本次本机复核复用了与锁文件逐项匹配的 WSL 缓存。输出只涉及 `propext`、`Classical.choice`、`Quot.sound`。外部数学输入列在定理参数中，须连同这些参数一起阅读。
