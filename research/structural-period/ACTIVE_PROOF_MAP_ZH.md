# 圆分路径主稿与 Lean 对照

[主证明](../../proof/MAIN.md) · [待核验条件](../../proof/BLOCKER.md) · [Lean 工程](../../formalization/README.md)

以下各步固定同一个 $N\ge3$ 与 $0\ne q\in\mathbb Q^{I_N}$。右栏中的数据和比较假设须连同 [Lean 声明](../../formalization/Checks.lean)一起读。

| 纸面步骤 | 需要得到的结论 | Lean 所检查的范围 |
|---|---|---|
| [§2，式 (4)–(6)](../../proof/MAIN.md#words) | $f_q\ne0$ 且路径值为 $2i(R_Nq)_b$ | `period_identity` 核算第一行的系数。实际路径比较是 `compare` 的输入 |
| [§3，式 (7)–(8a)](../../proof/MAIN.md#geometry) | $W_q$ 是几何系统的子商 | [`Words.recover`](../../formalization/Lobachevsky/Words.lean) 核对三字恢复式。[实现相容性](../../proof/MAIN.md#realization)未形式化 |
| [§4，式 (9)–(10)](../../proof/MAIN.md#nonsplit) | $\det R_N\ne0$ 和 $r_\infty(W_q)=2R_Nq$ | `extensionRegulator_eq` 使用比较与共轭前提。[$N=12$](../../formalization/Lobachevsky/Twelve.lean) 已直接计算行列式符号 |
| [§5，式 (11)–(12)](../../proof/MAIN.md#etale) | 同一扩张的 $2$ 进表示非分裂 | `PeriodData.nonsplit` 用 `split_eq`、非零行列式和上一步的调节子公式排除分裂。权二实现的单射性仍在纸面上 |
| [有限标记 (B)](../../proof/MAIN.md#marking) | 固定扩域后仍可选取改变归一化行的纯平移 | [Orbit.lean](../../formalization/Lobachevsky/Orbit.lean) 的 `exists_translation`、`row_snd_ne` 与 `orbit_span`。有限格的标记与嵌入占比在纸面上 |
| [组内下界 (C)](../../proof/MAIN.md#sizes) | 平移行的像在负位段上合计至少为 $2\eta$ | `BandData.lower` 使用 `total`、`cap`、`joint` 和原行总量为零 |
| [跨组比较 (D)](../../proof/MAIN.md#transfer) | 接收组原行总量为零时，平移行总量严格小于 $2\eta$ | `BandData.ImageBound` 是所需前提。`transfer_of_readings` 验证[读数估计 (E)](../../proof/MAIN.md#distance) 足够，未证明该估计 |
| [§6.6，式 (1)](../../proof/MAIN.md#milnor) | 指定嵌入不消去 $f_q$ | [Periods.lean](../../formalization/Lobachevsky/Periods.lean) 的 `marked_ne_zero`、`period_ne_zero` 与 `milnorB_of_periods` 使用 `PeriodData.comparison` 等前提 |

[完整谱的独立推导](../routes/general-regulator-20261007/REPORT_READABLE_ZH.md#full-spectrum)与[有理分布模的约化](../../docs/problem.md)各有明确用途。前者检验全矩阵，后者从猜想 B 导出猜想 A。

## 历史定位

[归档证明地图](../../archive/routes/ACTIVE_PROOF_MAP_ZH.md)保留旧方法的全部推导入口。[结构研究目录](README.md)保留证据与审读记录。旧链接可从以下同名锚点转入原节。

<details>
<summary>展开旧稿的章节定位</summary>

<a id="gaussian-lattice"></a> [有理双重级数与格点行列式](../../archive/routes/ACTIVE_PROOF_MAP_ZH.md#gaussian-lattice)

<a id="rodrigues"></a> [原 Rodrigues：实际初值已补齐，获胜子列与真实约消仍开放](../../archive/routes/ACTIVE_PROOF_MAP_ZH.md#rodrigues)

<a id="mellin"></a> [原域 Bézout–Mellin：同一商的强 Schur 衰减与完整分母](../../archive/routes/ACTIVE_PROOF_MAP_ZH.md#mellin)

<a id="saturated-fusion"></a> [饱和有理内部：同一个新商的 Schur 界与完整二次分母](../../archive/routes/ACTIVE_PROOF_MAP_ZH.md#saturated-fusion)

<a id="transport"></a> [全局 source：统一重构、完整耦合与实际周期行](../../archive/routes/ACTIVE_PROOF_MAP_ZH.md#transport)

<a id="complete-schur"></a> [完整 Schur／Jacobi 辅助数：全素数上界已建，方向专属约消仍缺](../../archive/routes/ACTIVE_PROOF_MAP_ZH.md#complete-schur)

<a id="period-coupling"></a> [共同周期与 moving 辅助数：独立性和非零性已建，全局解析责任已明确](../../archive/routes/ACTIVE_PROOF_MAP_ZH.md#period-coupling)

<a id="bisector-dense"></a> [角平分线与 dense：已知完整状态，尚缺获胜的周期分离](../../archive/routes/ACTIVE_PROOF_MAP_ZH.md#bisector-dense)

<a id="euler"></a> [Euler：原单一周期关系与实际可填闭路](../../archive/routes/ACTIVE_PROOF_MAP_ZH.md#euler)

<a id="brown"></a> [Brown：双变量周期闭合与真实共同模](../../archive/routes/ACTIVE_PROOF_MAP_ZH.md#brown)

<a id="catalan-determinant"></a> [N12 周期对齐行列式：全大阶非零与明确证书的算术障碍](../../archive/routes/ACTIVE_PROOF_MAP_ZH.md#catalan-determinant)

<a id="natural-schur"></a> [一般自然周期矩阵：完整约消对象与必要门槛](../../archive/routes/ACTIVE_PROOF_MAP_ZH.md#natural-schur)

<a id="hankel-punctured"></a> [具体 Hankel 压缩与穿孔插值：保留原周期后的费用](../../archive/routes/ACTIVE_PROOF_MAP_ZH.md#hankel-punctured)

<a id="dense-zero-hankel"></a> [密集零点与半周期整体导数](../../archive/routes/ACTIVE_PROOF_MAP_ZH.md#dense-zero-hankel)

<a id="borromean-capping"></a> [十二分角的几何补面](../../archive/routes/ACTIVE_PROOF_MAP_ZH.md#borromean-capping)

<a id="volume-regulator"></a> [一般体积／regulator 与单嵌入周期](../../archive/routes/ACTIVE_PROOF_MAP_ZH.md#volume-regulator)

<a id="source-filter"></a> [全源正凸滤波：解析优势已完成，真实分母率开放](../../archive/routes/ACTIVE_PROOF_MAP_ZH.md#source-filter)

<a id="additive-height"></a> [加法滤波与移动高度：新的整数对象与全共轭责任](../../archive/routes/ACTIVE_PROOF_MAP_ZH.md#additive-height)

<a id="stieltjes-padic"></a> [Stieltjes 正性与完整局部调节子：两条未闭合桥梁](../../archive/routes/ACTIVE_PROOF_MAP_ZH.md#stieltjes-padic)

<a id="retained"></a> [仍可复用的其他路线](../../archive/routes/ACTIVE_PROOF_MAP_ZH.md#retained)

<a id="1-原-primitive同一-p_nwns_n-与-triangle-raw-a_nq"></a>
<a id="2-原-primitive-的解析过滤固定阶-kn-shift"></a>
<a id="3-holonomiceisenstein下降原单一η关系"></a>
<a id="4-其它对象与保留的证书边界"></a>
<a id="5-新-degree-2-bisector全m同一period的小量"></a>
<a id="6-r27同period-cofactor新增cusp与实际下一层"></a>
<a id="7-r28实际算术接口与完整三段词分类"></a>
<a id="8-r29整滤波有限行与新辅助族"></a>
<a id="9-r30精确局部分母与新矩阵边界"></a>
<a id="10-r31新辅助族与完整预算边界"></a>
<a id="11-r32abel完整格exchange残差与4d素数分层"></a>
<a id="12-r33真实渐近受限排除与cofactor理想"></a>
<a id="13-r34实际递推neutral通道与新period空间"></a>
<a id="14-r35完整五状态单period行与双变量算术接口"></a>
<a id="15-r36实际frobenius层字段门槛与条件carry递归"></a>
[早期各轮章节定位](../../archive/routes/ACTIVE_PROOF_MAP_ZH.md#旧节链接的历史定位)

</details>
